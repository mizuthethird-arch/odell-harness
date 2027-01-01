# Knowledge: scripts and tests of the CI

## K-ci-045 — A test file that no `mod` line names never runs, and everything stays green
- Status: PROVEN
- Verified: 2027-01-01 · Source: auditor 1 of t-037, run with the real tools
- Detail: a red test in `tests/bills/vat.rs` (folder without main.rs) or in `tests/logging/lost.rs` (no `mod lost;`) is not compiled. All steps were green. The same holds for `src/lost.rs`.

## K-ci-047 — llvm-cov has a TOTAL of 0 lines and ends with 1 on a crate that holds only traits
- Status: PROVEN
- Verified: 2027-01-01 · Source: auditor 1 of t-037, run with the real tools
- Detail: `fn ` stands in the source, but there is no line to measure: `TOTAL ... 0 0 -`. A module that has only its ports would turn the CI red.

## K-ci-048 — A search for `test]` misses tests, and git names a link only by its mode
- Status: PROVEN
- Verified: 2027-01-01 · Source: attacker 1 of t-911, planted in scratch
- Detail: `#[tokio::test(flavor = ..)]` and a lost parent file hold no `test]`, so check every `.rs` file for its mod line. A pathspec without a slash at its end lists the whole folder; find links by mode 120000 in `git diff --raw`.

## K-ci-049 — `git rev-parse HEAD^1` ends with 1 in a shallow clone as for a first commit
- Status: PROVEN
- Verified: 2027-01-01 · Source: attacker 1 of t-911
- Detail: `git cat-file commit HEAD` still names the parent; read only the lines above the first empty one.

## K-ci-050 — `git clone --depth 1 <path>` makes a full clone, and a pipe into `sed '/^$/q'` is red for long input
- Status: PROVEN
- Verified: 2027-01-01 · Source: attacker 2 of t-911
- Detail: only `file://<path>` keeps the depth (1 commit against 2). Under pipefail a reader that stops early ends the pipe with 141; read into a variable first (see K-ci-038).

## K-ci-051 — cargo llvm-cov leaves out more files than those in `tests/`
- Status: REPORTED-ONLY
- Verified: 2027-01-01 · Source: attacker 2 of t-911, src/report.rs of cargo-llvm-cov 0.9.4
- Detail: also `examples/`, `benches/`, `tests.rs`, `*_tests.rs` and `*-tests.rs`, inside `src/` too. Adds to number 010 in graph/archive/ci-core.md.

## K-ci-052 — In a crate root such as `tests/a.rs`, `mod x;` means `tests/x.rs`, not `tests/a/x.rs`
- Status: ASSUMED (rules of Rust, not run)
- Verified: 2027-01-01 · Source: test writer 1 of t-911
- Detail: a check that takes `d.rs` as the parent of `d/x.rs` misses a lost file there.

## K-ci-053 — Inside `$( a; b )` bash goes on when `a` fails, also under `set -euo pipefail`
- Status: PROVEN
- Verified: 2027-01-01 · Source: test writer 2 of t-911, a failed call of git left ci-guards.sh green
- Detail: the same holds for `<<< "$(git ...)"`. Join the calls with `&&`, or read each one into a variable of its own first. `if step_x; then` switches `set -e` off inside of step_x in the same way: a wrong sha256 did not stop it (t-904). Start the step as a program of its own.

## K-ci-055 — A failing test can print the very line that a script looks for in the same output
- Status: PROVEN
- Verified: 2027-01-01 · Source: attacker of the tests of t-911; our own tests print an empty TOTAL row when they fail
- Detail: look for the failure first (`test result: FAILED`, `error: test failed`), and take the last row, not the first.

## K-ci-057 — Two containers that fill the empty volume `cargo-registry` at the same time clash
- Status: PROVEN
- Verified: 2027-01-01 · Source: auditor 1 of t-911
- Detail: `failed to open .../.cargo-ok: File exists (os error 17)`; the step is red for the wrong reason. Start parallel runs only after Lint or Build has filled the volume.

## K-ci-058 — A search for `^error: test failed` misses the line when a test leaves an unfinished line before it
- Status: PROVEN
- Verified: 2027-01-01 · Source: security check of t-911
- Detail: the output becomes `xerror: test failed`. Searching for words of a failure is the wrong way: a build error, a failing build.rs (both 101) and a killed run (137) say other words. Ask for the good sign: the last `*** [` line of make ends with `Error 1`, and `error: test failed, to rerun pass` stands nowhere (planted by the attackers of t-913).

## K-ci-059 — `find -L` follows a link of a stranger out of the repository
- Status: PROVEN
- Verified: 2027-01-01 · Source: security check of t-911
- Detail: a committed link to `/` makes it walk the whole machine; only names come out, but the run ends by its time limit. `grep -R` does the same; `grep -r` does not follow a link that it meets inside the folder (auditor 1 of t-913).

## K-ci-060 — `cargo test` ends with the number of a test program that calls `exit(n)`, not always with 101
- Status: PROVEN
- Verified: 2027-01-01 · Source: attacker of the plan of t-913, cargo 1.101.0 ended with 1
- Detail: with `--no-fail-fast`, or with a red test file before it, it ended with 101. An exit code alone does not tell a failing test from a crate under its limit.

