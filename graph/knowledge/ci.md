# Knowledge: CI

## K-ci-001 — A skipped required job counts as passed on GitHub
- Status: REPORTED-ONLY
- Verified: 2026-12-31 · Source: GitHub docs, read by the spec attacker
- Detail: the last job needs `if: ${{ always() }}` and is red unless every `needs.*.result` is exactly `success`. `!cancelled()` leaves the same hole when a run is cancelled.

## K-ci-002 — gitleaks can be green after scanning nothing
- Status: PROVEN
- Verified: 2026-12-31 · Source: measured by the first spec attacker of the CI core
- Detail: with a repository of another owner or a worktree mounted alone it ends with 0 and `0 commits scanned`. Red unless more than 0 commits were scanned. Merge commits need `--remerge-diff` in `--log-opts` (K-ci-014). It scans all fetched branches unless a range is given.

## K-ci-003 — A range before..after breaks after a force push
- Status: PROVEN
- Verified: 2026-12-31 · Source: measured by the first spec attacker of the CI core
- Detail: git ends with 128 and a pipe can turn that into 0. Use one fixed start commit; on a pull request the end is `HEAD^2`, because HEAD is the test merge of GitHub.

## K-ci-004 — The number of the user decides about target/ and the registry
- Status: PROVEN
- Verified: 2026-12-31 · Source: measured by the first spec attacker of the CI core
- Detail: GitHub machine 1001, image 1000: `Permission denied` on target/. Run the container with the number of the machine and a registry folder that this user may write.

## K-ci-005 — cancel-in-progress false still cancels a waiting run
- Status: REPORTED-ONLY
- Verified: 2026-12-31 · Source: GitHub docs, read by the spec attacker
- Detail: give runs of dev and main their own group with the id of the run.

## K-ci-006 — cargo test ends with 0 when a test is ignored, cargo audit when a warning is found
- Status: PROVEN
- Verified: 2026-12-31 · Source: measured by the first spec attacker of the CI core
- Detail: count `ignored` in the output; use `cargo audit --deny warnings`.

## K-ci-007 — A leak scan can be switched off inside the same pull request
- Status: PROVEN
- Verified: 2026-12-31 · Source: second spec attacker of the CI core
- Detail: `gitleaks:allow` in the line, `.gitattributes` with `-diff`, an own allowlist, or a fingerprint without a commit. Use `--ignore-gitleaks-allow`, `--remerge-diff --text` in `--log-opts`, a fixed config and ignore lines that start with 40 digits. `-v` prints the key: add `--redact`.

## K-ci-008 — Settings files can switch cargo tools off
- Status: PROVEN
- Verified: 2026-12-31 · Source: second spec attacker of the CI core
- Detail: an alias in `.cargo/config.toml` for fmt, clippy, llvm-cov or audit ends with 0; so does `disable_all_formatting`. A test holds that such files do not exist.

## K-ci-009 — A tag with the short hash as its name wins over the commit
- Status: PROVEN
- Verified: 2026-12-31 · Source: second spec attacker of the CI core
- Detail: the range had 0 commits instead of 2. Write all 40 digits and be red at 0.

## K-ci-010 — cargo llvm-cov does not count some files
- Status: PROVEN
- Verified: 2026-12-31 · Source: second spec attacker of the CI core
- Detail: undeclared files, code behind a feature, `src/tests/` and `*_tests.rs` give 0 countable lines. Take "no code yet" only when no file in `src/` contains `fn `.

## K-ci-011 — .mailmap hides the real address with %aE
- Status: PROVEN
- Verified: 2026-12-31 · Source: second spec attacker of the CI core
- Detail: use `%ae` and `%ce` for a check of addresses.

## K-ci-012 — One job is simpler and safer than several with a guard job
- Status: DERIVED
- Verified: 2026-12-31 · Source: second spec attacker of the CI core
- Detail: with one required job nothing can be skipped beside it, and the image is built once: about 5 to 10 minutes by the measured times.

## K-ci-013 — A pull request can rewrite its own guards
- Status: PROVEN
- Verified: 2026-12-31 · Source: second spec attacker of the CI core
- Detail: workflow, scripts, limits and their test can change together and stay green. Only the reviewer stops that; the run lists the changed guard files.

