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

## K-ci-057 — Two containers that fill the empty volume `cargo-registry` at the same time clash
- Status: PROVEN
- Verified: 2027-01-01 · Source: auditor 1 of t-911
- Detail: `failed to open .../.cargo-ok: File exists (os error 17)`; the step is red for the wrong reason. Start parallel runs only after Lint or Build has filled the volume.

## K-ci-062 — GitHub obeys `##[command]` anywhere in a line, not only `::` at its start
- Status: PROVEN
- Verified: 2027-01-01 · Source: security check of t-913, read in the source of actions/runner
- Detail: a name of a stranger that a script prints needs `##[` changed too. Repair: t-914.

## K-ci-068 — Thirty small traps of the CI core are already held by its tests
- Status: PROVEN
- Verified: 2027-01-01 · Source: t-037, t-911, t-913
- Detail: read graph/archive/ci-core.md before a change of `scripts/make/ci/` or of the workflow. It holds the numbers 003, 005, 009, 011, 017, 019, 023, 025, 028, 030, 041, 046, 054, 056, and since t-919 008, 010, 015, 016, 018, 020, 021, 026, 027, 031, 033, 034, 036, 037, 039, 042, and since t-927 049, 050, 051, 052, 053, 055, 058, 059, 060, 061, 063, 064, 065, 066, 067, 069, 070, 071.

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

## K-ci-075 — Shell jobs at the same time: `wait -n -p` loses one, xargs stops at 255
- Status: PROVEN
- Verified: 2027-01-02 · Source: test writer of t-930, bash 5.2.21
- Detail: `wait -n -p pid <ids>` gives 127 and no pid for a call that has already ended (4 of 200 runs). xargs starts nothing more after a child that ends with 255. Let each call write its exit code into a file of its own. To prove that a red one does not stop the others, run with one core. A plain command with `&` ignores SIGINT, one inside of a function with `&` does not. `wait -n` under `set -e` ends the script with the code of a killed job. A last `wait` without ids ends with 0 also after a killed job: only the missing file with the code shows it. A hostile test can always turn its own step green (it can overwrite the last lines of the running script): do not harden single temp files, the guard is the review. `cargo test --test` takes a glob, and a file `--help.rs` ends with 0 without a test: only the list of the files that ran shows it.
