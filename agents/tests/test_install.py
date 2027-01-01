"""Tests for agents/tools/install.py: install, verify, drift, upgrade, and the hook."""
import importlib.util
import io
import json
import subprocess
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
spec = importlib.util.spec_from_file_location("install", ROOT / "agents" / "tools" / "install.py")
install = importlib.util.module_from_spec(spec)
spec.loader.exec_module(install)


def quiet(fn, *args, **kwargs):
    out = io.StringIO()
    with redirect_stdout(out):
        code = fn(*args, **kwargs)
    return code, out.getvalue()


class InstallTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.target = Path(self.tmp.name) / "project"

    def tearDown(self):
        self.tmp.cleanup()

    def test_new_install_creates_layout_and_passes_verify(self):
        code, out = quiet(install.install, self.target, "new", "demo", False)
        self.assertEqual(code, 0, out)
        self.assertTrue((self.target / "harness" / "RULES.md").exists())
        self.assertTrue((self.target / ".harness" / "manifest.json").exists())
        self.assertIn(install.BEGIN, (self.target / "AGENTS.md").read_text(encoding="utf-8"))
        self.assertIn(install.BEGIN, (self.target / "CLAUDE.md").read_text(encoding="utf-8"))
        self.assertTrue((self.target / "HOW-TO-USE.md").exists())
        self.assertTrue((self.target / ".githooks" / "pre-commit").exists())
        hooks = subprocess.run(["git", "config", "--get", "core.hooksPath"], cwd=self.target,
                               capture_output=True, text=True).stdout.strip()
        self.assertEqual(hooks, ".githooks")

    def test_edited_harness_file_is_drift_and_fails_verify(self):
        quiet(install.install, self.target, "new", "demo", False)
        with open(self.target / "harness" / "RULES.md", "a", encoding="utf-8") as f:
            f.write("\nlocal edit\n")
        code, out = quiet(install.verify, self.target)
        self.assertEqual(code, 1)
        self.assertIn("edited: harness/RULES.md", out)

    def test_reinstall_refuses_local_edits_until_accepted(self):
        quiet(install.install, self.target, "new", "demo", False)
        with open(self.target / "harness" / "RULES.md", "a", encoding="utf-8") as f:
            f.write("\nlocal edit\n")
        code, out = quiet(install.install, self.target, "existing", "demo", False)
        self.assertEqual(code, 1)
        self.assertIn("REFUSED", out)
        code, out = quiet(install.install, self.target, "existing", "demo", True)
        self.assertEqual(code, 0, out)
        self.assertTrue((self.target / ".harness" / "backup" / "harness-before-upgrade" / "RULES.md").exists())

    def test_existing_agents_file_is_kept_and_block_added(self):
        self.target.mkdir()
        (self.target / "AGENTS.md").write_text("# Team rules\nKeep tests green.\n", encoding="utf-8")
        code, out = quiet(install.install, self.target, "existing", "demo", False)
        text = (self.target / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("Keep tests green.", text)
        self.assertIn(install.BEGIN, text)
        self.assertEqual(code, 0, out)

    def test_reinstall_is_idempotent(self):
        quiet(install.install, self.target, "new", "demo", False)
        quiet(install.install, self.target, "existing", "demo", False)
        text = (self.target / "AGENTS.md").read_text(encoding="utf-8")
        self.assertEqual(text.count(install.BEGIN), 1)
        gi = (self.target / ".gitignore").read_text(encoding="utf-8")
        self.assertEqual(gi.count(install.GI_BEGIN), 1)

    def test_project_data_is_never_overwritten(self):
        quiet(install.install, self.target, "new", "demo", False)
        memory = self.target / "harness" / "agents" / "coordinator" / "memory.md"
        memory.write_text("# my lesson\n", encoding="utf-8")
        code, out = quiet(install.install, self.target, "existing", "demo", False)
        self.assertEqual(code, 0, out)
        self.assertEqual(memory.read_text(encoding="utf-8"), "# my lesson\n")

    def test_existing_hook_is_kept_and_chained(self):
        self.target.mkdir()
        subprocess.run(["git", "init", "-q"], cwd=self.target, check=True)
        old = self.target / ".git" / "hooks" / "pre-commit"
        old.write_text("#!/bin/sh\necho team-check\n", encoding="utf-8")
        code, out = quiet(install.install, self.target, "existing", "demo", False)
        self.assertEqual(code, 0, out)
        kept = (self.target / ".githooks" / "pre-commit.local").read_text(encoding="utf-8")
        self.assertIn("team-check", kept)

    def test_ci_of_the_harness_is_not_installed(self):
        code, out = quiet(install.install, self.target, "new", "demo", False)
        self.assertEqual(code, 0, out)
        agents = self.target / "harness" / "agents"
        found = [name for name in ("tools/ci.sh", "tests/test_ci.py", "tools/hooks") if (agents / name).exists()]
        self.assertEqual(found, [], "the CI belongs to the harness repository only")
        for neighbour in ("tools/install.py", "tests/test_install.py"):
            self.assertTrue((agents / neighbour).exists(), f"{neighbour} is missing")

    def test_old_hook_folder_stays_clean_after_a_new_install(self):
        quiet(install.install, self.target, "new", "demo", False)
        # An older installer copied this file and wrote it into the manifest.
        name = "agents/tools/hooks/pre-commit"
        old = self.target / "harness" / name
        old.parent.mkdir(exist_ok=True)
        old.write_text("#!/bin/sh\necho old-hook\n", encoding="utf-8")
        manifest = self.target / ".harness" / "manifest.json"
        content = json.loads(manifest.read_text(encoding="utf-8"))
        content["files"][name] = install.sha256(old)
        manifest.write_text(json.dumps(content), encoding="utf-8")

        code, out = quiet(install.install, self.target, "existing", "demo", False)
        self.assertEqual(code, 0, out)
        code, out = quiet(install.verify, self.target)
        self.assertEqual(code, 0, out)
        files = json.loads(manifest.read_text(encoding="utf-8"))["files"]
        self.assertFalse(name in files, "the new manifest still holds the old hook")


if __name__ == "__main__":
    unittest.main()