## K-ci-014 — -m repeats a false alarm of gitleaks under each merge id
- Status: PROVEN
- Verified: 2026-12-31 · Source: third spec attacker of the CI core
- Detail: an ignore line for the first commit does not cover it. Use `--remerge-diff --text`: only what the merge itself changed is shown, a key planted in a merge is still found.

## K-ci-015 — cargo llvm-cov started inside cargo llvm-cov multiplies without end
- Status: PROVEN
- Verified: 2026-12-31 · Source: third spec attacker of the CI core
- Detail: the inherited RUSTC_WRAPPER calls itself: 3267 processes after 3.5 s. Tests use stand-ins for cargo and docker.

## K-ci-016 — test = false or a cargo runner switches tests off with exit 0
- Status: PROVEN
- Verified: 2026-12-31 · Source: third spec attacker of the CI core
- Detail: demand for each test file a line `Running tests/...` and its own `test result:` line.

## K-ci-017 — rust-toolchain wins over rust-toolchain.toml, rustfmt.toml works in any folder
- Status: PROVEN
- Verified: 2026-12-31 · Source: third spec attacker of the CI core
- Detail: forbid such files in every folder, not only at the root.

## K-ci-018 — docker compose run builds a missing image
- Status: PROVEN
- Verified: 2026-12-31 · Source: fourth spec attacker of the CI core
- Detail: also with `--pull never` and `pull_policy: never`. Do not promise that a step never builds.

## K-ci-019 — Running tests/<file> is relative to the crate
- Status: PROVEN
- Verified: 2026-12-31 · Source: fourth spec attacker of the CI core
- Detail: count equal names: two crates with tests/smoke.rs need two lines. Compare paths, not totals: a `[[test]]` with another path keeps the name and runs another file (proven by test attacker 2).

## K-ci-020 — cargo llvm-cov ends with 1 on a crate without code
- Status: PROVEN
- Verified: 2026-12-31 · Source: fourth spec attacker of the CI core
- Detail: the message is `no coverage data found`. Do not call it for a crate without `fn `.

## K-ci-021 — A committed .env or a link named .cargo goes around a list of forbidden paths
- Status: PROVEN
- Verified: 2026-12-31 · Source: fourth spec attacker of the CI core
- Detail: `COMPOSE_FILE` in `.env` takes another Dockerfile; a link gives cargo a config that git lists under another name. Forbid the name itself, whatever it is.

## K-ci-022 — gitleaks ends with 0 after a git error
- Status: PROVEN
- Verified: 2026-12-31 · Source: fourth spec attacker of the CI core
- Detail: the output shows an error and 0 commits. Check both, not only the exit code.

## K-ci-023 — GNUmakefile and makefile win over Makefile
- Status: PROVEN
- Verified: 2026-12-31 · Source: fifth spec attacker of the CI core
- Detail: a check that make starts cannot forbid them, because the other file replaces the check itself. Call `make -f Makefile <word>`.

## K-ci-024 — A planted key written whole in a test turns the leak scan red for good
- Status: PROVEN
- Verified: 2026-12-31 · Source: fifth spec attacker of the CI core
- Detail: a later repair does not help, the key stays in the history. Join it from two parts when the test runs.

## K-ci-025 — git puts names with other letters in quotes
- Status: PROVEN
- Verified: 2026-12-31 · Source: fifth spec attacker of the CI core
- Detail: a search at the start or end of the line misses them. Use `-z`.

## K-ci-026 — A make target that is not phony is switched off by a file of its name
- Status: PROVEN
- Verified: 2026-12-31 · Source: sixth spec attacker of the CI core
- Detail: also a helper such as FORCE: `make: ... is up to date`, exit 0. Put every plain target and helper in `.PHONY` and test it with planted empty files.

## K-ci-027 — build.rs runs from clippy on, without a line in Cargo.toml
- Status: PROVEN
- Verified: 2026-12-31 · Source: sixth spec attacker of the CI core
- Detail: it can rewrite scripts and later steps on the mounted checkout. Checks that run no foreign code come first; the reviewer reads every build.rs.

