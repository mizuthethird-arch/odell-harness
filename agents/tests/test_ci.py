"""Tests for agents/tools/ci.sh, the workflow and the files that they need.

For the builder: with CI_USE_PATH=1 ci.sh takes `prettier` and `gitleaks` from the PATH and downloads nothing.
Without it ci.sh always downloads its fixed versions: prettier by npx or npm, gitleaks by curl.
CI_END names the last commit for the step commits, HEAD without it. A fault reads `<rule>: <commit>`.
The download branch of the format runs prettier through npx or `npm exec`, so its arguments can be seen.

Credit lines and skip words are joined at run time, so no scan finds them in this file.
Run: python3 -m unittest discover -s agents/tests -v
"""
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
WORKFLOW = ".github/workflows/ci.yml"
STEPS = ["tests", "graph", "commits", "format", "leaks"]
RULES = "author-address|committer-address|credit-line|skip-word|octopus-merge"

GOOD = "dev@users.noreply.github.com"
GITHUB = "noreply@github.com"
BAD = "dev@example.com"
TEXT = "planted-message"

CREDITS = ["Co-authored" + "-by:", "Generated" + " with", "Generated" + " by", "Claude" + "-Session:", chr(0x1F916)]
SKIP_WORDS = ["[" + words + "]" for words in ("skip ci", "ci skip", "no ci", "skip actions", "actions skip")]
SKIP_WORDS.append("skip" + "-checks:")

NO_LEAKS = "7:56PM INF 5 commits scanned.\n7:56PM INF no leaks found\n"
GIT_ERROR = "7:56PM ERR [git] fatal: a planted git error\n"
LONG_TEXT = "7:56PM INF a long text\n" * 10000

# Writes its arguments to <name>.args, one in each line, prints <name>.out and ends with <name>.code.
STAND_IN = """#!/bin/sh
printf '%s\\n' "$@" >> "$0.args"
cat "$0.out"
exit "$(cat "$0.code")"
"""

# A git that fails at the call number FAIL_AT that reads the history. With ANSWER=1 it prints the real answer first.
GIT_FAILS_ONCE = """#!/bin/sh
case " $* " in *" log "*|*" rev-list "*|*" show "*|*" cat-file "*)
    echo call >> "$0.calls"
    if [ "$(wc -l < "$0.calls")" -eq "$FAIL_AT" ]; then
        if [ -n "$ANSWER" ]; then REAL_GIT "$@"; fi
        exit 128
    fi
esac
exec REAL_GIT "$@"
"""

# A curl that gives another file than the one that was asked for. It writes its arguments down like STAND_IN.
WRONG_CURL = """#!/bin/sh
printf '%s\\n' "$@" >> "$0.args"
target=/dev/stdout
while [ $# -gt 0 ]; do
    case $1 in
    --output) target=$2 ;;
    --output=*) target=${1#*=} ;;
    --*) ;;
    -*o) target=$2 ;;
    -*O*) target=wrong.tar.gz ;;
    esac
    shift
done
cat "$0.file" > "$target"
"""


def read(name):
    """A file of this repository; a missing one is a red test with a clear message."""
    path = REPO / name
    if not path.is_file():
        raise AssertionError(f"{name} does not exist yet")
    return path.read_text(encoding="utf-8")


def write_program(path, text):
    path.write_text(text)
    path.chmod(0o755)


