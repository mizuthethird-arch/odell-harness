# Attacks on the tests of t-037, round 1 (suite 1f88fea)

## Attacker 1: one to one
DONE · t-037 (T037a), attacker 1 of 10, round 1, lens ONE TO ONE, commit 1f88fea: 0 blockers, 1 major, 3 minors.
Base (PROVEN): 82 red, 1 green, smoke green, as ordered. With a throwaway solution, 52 of the 83 tests and all of testkit's `container`, `root_files` and `workspace` are green. The other 31 (`commits::`, `guards::`, `test_run::`) hold no original case; I did not run them against a solution or the mutants. "Stays green" below means those 52 + testkit; for finding 1 (`--detach` and compose.yaml) also `compose_test_db`.
All 15 cases are there under the names of the plan. 25 mutants, each breaking an assertion of an original or of the pin test, went red. Only findings 2 and 3 are easier than the words.
1. MAJOR · service-ci 10, template ci 6, template secrets 2 (`makefile::calls_of`, `in_workspace`) · The options of `docker compose run` are cut off and never checked. With `--detach` or `--entrypoint true` in RUN, or `entrypoint: ["true"]` for `workspace` in compose.yaml, format, lint, build, leaks, audit and all four test steps can no longer turn the job red. In the original a red audit or lint stops the job. Proof: 3 mutants, all green. That docker then ends with 0 is taken from its help text, not run (no daemon here). Direction: allow only `--rm`, `--user`, `--env`, `--volume` before `workspace`; refuse `entrypoint` and `command` in that service.
2. MINOR · `unit_yml_starts_on_every_pull_request_on_a_push_to_dev_and_by_hand` · The original wants `workflow_dispatch: null`; the port only wants the key. Proof: a required input `word` under it stays green. Direction: compare the value with null.
3. MINOR · `actions_are_pinned_by_commit` · The plan says each `uses:` line has its version. The port searches the whole file for one such line, so a second use of the same action without a comment stays green (proved in a second workflow file; ci.yml itself allows only one `uses`). Direction: count the lines with a version against the uses.
4. MINOR · `service_ci_yml_check_job_writes_the_coverage_table_to_the_step_summary` · It starts the script directly, never through `make ci-coverage`. Proof: `env -u GITHUB_STEP_SUMMARY` before the script in the Makefile stays green, and the table is missing in the summary. Direction: let the stand-in of `make ci-coverage` (and `ci-guards`) write down the variable.
The 12 that wait: one could hold today, service-ci 8 (lint, format, tests, suite gate in order). Its substance is already held by `steps_stand_in_their_order` and `test_run::faults_of_a_run_are_red`; only the name of the plan is missing, so no finding. Of repo-safety 1 the rows `.env`, `secrets/`, `*.pem` are held by template secrets 1. The others lack their object today: renovate.json, env examples, migrations, contract check, kept report, DB secret.
For the rest of T037: service-ci 12 (keep the report 14 days, `if: always()`) cannot be added as it is. An upload step turns `every_step_after_the_checkout_runs_after_a_fault` and `every_word_of_make_has_a_step_of_its_own` red (proved), and the sheet allows only words of make. Decide it in the sheet of that task.
Next step: the test writer closes 1, then 2 to 4.
Graph: used K-test-001, -003, -006, S-001, K-barpraza-005, K-ci-006, -007, -032, -033, R-attacker-003. Proposed K-ci: "docker compose run --detach or --entrypoint, or entrypoint in compose.yaml, can make every check in a container green; test the options, not only the command" (tests: PROVEN by 3 mutants; docker's exit code: ASSUMED). Proposed K-test: "a test that shortens a recorded call before it compares hides what it cut off" (same proof).
Script: a runner that applies a list of text mutants, runs the built test programs and prints red or green; every test attack repeats this by hand. Mine was a throwaway.
Deviations: none from the order. For the record: I read all of graph/knowledge/ci.md, more than the 150 lines of PROTOCOL §2. Nothing committed or pushed.

## Attacker 2: false green
DONE · t-037 test attack, round 1, attacker 2 (FALSE GREEN), 1f88fea: 0 blockers, 4 majors, 6 minors.
Baseline green: 33 of 33 (commits 17, test_run 8, guards 6, the 2 script checks of files.rs). 12 mutants of the scripts, one at a time, all stayed green in their part and the script checks; 2 control mutants went red. PROVEN unless a line says otherwise.
1. MAJOR test_run `kind_without_a_test_is_green_and_says_so`: its comment says no other kind may run in this step, but no assertion looks at the calls. Mutant: a kind without a file calls `cargo test --workspace` without `--test`, runs everything and still writes `no test yet`. This is today's state of e2e. Repair: compare `files_that_ran` with the empty list (for unit: no file of another kind).
2. MAJOR test_run `faults_of_a_run_are_red`, "did not run": red because the total is one short, not because the path is missing. Mutant that compares only totals is green. Real cargo, `[[test]] name="orders" path="tests/deep/extra.rs"`: tests/orders.rs never runs, mutant exit 0, a check by path exit 1. Repair: a fault where the file is missing and another path runs in its place.
3. MAJOR commits `failing_git_is_red`: only 5 words fail, and one that was not called counts as passed (only ls-files must be called). Mutant A reads the message with `git cat-file` and loses its failure: never tried. Mutant B loses the failure of the `git log` for the message: hidden, because the `git log` for the address fails too. With git failing on the message, a commit with a credit line gave exit 0 in both. Repair: write down every git call of a good run, then let each single call fail, by its number.
4. MAJOR commits `start_of_the_script_has_40_digits`: `contains` is satisfied by a comment, and the case "the start of the script itself" is red for any start the planted repository does not know. Mutant: default 7654a45, the 40 digits in a comment. In a clone with a tag named 7654a45, a commit with a wrong address gave exit 0, with 40 digits exit 1 (K-ci-009). Repair: write down the start that the script hands to git and compare all of it.
5. MINOR commits `assert_says_nothing_of_others`: looks only for `planted` and `@`; the planted name is always `Dev`. Mutant prints the author's name (%an); the sheet allows only commit and rule. Repair: put `planted` into both names.
6. MINOR commits `assert_names_commit`, `assert_forbids`: `contains` only. Mutant A blames every commit of the range for each fault, also in `every_commit_of_the_range_is_checked` and `all_faults_are_named_in_one_run`; mutant B prints all 14 names for one forbidden file. Repair: also assert that good commits and the other names are absent, and pair rule with commit.
7. MINOR test_run `row_of_each_kind_counts_its_files_and_tests`: Files of unit is not checked; the comment says the sheet is silent, but it says that src/ counts only as Tests (expected here: 2). Mutant with 999 is green. Repair: drop the exception.
8. MINOR test_run, same test: the header `| Kind | Files | Tests | Result |` is never asserted; a mutant without it is green. Repair: assert it, as coverage does.
9. MINOR test_run `faults_of_a_run_are_red`: passes on an empty output. Mutant hides all output of cargo and never names the file that did not run. The sheet does not ask for it in words. Repair: the output holds the planted result line, or the missing path.
10. MINOR guards `list_is_never_red`: passes on an empty output. In a shallow clone (no HEAD^1) the mutant ends with 0 and says nothing, which reads like "no guard file changed". The sheet is silent. Repair: decide it in the sheet, then demand a line that says there was nothing to compare.
Top risks: 3, 2, 4. app/tests/smoke.rs: no finding in this lens. Next step: the test writer closes 1 to 4 first; 9 and 10 need a word in the sheet.
Graph: used K-test-001, 003, 005, 006, 007, S-001, K-ci-003, 006, 009, 011, 016, 019, 025, 031, R-attacker-001 to 004. Proposed: (a) fact: `[[test]]` with another path keeps the name but runs another file, so compare paths, not names or totals (proof 2); (b) trap: "was not called, so it passes" proves nothing, and a stand-in that fails every call of a word hides the unguarded one (proof 3); (c) trap: a search in the source text of a script is satisfied by a comment (proof 4); (d) lesson of the attacker: check each promise in a test's comment against its assertions (proof 1, 7).
Script: a small runner that applies one named break at a time, runs the tests of one part, lists what stayed green and restores the files. Each test attacker writes it again; a script does it the same way every time and never forgets to restore. My own was a throwaway.
Deviations: gitleaks not fetched, no test in my three parts needs it. I ran the 33 tests named above, not the other 50; I read makefile.rs, coverage.rs, files.rs and main.rs and searched the rest for the script names: nothing there checks these outputs. No commit, no push, both repositories unchanged.

## Attacker 3: mutants of the detail rules
DONE t-037 test attack 3 (mutants of the detail rules), commit 1f88fea: 2 blockers, 8 majors, 4 minors. 114 mutants, 61 killed, 53 stayed green (some of those change nothing). Baseline 83 of 83 green. "Green" below = platform_ci, compose_test_db and testkit (container, root_files, workspace) all pass. Batches left out the modules test_run and commits; one mutant each of 1, 2, 3, 4, 5, 8 and 10 was run again with all 83.
1. BLOCKER leaks::key_in_a_merge_commit_is_found: `--first-parent` in --log-opts stays green. HEAD of a pull request is GitHub's merge, so none of its commits is read. Real gitleaks: 3 commits and 1 leak becomes 2 commits, `no leaks found`, exit 0. Repair: key in a commit of the side branch, then merge, must be red.
2. BLOCKER makefile::failure_of_a_call_is_red: it leaves out `coverage`. `|| true` or `-` in that recipe stays green. Real make with a docker stand-in, 12.00 % and exit 1: ci-coverage.sh writes `| app | 12.00% | 80 | ok |`, exit 0. Repair: add `coverage m=app` to the failure test.
3. MAJOR workflow::no_variable_switches_a_check_off: a list of 7 forbidden names. `SHELLOPTS: noexec` and `BASH_FUNC_make%%: '() { :; }'` stay green; real bash with a script file: a failing make word ends with 0. `GH_TOKEN: ${{ github.token }}` is green too. Repair: allow only CI_END in any env of ci.yml.
4. MAJOR workflow::job_has_only_plain_settings: `defaults.run.working-directory` (job or workflow) stays green; make then takes the Makefile of that folder, a do-nothing one gives exit 0. Repair: `defaults` holds only run.shell.
5. MAJOR workflow::new_push_stops_only_the_older_run_of_its_pull_request: PUSH is only `dev`. Group `github.ref == 'refs/heads/dev' && github.run_id || github.ref` is green, so by the expression a second push to main cancels the first and that commit stays unchecked. A second `concurrency` at the job (group `ci`) is green too, because only the first one found is read. Repair: a push to main as an event; exactly one concurrency.
6. MAJOR leaks (all): options that narrow the scan stay green: `--enable-rule github-pat` (an AWS key passes), `--max-count=100`, `--diff-filter=A` (key added to an existing file), a path exception (`-- . :!blueprint`); each seen with real gitleaks: leak in the history, exit 0. `--since` and `--max-target-megabytes 1` are green in the suite, effect not run. Repair: a gitleaks stand-in that compares the whole call, a key of a second rule, a key in an existing file.
7. MAJOR no test: variables in `environment:` of compose.yaml or ENV of the Dockerfile. `RUSTFLAGS=--cap-lints=allow` is green, real `clippy -D warnings` goes from 101 to 0. `GITLEAKS_CONFIG_TOML` is green when the script has no `--config`; real scan finds nothing, with `--config` it does. Repair: allowlist of the variables; demand `--config .gitleaks.toml`.
8. MAJOR coverage::crate_with_code_and_no_test_is_red: all planted code has `fn` at the start of a line. A script that looks for `^(pub )?fn ` is green, so a crate with only methods, `async fn` or `pub(crate) fn` is `no code yet`. Looking only in files named lib.rs and rows.rs is green too. Repair: an indented fn, an `async fn`, another file name.
9. MAJOR makefile::coverage_is_measured_with_the_locked_packages and testkit coverage_has_a_limit_for_each_crate: `--ignore-filename-regex kernel`, `--lib`, `--no-run`, `--ignore-run-fail` stay green, against "nothing is left out" (effect not run with real llvm-cov). Repair: compare the whole call.
10. MAJOR files::image_has_the_pinned_tools_of_the_checks: green with `sha256sum -c - || true`; with a sum loaded from the same server beside any ARG of 64 digits; with `ADD --chmod=755 https://...` without a checksum (only the text `ADD http` is looked for). Repair: hides_a_failure on the Dockerfile, every ADD of a URL needs --checksum, the sum must stand in the same command or in the variable it uses.
11. MINOR coverage: `ok` stays green for exit 0 without a table, and for exit 2 with a good table (script compares only the number). A crate without src/lib.rs, or one skipped by name, may have no row. Repair: one row for each case.
12. MINOR files: `cargo install cargo-audit` without version, and cargo-llvm-cov without --locked, are green.
13. MINOR leaks: `--verbose --redact=10` is green, only the whole key is looked for. A third line in .gitleaksignore is green (the reviewer sees that file).
14. MINOR workflow: a second workflow with `run: echo ${{ github.event.pull_request.title }}` is green; so is the smoke step named `Unit tests`, or a step without a name.
Held: each of the 14 forbidden names, each of the 13 guard patterns, limits 80/95, FORCE, --locked, -D warnings, --deny warnings and --ignore, the gitleaks digest, rights, credentials, time limit, the `if`, --text, --remerge-diff, -m, --cc, --all, 0 commits.
Graph: used K-test-001, 005, 006, 007, 009, S-001, K-ci-002, 007, 010, 014, 022, 029, 033, 034, R-attacker-003, 005. New, proof above: K-ci `--first-parent` hides every commit of a pull request from gitleaks (1); K-ci SHELLOPTS=noexec or BASH_FUNC_make%% makes each bash step green (3); K-ci RUSTFLAGS=--cap-lints=allow beats clippy -D warnings, GITLEAKS_CONFIG_TOML replaces the rules without --config (7); K-test a list of forbidden options or variables always lacks one, compare with the allowed ones (3, 6, 9); skill for S-001: when the test program has its folder built in, bind-mount each copy over that folder with `unshare -m`, then mutants run in parallel without a new build.
Script: a mutant runner (list of file, old, new; parallel; prints killed or survived) would do this for every test attack: the same each time and faster. Mine is a throwaway in the scratch folder.
Deviations: more than 20 lines, because 14 findings carry their proof; nobody said yes. The checkout stood on 1f88fea for reading and is back on its branch, unchanged. Nothing committed or pushed.

## Round 2, attacker 1
DONE · t-037 (T037a) test attack, round 2, attacker 1 (lenses 4, 1-3 on the repairs, 5), commit 5c36e78: 1 blocker, 7 majors, 7 minors.
Baseline PROVEN: 4 green, 81 red as ordered; with my throwaway solution 85 of 85, plus compose_test_db and testkit. 28 mutants, 1 control mutant went red. "Green" = all of these suites pass with the mutant. Each effect was run on planted input next to the good solution (red there), unless a line says otherwise.
1. BLOCKER · makefile::failure_of_a_call_is_red · It runs only without GITHUB_STEP_SUMMARY, and GitHub always sets it. Mutant for the four test words: with a summary, `$(RUN) ...; chmod a+r "$$GITHUB_STEP_SUMMARY"`. Green. Real make, docker ends with 1: 2 without a summary, 0 with one. So all four test steps can never be red on GitHub. Repair: let each call fail with and without a summary.
2. MAJOR · test_run::faults_of_a_run_are_red · Planted output is tiny. `printf "$output" | grep -q ignored` under pipefail: grep stops at its hit, printf dies by SIGPIPE, the hit is lost. Green; an ignored test followed by about 300 KB of output gives `ok`, exit 0. Same style in ci-commits.sh: a credit line followed by about 200 KB of text gives exit 0. Same for ERR in ci-leaks.sh: green, effect not run. Repair: each fault once with a lot of text behind it.
3. MAJOR · test_run, no test for a retry · `cargo test ... || cargo test ...` is green; a test that fails once and then passes gives `ok`, exit 0. It hides just the races the two runs look for. Repair: a stand-in that fails only at its first call; must be red.
4. MAJOR · audit::check, test_run, leaks · Each tool fails with one code or text only. Green: (a) audit red only on `denied warning`: advisory list not loaded, or `3 vulnerabilities found!`, exit 0; (b) audit skipped on `couldn't fetch advisory database`, exit 0; (c) tests red only on 101: cargo killed (137) after the first crate, unit is `ok`; (d) the exit code of `cargo test --doc` lost: doc tests that do not build, unit is `ok`; (e) gitleaks red only on 1: killed after its count line, exit 0. Repair: answers with 137, with another error text, and a build error of the doc tests alone.
5. MAJOR · no test for a missing tool · `command -v X || exit 0` is green for cargo (audit, tests), gitleaks, git, and docker in `ci-image`. Run without the tool: exit 0 for gitleaks, cargo audit and docker; git and the tests step not run. Repair: a PATH without the tool, must be red.
6. MAJOR · leaks::scan_of_0_commits_is_red · A script that is red only on the text `0 commits scanned` is green; gitleaks that prints nothing and ends with 0 gives exit 0. Repair: a stand-in without the count line.
7. MAJOR · commits::start_of_the_script_has_40_digits · The planted repository lacks START, so the script stops at its first git call and the range is never seen. Mutant: 40 digits for the ancestor check, `${start:0:7}..$end` for the range. Green; with a tag of that short name a wrong address gives exit 0 (K-ci-009). Repair: check every git call of a run that gets to the end, with CI_START.
8. MAJOR · makefile::coverage_leaves_nothing_out · Whole call compared only for app and identity. `--ignore-filename-regex http` for m=kernel alone is green (effect on real llvm-cov not run). Repair: every crate of repo_crates().
9. MINOR · guards · A git diff that dies (128) in `done < <(git diff ...)` gives exit 0 and an empty list, which reads as "no guard file changed". My good solution ends with 128, against "never red". Decide it in the sheet: a line that says the list failed.
10. MINOR · test_run `another file ran` · A match without an anchor takes `tests/old/orders.rs` for `tests/orders.rs`: green, exit 0. Repair: other folder, same file name.
11. MINOR · coverage::crate_with_code_and_no_test_is_red · A pattern without `const fn`, or a search only two folders deep, is green; such a crate becomes `no code yet`, exit 0. Repair: a file three folders deep, a `const fn`.
12. MINOR · files::image_sets_only_the_known_things · `sha256sum -c - | cat && ...` is green; in sh a wrong sum goes on. Repair: no pipe behind the sum.
13. MINOR · sheet · cargo that ends with 0 and runs nothing (also with an error text) gives `no test yet`, green, for unit, in a correct solution too: tests inside src/ have no line that must appear. Likewise cargo audit with 0 and an error text. Decide in the sheet whether each src/ needs its `Running unittests` line.
14. MINOR · too strict, both red for a correct solution: commits::blamed refuses the rule as a heading with the commits below it; files::calls_another_makefile takes the words `make coverage` in an echo for a call. The sheet demands neither. Loud, so cheap.
15. MINOR · workflow · Two runs by hand on main may share a group (green): the event BY_HAND is only on dev.
Lens 5: 10 of 10 runs green in random order, with leftovers of a killed run: 5 under load average 9, 5 at once with 1, 2, 4, 32, 32 threads. Two runs at the same moment in one target/ disturb each other (4 and 17 red); the CI never does that, no finding. Time limit: GitHub ends the job itself, no finding. Test database: a failing test-db.sh is red; its death during the tests is only cargo's own red, not run.
Top risks: 1, 2, 4. Next step: the test writer closes 1 to 8; 9 and 13 need a word in the sheet.
Graph: used K-test-001, 005, 006, 008, 010, S-001, K-ci-002, 006, 009, 016, 022, R-attacker-001, 005. Proposed: K-ci "`printf | grep -q` under pipefail loses a hit in a long output; use `<<<`" (2); K-test "plant each fault in the state of GitHub too, with its variables set" (1); K-test "a stand-in that knows one exit code hides a script that knows only that one" (4); K-test "a run that stops at its first call proves nothing about the later ones" (7).
Script: the mutant runner (list of edits, bind mount, parallel, control first); this is the third attack that writes it again. My control showed a missing gitleaks in PATH before I trusted a result.
Deviations: more than 30 lines, because 15 findings carry their proof; nobody said yes. I read all of graph/knowledge/ci.md, more than PROTOCOL §2 allows. The throwaway solution stands in a scratch git repository with one local commit. Nothing committed or pushed in barpraza-server or the harness.

## Round 2, attacker 2, with the list of edge cases
DONE · t-037 (T037a) test attack, round 2, attacker 2 (lenses 6 to 10), commit 5c36e78: 1 blocker, 2 majors, 5 minors.
Baseline PROVEN: 4 green, 81 red as ordered; with my throwaway solution 85 of 85, plus compose_test_db and testkit. My ci-tests.sh also ran with real cargo: smoke 1, e2e none, unit none, integration 191 tests, all exit 0. "Green" = all these suites pass with the mutant; control mutants went red.
1. BLOCKER (lens 10, the wrong implementation) · `planted.rs`, `command()` clears the environment and sets none of GitHub's own variables, and in the CI the suite runs in a container that lacks them too. Three lines in the Makefile, `ifdef GITHUB_ACTIONS / MAKEFLAGS += -n / endif`: green. I then ran all steps of ci.yml with GitHub's variables, docker always failing and one wrong address: 15 of 15 steps green (good solution: 1 of 15). Same class, all green in the suites: `ifdef CI` with `RUN = true` (10 of 15), `exit 0` in ci-commits.sh when GITHUB_ACTIONS is set, and ci-guards.sh writing `MAKEFLAGS=-n` to `$GITHUB_ENV` (14 of 15). It takes a careless or hostile line, but then nothing on GitHub is red. Repair: set `CI=true` and `GITHUB_ACTIONS=true` in `command()`; plant files for GITHUB_ENV, GITHUB_PATH and GITHUB_OUTPUT that must stay empty. Tried for the two variables: good solution green, the Makefile and ci-commits mutants red. The planted files are not tried.
2. MAJOR (8, 10) · `workflow::steps_stand_in_their_order_with_their_names` · `steps.retain(..)` drops every step it does not know. A step `make -f Makefile fmt` before Format is green, and real cargo shows that the format check then ends with 0 on badly formatted code (1 before). A step `ci-prepare` that writes to GITHUB_ENV is green too: 16 of 16 steps green on faults. Repair: delete that one line; a later task adds its step to STEPS. Tried: good solution green, both mutants red.
3. MAJOR (6, 7) · `commits::*` · The longest planted range has about 30 commits, but START never moves, so the real range only grows (10 today). `git rev-list --max-count=100` is green; a wrong address followed by 110 good commits gives exit 0. Repair: one bad commit with some 150 behind it, or compare the calls that give the range.
4. MINOR · `guards` · (a) `--diff-filter=AMD` is green; a Makefile replaced by a link is then not listed. (b) The names compose.yaml and compose.test.yaml in place of `compose*.yaml` are green, so a new compose.prod.yaml is not listed. (c) A folder named `<!--x` with a build.rs is written raw; GitHub should show an empty line there (rendering not proven). Repair: a type change, a third compose file, a name with `<`.
5. MINOR · `leaks::assert_no_orders` · Only harmless file names. With `--verbose`, which the tests allow, a key in a file `n<newline>::error::x` prints a line that starts with `::`, and also the author's name and address. Repair: such a file name; decide in the sheet whether --verbose is allowed.
6. MINOR · `commits::wrong_addresses_are_refused` · No empty address: a script that skips it is green.
7. MINOR · `coverage::crate_without_a_table_or_with_an_error_is_red` · Only code 2; a script that is `ok` when make is killed (137) after its table is green.
8. MINOR · sheet, please decide: are skip words forbidden in any case; does a blank before a credit line count; a key in a commit message is not seen by gitleaks (run: exit 0), so it belongs under Known.
SENTENCES WITHOUT A TEST beyond these and the first attacker's: "steps 2 to 7 run no code of the pull request" (2 breaks it), "no text of others unprepared into the output" for ci-leaks (5). No other promise without a test found.
SIZE AND TIME: 24 s one after the other, 8 s in parallel on 4 cores; `faults_of_a_run_are_red` alone 6.8 s. It runs three times in the CI, fine for a limit of 20 minutes.
WHAT CAN GO (read, not tried): about 200 of 3611 lines, if the sheet fixes three texts. (a) The exact docker call: options_of, problems_of, path_inside, hands_over in makefile.rs, about 65 lines. (b) The three expressions of ci.yml word for word: expression.rs (100 lines) and its events. (c) The line `<rule>: <40 digits>`: `blamed`, which also ends the first attacker's 14.
DOUBLED: fetch-depth is checked 3 times, the branches 3 times, useDefault twice; all under names of the plan, so the names stay and the bodies can call one helper. Once every crate is compared in makefile::coverage_leaves_nothing_out, testkit coverage_has_a_limit_for_each_crate checks nothing more. The strict crates stand in 3 places (container.rs, coverage.rs, Makefile), so 80 to 75 must change in each.
HARD TO READ: CARGO_STAND_IN (70 lines of sh; the `sed` that doubles the count and `set -f` need a comment each). Names of the plan that say something else than they check: ..rabbitmq_definitions_json, ..moderate_audit_advisory, ..both_machines, ..any_and_non_null_assertions; "Adapted" stands above them, enough.
Top risks: 1, 2, 3. Next step: the tester does 1 and 2 first (three lines), then 3, then the entries `missing` below.
Graph: used K-test-001, 005, 006, 010, 012, 013, S-001, K-ci-009, 025, 033, 036, 038, R-attacker-003, 005. Proposed: K-test "a test that clears the environment never sees a switch on CI or GITHUB_ACTIONS; set them in every planted run" (1); K-ci "a step can change all later ones through GITHUB_ENV; plant the file and hold it empty" (1); K-test "a list that skips unknown entries lets a step in that repairs the fault before the check" (2); K-test "a range that only grows needs a planted one longer than any round limit" (3); K-ci "gitleaks does not read commit messages, and --verbose prints file names raw" (5, 8). K-ci-033 is now PROVEN on the side of make.
Script: the mutant runner (list of edits, bind mount, 4 at once, control first), written for the fourth time; and a small runner that starts the steps of ci.yml with GitHub's variables and failing tools. The second found the blocker.
Deviations: longer than 30 lines beyond the list of edge cases; nobody said yes. I read all of graph/knowledge/ci.md, more than PROTOCOL §2 allows. One read-only call of `gh api markdown` to check 4c was refused by the environment. The throwaway solution is one local commit in a scratch clone; nothing committed or pushed in barpraza-server or the harness.

LIST OF EDGE CASES (written before I read the tests, then compared). "A1 n" = missing, already finding n of the first attacker of this round. "R2 n" = my finding above.
COMMITS (module commits)
- empty range: empty_range_is_refused
- START unknown, no ancestor, default START not there: missing_start_is_refused_with_a_hint
- branch older than START: branch_from_before_the_start_has_to_merge_dev
- tag with the short number: start_of_the_script_has_40_digits, A1 7
- START itself bad: commits_up_to_the_start_are_not_checked
- HEAD^2, GitHub's own merge, unknown end: range_ends_at_ci_end
- CI_END empty (the workflow test allows it on a push): missing
- bad commit first, in a side branch, in the merge: every_commit_of_the_range_is_checked
- range over 100 commits: missing, R2 3
- address with a wrong end, a wrong start, GitHub as author: wrong_addresses_are_refused
- empty address: missing, R2 6
- address in capitals: missing (sheet is silent)
- .mailmap: mailmap_does_not_hide_an_address
- credit line in subject, in the middle, upper and lower case: credit_lines_are_refused; mid-line is good: good_commits_are_accepted
- credit line with CRLF, with broken bytes, in latin1: missing (my solution refuses all, in C and in C.UTF-8)
- credit line after blanks: missing, R2 8
- each skip word: skip_words_are_refused; in capitals: missing, R2 8
- very long message: A1 2
- empty message: missing
- message or name that starts with `::`: missing for messages (only rule and number may be printed, and assert_says_nothing_of_others holds the word planted)
- several faults in one commit and in one run: all_faults_are_named_in_one_run
- git fails at each call, no repository: failing_git_is_red; git missing: A1 5
- replace refs, git settings of the user: cannot happen (the checkout fetches neither)
FORBIDDEN FILES (module commits)
- 14 names, root, folder, ñ, line end in a folder: forbidden_files_are_refused_in_any_folder
- .cargo as folder and as link: cargo_settings_are_refused_as_folder_and_as_link
- other names as a link: missing (git lists them the same way)
- .cargo as a submodule: missing
- similar names, file git does not know: files_with_similar_names_are_accepted
- line end inside the file name itself, such as `a<newline>makefile`, must be good: missing
- very long list of files before or after the hit: missing (K-ci-038)
GUARD FILES (module guards)
- each path changed, others not: changed_guard_files_are_listed, only_changed_guard_files_are_listed
- added: file_names_are_no_orders; removed, renamed: removed_and_renamed_guard_files_are_listed
- file becomes a link: missing, R2 4a; only the mode changes: missing
- a third compose file: missing, R2 4b; compose file in a sub folder: missing (sheet is silent)
- changes of dev, merge: changes_of_dev_are_not_listed; CI_START and CI_END: only_changed_guard_files_are_listed
- no HEAD^1: first_commit_has_nothing_to_compare; git diff dies: A1 9
- `::`, line end, ñ in a name: file_names_are_no_orders; `<`, backtick, `|`: missing, R2 4c
- summary set, not set, not overwritten: changed_guard_files_are_listed, run_with_summary
LEAKS (module leaks)
- key taken away later, gitleaks:allow: leaked_key_is_found
- key in a branch, only in the merge: key_behind_a_merge_is_found
- key in a binary file: only `--text` in check_call, no planted one: missing
- key of another rule, in an existing file: held by the whole call in check_call
- named false hit, same key elsewhere: named_finding_is_ignored_in_its_commit_only; only two are named: only_the_known_findings_are_ignored
- 0 commits, 10 commits: scan_of_0_commits_is_red; no count line: A1 6
- git error early and late, no repository: git_error_is_red
- gitleaks missing: A1 5; killed: A1 4; long output: A1 2
- key in the output: assert_leak; file name with `::`: missing, R2 5
- key in a commit message: not seen by gitleaks, R2 8; key in a zip: not run, for Known
- shallow clone: cannot happen in the CI (checkout_comes_first_with_the_whole_history)
PACKAGES (audit::check)
- none, warning, whole call: held
- other error text, killed: A1 4; cargo missing: A1 5; exit 0 without a scan: new sentence of the sheet, tests follow
- exception by a file: cannot happen (.cargo is forbidden); by an option: held by the whole call
TESTS (module test_run)
- each kind, names on the edge, smoke/main.rs, helper folders: each_file_runs_in_the_step_of_its_kind_and_in_no_other
- default threads and one, RUST_TEST_THREADS set outside: tests_run_with_default_threads_and_with_one
- failed, ignored, 10 ignored, no result, another path, fault in one of the two runs, same path in crates: faults_of_a_run_are_red
- another folder with the same file name: A1 10; killed, doc tests do not build: A1 4; retry: A1 3; long output: A1 2; cargo missing: A1 5
- new file or crate: test_files_of_every_crate_are_looked_for; file named: files_that_did_not_run_are_named
- kind without a test: kind_without_a_test_is_green_and_says_so; build error or only ignored there: fault_is_not_taken_for_a_kind_without_a_test
- unknown, empty: unknown_kind_is_red; two kinds at once: missing
- a test name that holds `ignored`: held by the stand-in
- src/ that did not run: new sentence of the sheet; crate with only src/main.rs: missing (all planted crates have a lib.rs)
- programs in src/bin/: missing; tests in examples/ and benches/: never run, no word in the sheet
- blank in a file name: missing
- crate outside app, crates/, modules/: cannot happen (testkit workspace_has_every_member)
- tests left out with --skip or a filter: held by the stand-in
COVERAGE (module coverage)
- each crate, both limits, once: every_crate_has_a_row_with_its_limit
- 74.99, 75, 79.99, 80, 94.99, 95: known, tests follow
- red first, middle, last: crate_under_its_limit_is_red_at_the_end
- 0 %, method, async, sub folder: crate_with_code_and_no_test_is_red; const fn, deep folder: A1 11
- no code, code only in tests/: crate_without_code_is_not_measured; `fn ` only in a comment: missing (loud: llvm-cov ends with 1)
- nothing measured: run_that_measures_nothing_is_red
- build error, no table, good table with an error: crate_without_a_table_or_with_an_error_is_red; make killed: missing, R2 7; make missing: missing
- crate folder without src/: missing (a script that does not look for it is green)
- printed without a summary: table_is_printed_without_a_summary
WORKFLOW (module workflow, main.rs)
- branches, no path filter: the plan tests in main.rs; order, names, no step twice: steps_stand_in_their_order_with_their_names
- unknown extra step: missing, R2 2
- second job ci, name by expression: one_workflow_has_one_job_named_ci; by hand: run_by_hand_has_another_name
- if, continue-on-error, services, container, matrix: every_step_after_the_checkout_runs_after_a_fault, job_has_only_plain_settings, unit_yml_never_ignores_a_failure
- groups: new_push_stops_only_the_older_run_of_its_pull_request; by hand on main: A1 15
- env, rights, credentials, pins, cache, secrets, expressions in run: held, one test each
- variables of GitHub (CI, GITHUB_ACTIONS): missing, R2 1; writes to GITHUB_ENV, GITHUB_PATH: missing, R2 1
MAKE AND IMAGE (modules makefile, files)
- file named like a word, FORCE: files_with_the_name_of_a_word_change_nothing
- failing call: failure_of_a_call_is_red, with a summary: A1 1; two calls in one word: each_word_calls_its_tool_or_script
- options of docker, user, summary in the container: problems_of, container_of_the_tests_gets_the_summary
- script not executable, no pipefail: scripts_stop_at_the_first_fault
- MAKEFLAGS, include or a variable switched on by the environment: missing, R2 1
- compose settings, Dockerfile variables, sums: workspace_service_sets_only_the_known_things, image_sets_only_the_known_things, image_has_the_pinned_tools_of_the_checks; pipe behind a sum: A1 12