## K-ci-028 — python3 -m prefers a module in the current folder
- Status: PROVEN
- Verified: 2026-12-31 · Source: sixth spec attacker of the CI core
- Detail: a `unittest.py` at the root replaces the real one, exit 0. Use `python3 -P -m unittest`.

## K-ci-029 — The default rules of gitleaks skip some paths
- Status: PROVEN
- Verified: 2026-12-31 · Source: sixth spec attacker of the CI core
- Detail: svg, pdf, bin, node_modules and foreign lock files: a key there gives `no leaks found`.

## K-ci-030 — `10 commits scanned` holds the text `0 commits scanned`
- Status: PROVEN
- Verified: 2026-12-31 · Source: tester 1 of t-037
- Detail: compare the whole number, not a part of the line.

## K-ci-031 — Doc-tests print a result line without a Running line
- Status: PROVEN
- Verified: 2026-12-31 · Source: tester 1 of t-037
- Detail: a check that pairs `Running` with `test result:` must not count the result of the doc tests for a missing file.

## K-ci-032 — A script in a container cannot write the summary of GitHub by itself
- Status: PROVEN
- Verified: 2026-12-31 · Source: tester 2 of t-037
- Detail: `docker compose run` knows neither `GITHUB_STEP_SUMMARY` nor its file. Hand over both with `--env` and `--volume`.

## K-ci-033 — MAKEFLAGS=-n in a workflow makes every make word green and runs nothing
- Status: PROVEN
- Verified: 2026-12-31 · Source: tester 2 and the second attacker of round 2 of t-037, run with make
- Detail: a test refuses MAKEFLAGS, COMPOSE_FILE and PATH in the env of the workflow.

## K-ci-034 — Options of docker compose run can make every check in a container green
- Status: ASSUMED for docker's exit code (from its help text), PROVEN that the tests did not see it
- Verified: 2026-12-31 · Source: test attacker 1 of t-037
- Detail: `--detach`, `--entrypoint true`, or `entrypoint` and `command` in compose.yaml. Allow only `--rm`, `--user`, `--env`, `--volume`.

## K-ci-035 — --first-parent hides every commit of a pull request from the leak scan
- Status: PROVEN
- Verified: 2026-12-31 · Source: test attacker 3 of t-037
- Detail: HEAD of a pull request is GitHub's merge; only its first parent is read. No option may narrow the history: also `--max-count`, `--since`, `--diff-filter`, paths, `--enable-rule`.

## K-ci-036 — SHELLOPTS=noexec or a function BASH_FUNC_make makes each bash step green
- Status: PROVEN
- Verified: 2026-12-31 · Source: test attacker 3 of t-037
- Detail: one variable in the env of the workflow is enough. Allow only the variables the workflow needs.

## K-ci-037 — RUSTFLAGS=--cap-lints=allow beats clippy -D warnings
- Status: PROVEN
- Verified: 2026-12-31 · Source: test attacker 3 of t-037
- Detail: exit 101 became 0. GITLEAKS_CONFIG_TOML replaces the rules of gitleaks when `--config` is missing. Name the allowed variables of the image and of compose.yaml.

## K-ci-038 — printf into grep -q loses a hit in a long output under pipefail
- Status: PROVEN
- Verified: 2026-12-31 · Source: test attacker of round 2 of t-037
- Detail: grep stops at its hit, printf dies by SIGPIPE, and the hit counts as none: an ignored test before 300 KB of output was `ok`. Use `grep ... <<< "$output"` or a file.

## K-ci-039 — A step can change all later ones through GITHUB_ENV
- Status: PROVEN
- Verified: 2026-12-31 · Source: second attacker of round 2 of t-037
- Detail: `MAKEFLAGS=-n` written there made 14 of 15 steps green. Plant the files of GITHUB_ENV, GITHUB_PATH and GITHUB_OUTPUT and hold them empty.

## K-ci-040 — gitleaks reads no commit messages, and --verbose prints names of files raw
- Status: PROVEN
- Verified: 2026-12-31 · Source: second attacker of round 2 of t-037
- Detail: a file name with a line end and `::` becomes an order to GitHub in the log.

## K-ci-041 — cargo audit prints all its lines to stderr
- Status: PROVEN
- Verified: 2026-12-31 · Source: tester 4 of t-037
- Detail: version 0.23.0. A check of its output has to read both streams.