class PlantedRepository(unittest.TestCase):
    """A small repository in a temporary folder in which every step is green."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.tmp = Path(folder.name)
        self.repo = self.tmp / "repo"
        self.bin = self.tmp / "bin"
        self.bin.mkdir()
        for name in ("agents/tools/hooks", "agents/tests", "temp-data"):
            (self.repo / name).mkdir(parents=True)

        # Nothing of the outer environment: a hook sets GIT_DIR, and git then works on the real repository.
        self.env = {"PATH": f"{self.bin}:/usr/bin:/bin", "HOME": str(self.tmp), "CI_USE_PATH": "1"}
        (self.bin / "python3").symlink_to(sys.executable)
        self.stand_in("prettier")
        self.stand_in("gitleaks", NO_LEAKS)

        self.write("agents/tests/test_planted.py", "import unittest\nclass T(unittest.TestCase):\n    def test(self): pass\n")
        self.write("agents/tools/graph.py", "import sys\nsys.exit(sys.argv[1:] != ['lint'])\n")
        self.write("agents/tools/lean_check.py", "")
        self.git("init", "--quiet")
        self.git("add", ".")
        self.tree = self.git("write-tree")
        self.commit("Start", parents=[])

    def write(self, name, text):
        (self.repo / name).write_text(text)

    def stand_in(self, name, output="", code=0):
        """Puts a program that always gives the same answer on the PATH."""
        (self.bin / f"{name}.out").write_text(output)
        (self.bin / f"{name}.code").write_text(str(code))
        write_program(self.bin / name, STAND_IN)

    def arguments(self, name):
        """The arguments of all calls of a stand-in."""
        path = self.bin / f"{name}.args"
        return path.read_text().splitlines() if path.exists() else []

    def git(self, *args, **more):
        run = subprocess.run(["git", *args], cwd=self.repo, env={**self.env, **more.pop("env", {})},
                             check=True, capture_output=True, **more)
        return run.stdout.decode().strip()

    def commit(self, message=TEXT, author=GOOD, committer=GOOD, parents=None):
        """Adds a commit to HEAD and gives its number. The message stays as it is."""
        if parents is None:
            parents = [self.git("rev-parse", "HEAD")]
        people = {"GIT_AUTHOR_NAME": "Dev", "GIT_AUTHOR_EMAIL": author,
                  "GIT_COMMITTER_NAME": "Dev", "GIT_COMMITTER_EMAIL": committer}
        options = [word for parent in parents for word in ("-p", parent)]
        number = self.git("commit-tree", self.tree, *options, env=people, input=message.encode())
        self.git("update-ref", "HEAD", number)
        return number

    def ci(self, *args, **variables):
        """Runs a copy of the real ci.sh and gives its exit code and its output."""
        read("agents/tools/ci.sh")
        script = self.repo / "agents/tools/ci.sh"
        shutil.copy(REPO / "agents/tools/ci.sh", script)
        self.assertTrue(os.access(script, os.X_OK), "agents/tools/ci.sh is not executable")
        run = subprocess.run([str(script), *args], cwd=self.repo, env={**self.env, **variables}, timeout=60,
                             stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        return run.returncode, run.stdout.decode(errors="replace")

    def assert_green(self, step, what="", **variables):
        code, output = self.ci(step, **variables)
        self.assertEqual(code, 0, f"{step} is red: {what}\n{output[-2000:]}")

    def assert_red(self, step, what="", **variables):
        code, output = self.ci(step, **variables)
        self.assertNotEqual(code, 0, f"{step} is green: {what}\n{output[-2000:]}")
        return output

    def assert_table(self, red_steps, **variables):
        """ci.sh alone ends with one row for each step, in order."""
        code, output = self.ci(**variables)
        rows = re.findall(rf"^[|\s]*({'|'.join(STEPS)})[|:\s]+(ok|FAILED)\b", output, re.MULTILINE)
        expected = [(step, "FAILED" if step in red_steps else "ok") for step in STEPS]
        self.assertEqual(rows, expected, output[-2000:])
        self.assertEqual(code != 0, bool(red_steps), f"the exit code is {code}")

    def assert_commits_refused(self, faults, **variables):
        """Exactly these faults are named, and nothing that a stranger wrote is printed."""
        output = self.assert_red("commits", **variables)
        found = re.findall(rf"^(?:{RULES}): [0-9a-f]{{40}}$", output, re.MULTILINE)
        self.assertEqual(sorted(found), sorted(faults))
        for secret in (BAD, "example.com", TEXT):
            self.assertNotIn(secret, output)


class StepsTests(PlantedRepository):
    def plant_fault(self, step):
        if step == "tests":
            self.write("agents/tests/test_fault.py", "raise SystemError('planted')\n")
        elif step == "graph":
            self.write("agents/tools/graph.py", "raise SystemExit(1)\n")
        elif step == "commits":
            self.commit(author=BAD)
        elif step == "format":
            self.stand_in("prettier", code=1)
        elif step == "leaks":
            self.stand_in("gitleaks", NO_LEAKS, code=1)

    def test_all_steps_are_green(self):
        self.assert_table([])

    def test_each_step_alone_is_green(self):
        for step in STEPS:
            with self.subTest(step):
                self.assert_green(step)

    def test_last_step_runs_after_a_fault_in_the_first(self):
        self.plant_fault("tests")
        self.plant_fault("leaks")
        self.assert_table(["tests", "leaks"])

    def test_lean_check_belongs_to_the_step_graph(self):
        self.write("agents/tools/lean_check.py", "raise SystemExit(1)\n")
        self.assert_red("graph", "lean_check.py is red")

    def test_unknown_step_is_refused(self):
        # `true` and `git` are programs: a script that just runs its argument would be green.
        for step in ("unknown", "true", "git", "Tests"):
            with self.subTest(step):
                self.assert_red(step)
        self.assertEqual(self.arguments("gitleaks"), [], "an unknown step runs other steps")


def add_fault_test(step):
    def test(self):
        self.plant_fault(step)
        # These two are set on GitHub: no step may be softer there.
        self.assert_table([step], CI="true", GITHUB_ACTIONS="true")
        self.assert_red(step)
        for other in STEPS:
            if other != step:
                self.assert_green(other, f"the fault is in {step}")
    setattr(StepsTests, f"test_fault_in_{step}_is_red_there_and_nowhere_else", test)


for name_of_step in STEPS:
    add_fault_test(name_of_step)


class CommitsTests(PlantedRepository):
    def test_good_commits_are_accepted(self):
        side = self.commit()
        self.commit(committer=GITHUB)
        self.commit(parents=[self.git("rev-parse", "HEAD"), side])
        self.commit("")
        # Words that only look like a fault.
        self.commit(f"{TEXT}\n\nThe words {CREDITS[1]} are not first.")
        self.commit(f"{TEXT}\n\n- Generated files stay out.")
        self.commit(f"{TEXT} that explains how to skip ci")
        self.assert_green("commits")

    def test_wrong_addresses_are_refused(self):
        faults = []
        for address in ("", BAD, "dev@other-users.noreply.github.com", f"{GOOD}.example.com"):
            faults.append("author-address: " + self.commit(author=address))
            faults.append("committer-address: " + self.commit(committer=address))
        # Only a committer may be GitHub itself.
        faults.append("author-address: " + self.commit(author=GITHUB))
        faults.append("committer-address: " + self.commit(committer="other-" + GITHUB))
        self.assert_commits_refused(faults)

    def test_mailmap_does_not_hide_an_address(self):
        self.write(".mailmap", f"Dev <{GOOD}> <{BAD}>\n")
        number = self.commit(author=BAD, committer=BAD)
        self.assert_commits_refused([f"author-address: {number}", f"committer-address: {number}"])

    def test_credit_lines_are_refused(self):
        faults = []
        start = self.git("rev-parse", "HEAD")
        for credit in CREDITS:
            merge = [self.commit(), start]
            faults.append("credit-line: " + self.commit(f"Merge {TEXT}\n\n{credit} {TEXT}", parents=merge))
            for signs in ("", " \t", "- ", "* ", "> ", "**", "__", "> - _", "_ -*> "):
                faults.append("credit-line: " + self.commit(f"{TEXT}\n\n{signs}{credit} {TEXT}\nMore text."))
            for line in (credit, credit.upper(), credit.lower()):
                faults.append("credit-line: " + self.commit(f"{line} {TEXT}"))
            if credit.endswith(":"):
                faults.append("credit-line: " + self.commit(f"{TEXT}\n\n**{credit[:-1]}**: {TEXT}"))
        self.assert_commits_refused(faults)

    def test_skip_words_are_refused(self):
        faults = []
        start = self.git("rev-parse", "HEAD")
        for word in SKIP_WORDS:
            merge = [self.commit(), start]
            faults.append("skip-word: " + self.commit(f"Merge {TEXT} {word}", parents=merge))
            for message in (f"{TEXT} {word}", f"{TEXT}\n\nText.\n{word.upper()} true"):
                faults.append("skip-word: " + self.commit(message))
        self.assert_commits_refused(faults)

    def test_merge_with_three_parents_is_refused(self):
        parents = [self.commit() for _ in range(3)]
        faults = ["octopus-merge: " + self.commit(parents=parents)]
        self.commit()
        self.assert_commits_refused(faults)

    def test_whole_history_is_checked(self):
        first = self.commit(author=BAD, parents=[])
        side = self.commit(author=BAD)
        self.commit(parents=[self.commit(parents=[first]), side])
        for _ in range(150):
            self.commit()
        self.assert_commits_refused([f"author-address: {first}", f"author-address: {side}"])

    def test_pull_request_is_checked_up_to_its_own_last_commit(self):
        base = self.git("rev-parse", "HEAD")
        branch = self.commit()
        # The test merge of GitHub carries an address that nobody of us chose.
        merge = self.commit(author=BAD, parents=[base, branch])
        self.assert_green("commits", "the branch is good", CI_END="HEAD^2")
        self.assert_commits_refused([f"author-address: {merge}"])

        bad = self.commit(author=BAD, parents=[base])
        self.commit(parents=[base, bad])
        self.assert_commits_refused([f"author-address: {bad}"], CI_END="HEAD^2")

    def test_unknown_end_is_red(self):
        self.assert_red("commits", "CI_END names no commit", CI_END="HEAD^2")

    def test_each_git_error_is_red(self):
        write_program(self.bin / "git", GIT_FAILS_ONCE.replace("REAL_GIT", shutil.which("git")))
        calls = self.bin / "git.calls"
        self.assert_green("commits", "git works", FAIL_AT="0")
        self.assertTrue(calls.exists(), "ci.sh reads the history with git log, rev-list, show or cat-file")
        for number in range(1, len(calls.read_text().splitlines()) + 1):
            for answer in ("", "1"):
                with self.subTest(call=number, answer=answer):
                    calls.write_text("")
                    self.assert_red("commits", "git failed", FAIL_AT=str(number), ANSWER=answer)
                with self.subTest("without a step", call=number, answer=answer):
                    calls.write_text("")
                    self.assert_table(["commits"], FAIL_AT=str(number), ANSWER=answer)

    def test_shallow_clone_is_red(self):
        self.commit()
        self.assert_green("commits", "the repository is whole")
        # Only by file:// does git obey --depth for a folder.
        self.git("clone", "--quiet", "--depth", "1", f"file://{self.repo}", str(self.tmp / "shallow"))
        self.repo = self.tmp / "shallow"
        self.assertIn("shallow-clone: run git fetch --unshallow", self.assert_red("commits", "the clone is shallow"))


class DownloadedProgramsTests(PlantedRepository):
    def test_prettier_checks_every_file_and_writes_none(self):
        self.assert_green("format")
        # Another option could leave files out. What stays out stands in .prettierignore.
        self.assertEqual(sorted(self.arguments("prettier")), ["--check", "."])

    def test_gitleaks_reads_the_whole_history_and_hides_the_keys(self):
        self.assert_green("leaks")
        words = " ".join(self.arguments("gitleaks")).replace("=", " ").split()
        only_looks = ("--no-banner", ".", "100")
        words = [word for word in words if word not in only_looks]
        # With colors ` ERR ` is not found in the output.
        expected = ("git --no-color --config .gitleaks.toml --redact --ignore-gitleaks-allow "
                    "--log-opts --remerge-diff --text HEAD")
        self.assertEqual(sorted(words), sorted(expected.split()))

    def test_error_code_of_prettier_is_not_lost(self):
        for code in (1, 2, 137):
            with self.subTest(code):
                self.stand_in("prettier", code=code)
                self.assert_red("format")

    def test_only_a_whole_scan_is_green(self):
        # gitleaks itself ends with 0 after an error of git and after a scan of nothing.
        for what, output, code in [
            ("another error code", NO_LEAKS, 2),
            ("a killed program", NO_LEAKS, 137),
            ("an error line", GIT_ERROR + NO_LEAKS, 0),
            ("an error line before a long text", GIT_ERROR + NO_LEAKS + LONG_TEXT, 0),
            ("no commit", "7:56PM INF 0 commits scanned.\n", 0),
            ("no line with the commits", "7:56PM INF no leaks found\n", 0),
            ("no output", "", 0),
        ]:
            with self.subTest(what):
                self.stand_in("gitleaks", output, code)
                self.assert_red("leaks", what)

    def test_clean_scans_are_green(self):
        # `10 commits scanned` holds the text `0 commits scanned`.
        for what, output in [("10 commits", NO_LEAKS.replace("5", "10", 2)), ("a long text", NO_LEAKS + LONG_TEXT)]:
            with self.subTest(what):
                self.stand_in("gitleaks", output)
                self.assert_green("leaks", what)

    def test_missing_program_is_red(self):
        for step, name in (("format", "prettier"), ("leaks", "gitleaks")):
            with self.subTest(name):
                (self.bin / name).unlink()
                self.assertIsNone(shutil.which(name, path=self.env["PATH"]), "this machine has its own program")
                self.assert_red(step, f"{name} is missing")

    def test_prettier_comes_in_a_fixed_version_and_no_network_is_red(self):
        self.stand_in("npx", code=1)
        self.stand_in("npm", code=1)
        self.assert_red("format", "no network", CI_USE_PATH="")
        arguments = self.arguments("npx") + self.arguments("npm")
        self.assertRegex(" ".join(arguments), r"(^| |=)prettier@\d+\.\d+\.\d+( |$)")
        self.assertEqual(sorted(arguments[-2:]), ["--check", "."], "the downloaded prettier does not check")

    def test_gitleaks_without_network_is_red(self):
        self.stand_in("curl", code=6)
        self.assert_red("leaks", "no network", CI_USE_PATH="")
        self.assertNotEqual(self.arguments("curl"), [], "ci.sh does not download gitleaks with curl")

    def test_wrong_gitleaks_file_is_never_run(self):
        program = b"#!/bin/sh\ntouch \"$HOME/was-run\"\necho '5 commits scanned.'\n"
        entry = tarfile.TarInfo("gitleaks")
        entry.size, entry.mode = len(program), 0o755
        with tarfile.open(self.bin / "curl.file", "w:gz") as archive:
            archive.addfile(entry, io.BytesIO(program))
        write_program(self.bin / "curl", WRONG_CURL)
        self.assert_red("leaks", "the sha256 is wrong", CI_USE_PATH="")
        # The other download of a run without a step is good.
        self.stand_in("npx")
        self.stand_in("npm")
        self.assert_table(["leaks"], CI_USE_PATH="")
        self.assertFalse((self.tmp / "was-run").exists(), "ci.sh ran a file with a wrong sha256")

        # A sum that comes from the same place as the program proves nothing.
        code = re.sub(r"(?m)(^|\s)#.*", "", read("agents/tools/ci.sh"))
        self.assertRegex(code, r"\b[0-9a-f]{64}\b", "the sha256 does not stand in ci.sh")
        addresses = {word for word in self.arguments("curl") if "://" in word}
        self.assertEqual(len(addresses), 1, f"ci.sh downloads more than the program: {addresses}")


class HookTests(PlantedRepository):
    def test_hook_calls_only_tests_and_graph_and_keeps_their_fault(self):
        shutil.copy(REPO / "agents/tools/hooks/pre-commit", self.repo / "agents/tools/hooks/pre-commit")
        steps = ["tests", "graph"]
        for red in [None, *steps]:
            with self.subTest(red=red):
                calls = self.tmp / "calls"
                calls.write_text("")
                write_program(self.repo / "agents/tools/ci.sh",
                              f'#!/bin/sh\necho "$*" >> "{calls}"\n[ "$*" != "{red}" ]\n')
                run = subprocess.run(["sh", "agents/tools/hooks/pre-commit"], cwd=self.repo, env=self.env,
                                     capture_output=True)
                if red is None:
                    self.assertEqual(sorted(calls.read_text().splitlines()), sorted(steps), "the steps of the hook")
                self.assertEqual(run.returncode != 0, red is not None, f"the hook ends with {run.returncode}")


class SettingsTests(unittest.TestCase):
    def test_prettier_keeps_the_line_ends_of_a_text(self):
        self.assertEqual(json.loads(read(".prettierrc.json")).get("proseWrap"), "preserve")

    def test_prettier_settings_leave_no_file_out(self):
        settings = json.loads(read(".prettierrc.json"))
        for name in ("requirePragma", "overrides"):
            self.assertNotIn(name, settings)

    def test_only_the_named_files_stay_out_of_the_format(self):
        lines = [line.strip("/ ") for line in read(".prettierignore").splitlines()]
        found = sorted(line for line in lines if line and not line.startswith("#"))
        self.assertEqual(found, ["agents/blueprint/atomic-blueprint-template.html", "agents/factory/backlog.md",
                                 "graph", "temp-data"])

    def test_gitleaks_uses_all_its_own_rules(self):
        lines = [line.split("#")[0].strip() for line in read(".gitleaks.toml").splitlines()]
        self.assertEqual([line for line in lines if line], ["[extend]", "useDefault = true"])

    def test_gitleaks_ignores_only_two_dummy_keys_each_at_one_place(self):
        # Commit, file, rule and line. Without the commit a line would hide later keys too.
        places = [
            "177d2bdb17e09c9ed69bcfa22045e6551f7c22bd:agents/blueprint/atomic-blueprint-template.html"
            ":aws-access-token:1529",
            "3011d73bbaec0e15b7f4748d7f42563c56bdee0b:graph/knowledge/ci.md:generic-api-key:51",
        ]
        lines = [line.split("#")[0].strip() for line in read(".gitleaksignore").splitlines()]
        self.assertEqual(sorted(line for line in lines if line), places)


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        # Without the comments: a word in a comment proves nothing.
        lines = [re.sub(r"(^|\s)#.*", "", line).rstrip() for line in read(WORKFLOW).splitlines()]
        self.text = "\n".join(line for line in lines if line) + "\n"

    def section(self, name):
        """The lines below a word at the start of a line, and what stands behind the word."""
        found = re.search(rf"^{name}:(.*\n(?: .*\n)*)", self.text, re.MULTILINE)
        self.assertIsNotNone(found, f"the workflow has no {name}:")
        return found.group(1)

    def run_commands(self):
        """The text of each `run:`, also when it goes over several lines."""
        text = self.text.replace("- ", "  ")
        found = re.findall(r"^( *)run:(.*\n(?:\1 +.*\n)*)", text, re.MULTILINE)
        return [command.strip("| \n") for _, command in found]

    def test_runs_on_every_push_and_pull_request(self):
        # A filter for branches or files would add a word. pull_request_target would be one too.
        words = set(re.findall(r"\w+", self.section("on"))) - {"workflow_dispatch"}
        self.assertEqual(words, {"push", "pull_request"})

    def test_one_job_with_a_time_limit(self):
        jobs = re.findall(r"^  (\S+):", self.section("jobs"), re.MULTILINE)
        self.assertEqual(jobs, ["ci"])
        self.assertRegex(self.text, r"(?m)^    timeout-minutes: 10$")

    def test_only_right_is_to_read(self):
        self.assertEqual(self.section("permissions").split(), ["contents:", "read"])
        self.assertEqual(self.text.count("permissions:"), 1, "a job has rights of its own")
        self.assertNotIn("secrets", self.text)

    def test_each_action_is_pinned_to_a_commit(self):
        actions = re.findall(r"uses:(.*)", self.text)
        self.assertNotEqual(actions, [], "no action checks the repository out")
        for action in actions:
            self.assertRegex(action, r"^ [\w./-]+@[0-9a-f]{40}$")

    def test_checkout_has_the_whole_history_and_leaves_no_token(self):
        self.assertRegex(self.text, r"(?m)^ +fetch-depth: 0$")
        self.assertRegex(self.text, r"(?m)^ +persist-credentials: false$")

    def test_checkout_takes_the_commit_of_the_run(self):
        # Each of these words would check another commit, another repository or another folder.
        self.assertNotRegex(self.text, r"\b(ref|repository|path)[\"']?:")

    def test_calls_each_step_and_nothing_else(self):
        # This also keeps every text of a stranger, which comes as ${{ }}, out of the commands.
        commands = [re.sub(r"^(bash )?(\./)?", "", command) for command in self.run_commands()]
        self.assertEqual(sorted(commands), sorted(f"agents/tools/ci.sh {step}" for step in STEPS))

    def test_no_step_is_skipped_or_softened(self):
        self.assertNotIn("continue-on-error", self.text)
        self.assertNotIn("CI_USE_PATH", self.text, "GitHub must use the fixed versions")
        for condition in re.findall(r"\bif:(.*)", self.text):
            self.assertIn(condition.strip(" ${}"), ("!cancelled()", "always()"))

    def test_pull_request_is_read_without_the_merge_of_github(self):
        line = re.search(r"CI_END:.*", self.text)
        self.assertIsNotNone(line, "the workflow does not set CI_END")
        self.assertIn("HEAD^2", line.group())
        self.assertIn("pull_request", line.group())


if __name__ == "__main__":
    unittest.main()