## K-ci-061 — A variable named `make` in a CI script turns `scripts_stop_at_the_first_fault` red
- Status: PROVEN
- Verified: 2027-01-01 · Source: test writer 3 of t-913, green after the new name
- Detail: the test reads `make ` as a call of make without `-f Makefile`, also inside awk. Give the variable another name.

## K-ci-062 — GitHub obeys `##[command]` anywhere in a line, not only `::` at its start
- Status: PROVEN
- Verified: 2027-01-01 · Source: security check of t-913, read in the source of actions/runner
- Detail: a name of a stranger that a script prints needs `##[` changed too. Repair: t-914.

## K-ci-063 — make expands what stands in `make "m=$name"`
- Status: PROVEN
- Verified: 2027-01-01 · Source: security check of t-913, planted folder name
- Detail: check a name for letters, digits, `_` and `-` before it goes to make. Repair: t-914.

## K-ci-064 — `git log --remerge-diff` writes into .git/objects, so a read-only .git breaks the leak scan
- Status: PROVEN
- Verified: 2027-01-01 · Source: researcher of t-916, 120 commits scanned after the repair
- Detail: in ci-leaks.sh export `GIT_ALTERNATE_OBJECT_DIRECTORIES=$PWD/.git/objects` and `GIT_OBJECT_DIRECTORY=$(mktemp -d)`. Mount .git in the long form with `create_host_path: false`. `--volume …:rw` does not lift a read-only mount.

## K-ci-065 — A loop `while read` loses its other rounds when a command in it reads the input
- Status: PROVEN
- Verified: 2027-01-01 · Source: attacker of the plan of t-907, run with git, bash and make
- Detail: A list of 15 steps ended green after the first. Read the list first, and give each command `< /dev/null`.

## K-ci-066 — `MAKEFILES` turns a failing make target green
- Status: PROVEN
- Verified: 2027-01-01 · Source: attacker of the plan of t-907, run with git, bash and make
- Detail: A list of forbidden variables always has a hole. Start with `env -i` and name the allowed ones.

## K-ci-067 — `git merge` ends with 1 only for a conflict
- Status: PROVEN
- Verified: 2027-01-01 · Source: attacker of the plan of t-907, run with git, bash and make
- Detail: Without an identity, with a signature that fails or in a shallow clone it ends with 128. Do not call every failure a conflict.

## K-ci-068 — Thirty small traps of the CI core are already held by its tests
- Status: PROVEN
- Verified: 2027-01-01 · Source: t-037, t-911, t-913
- Detail: read graph/archive/ci-core.md before a change of `scripts/make/ci/` or of the workflow. It holds the numbers 003, 005, 009, 011, 017, 019, 023, 025, 028, 030, 041, 046, 054, 056, and since t-919 008, 010, 015, 016, 018, 020, 021, 026, 027, 031, 033, 034, 036, 037, 039, 042.

## K-ci-069 — `cp file target` follows a link at the target and in its folders
- Status: PROVEN
- Verified: 2027-01-01 · Source: security check of t-907
- Detail: In a checkout of a stranger compare `realpath -m` of the target with the expected path first, and ask `[ -f ]` too: when the target is a folder, `cp` copies into it and follows a link of the same name inside.

## K-ci-070 — `env -i NAME=value program` shows every value in the list of processes
- Status: PROVEN
- Verified: 2027-01-01 · Source: security check of t-907
- Detail: Give `env` only names, as `--unset=<name>`, and let the allowed variables be inherited. Read the names from `env -0`: it also shows `SHELLOPTS`, exported functions and names that bash cannot use. Compare whole names, or `PATH HOME` gets through.

## K-ci-071 — `wait $!` after `mapfile < <(program)` can fail although the program ended well
- Status: PROVEN
- Verified: 2027-01-01 · Source: test writer 5 of t-907, 3 of 6000 runs, bash 5.2.21
- Detail: a script stops now and then for no reason. Write the output into a file, check the exit code, then read the file. A rare red test is a reason to run the suite a hundred times, not to start it again.

## K-ci-072 — `make ci` of barpraza-server: how to run it, and what it does not do
- Status: PROVEN
- Verified: 2027-01-01 · Source: t-907, six real runs
- Detail: On a worker machine of the cloud follow agents/factory/tasks/t-907-proxy-recipe.md (about 7 minutes, one run at a time). Only the last line `green: …` proves a run. It does not apply an `env:` line of a workflow step, and the workspace image has no program `kill`.

## K-ci-073 — A fingerprint of gitleaks from a shallow clone names the wrong commit
- Status: PROVEN
- Verified: 2027-01-01 · Source: builder of t-904
- Detail: old content counts for the commit at the edge of the clone. Run `git fetch --unshallow` before a line goes into `.gitleaksignore`.

## K-ci-074 — Prettier by npx runs code of the branch, and prints source lines
- Status: PROVEN
- Verified: 2027-01-01 · Source: security step of t-904, Prettier 3.10.3
- Detail: `.prettierrc.cjs` in any folder runs, and `node_modules/prettier` of the same version takes the place of the registry. A syntax error prints the line, with a secret in it. Outside of backticks Prettier turns `A_B … A_` into `A*B … A*`, and it pulls a paragraph right behind a list into the last item. Two npx runs at once with an empty cache clash (`ENOTEMPTY`).