## K-ci-042 — A .package-cache of root makes cargo audit skip the index with exit 0
- Status: PROVEN
- Verified: 2026-12-31 · Source: builder of t-037
- Detail: `couldn't update crates.io index` is only a warning; packages that were taken back are then not checked. Only a .package-cache that cannot be opened gives it; a registry folder without the right to write does not (0.23.0). Remove the lock files after `cargo install` in the image, and be red on that line.

## K-ci-043 — clippy -D warnings does not cover the manifest warnings of cargo
- Status: PROVEN
- Verified: 2026-12-31 · Source: builder of t-037
- Detail: 22 crates have `unused dependency` and the exit code stays 0.

## K-ci-044 — Containers reach a proxy on localhost through a relay on 172.17.0.1
- Status: PROVEN
- Verified: 2026-12-31 · Source: builder of t-037
- Detail: a small relay on the bridge address and `proxies` in DOCKER_CONFIG; the image build also needs the CA (K-tool-002).

## K-ci-045 — A test file that no `mod` line names never runs, and everything stays green
- Status: PROVEN
- Verified: 2027-01-01 · Source: auditor 1 of t-037, run with the real tools
- Detail: a red test in `tests/bills/vat.rs` (folder without main.rs) or in `tests/logging/lost.rs` (no `mod lost;`) is not compiled. All steps were green. The same holds for `src/lost.rs`.

## K-ci-046 — gitleaks sees nothing that a merge with three parents adds
- Status: PROVEN
- Verified: 2027-01-01 · Source: auditor 1 of t-037, run with the real tools
- Detail: `--remerge-diff` shows no change for a merge with more than two parents, so a key that was added in such a merge passed. Refuse such merges.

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
- Detail: also `examples/`, `benches/`, `tests.rs`, `*_tests.rs` and `*-tests.rs`, inside `src/` too. Adds to K-ci-010.

## K-ci-052 — In a crate root such as `tests/a.rs`, `mod x;` means `tests/x.rs`, not `tests/a/x.rs`
- Status: ASSUMED (rules of Rust, not run)
- Verified: 2027-01-01 · Source: test writer 1 of t-911
- Detail: a check that takes `d.rs` as the parent of `d/x.rs` misses a lost file there.

## K-ci-053 — Inside `$( a; b )` bash goes on when `a` fails, also under `set -euo pipefail`
- Status: PROVEN
- Verified: 2027-01-01 · Source: test writer 2 of t-911, a failed call of git left ci-guards.sh green
- Detail: the same holds for `<<< "$(git ...)"`. Join the calls with `&&`, or read each one into a variable of its own first.

## K-ci-054 — `git diff-tree HEAD` and `git show --raw HEAD` list nothing for a clean merge
- Status: PROVEN
- Verified: 2027-01-01 · Source: attacker of the tests of t-911
- Detail: on a pull request HEAD is always a merge. Use `git diff HEAD^1 HEAD`; `diff-tree -m` also lists what only dev changed.

## K-ci-055 — A failing test can print the very line that a script looks for in the same output
- Status: PROVEN
- Verified: 2027-01-01 · Source: attacker of the tests of t-911; our own tests print an empty TOTAL row when they fail
- Detail: look for the failure first (`test result: FAILED`, `error: test failed`), and take the last row, not the first.

## K-ci-056 — `git diff --raw` without `--no-renames` names a moved link by its old path
- Status: PROVEN
- Verified: 2027-01-01 · Source: second attacker of the tests of t-911
- Detail: a moved file gets two paths in one line; a simple reader takes the first. With `--no-renames` it is one removed and one added file.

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
- Detail: a committed link to `/` makes it walk the whole machine; only names come out, but the run ends by its time limit.

## K-ci-060 — `cargo test` ends with the number of a test program that calls `exit(n)`, not always with 101
- Status: PROVEN
- Verified: 2027-01-01 · Source: attacker of the plan of t-913, cargo 1.101.0 ended with 1
- Detail: with `--no-fail-fast`, or with a red test file before it, it ended with 101. An exit code alone does not tell a failing test from a crate under its limit.
