# Archive: small traps of the CI core
The scripts of barpraza-server hold each of these since t-037, t-911 and t-913, and tests in app/tests/platform_ci/ watch them. Read this only before a change of scripts/make/ci/ or of the workflow.

## K-ci-003 — A range before..after breaks after a force push
- Status: PROVEN
- Verified: 2026-12-31 · Source: measured by the first spec attacker of the CI core
- Detail: git ends with 128 and a pipe can turn that into 0. Use one fixed start commit; on a pull request the end is `HEAD^2`, because HEAD is the test merge of GitHub.

## K-ci-005 — cancel-in-progress false still cancels a waiting run
- Status: REPORTED-ONLY
- Verified: 2026-12-31 · Source: GitHub docs, read by the spec attacker
- Detail: give runs of dev and main their own group with the id of the run.

## K-ci-009 — A tag with the short hash as its name wins over the commit
- Status: PROVEN
- Verified: 2026-12-31 · Source: second spec attacker of the CI core
- Detail: the range had 0 commits instead of 2. Write all 40 digits and be red at 0.

## K-ci-011 — .mailmap hides the real address with %aE
- Status: PROVEN
- Verified: 2026-12-31 · Source: second spec attacker of the CI core
- Detail: use `%ae` and `%ce` for a check of addresses.

## K-ci-017 — rust-toolchain wins over rust-toolchain.toml, rustfmt.toml works in any folder
- Status: PROVEN
- Verified: 2026-12-31 · Source: third spec attacker of the CI core
- Detail: forbid such files in every folder, not only at the root.

## K-ci-019 — Running tests/<file> is relative to the crate
- Status: PROVEN
- Verified: 2026-12-31 · Source: fourth spec attacker of the CI core
- Detail: count equal names: two crates with tests/smoke.rs need two lines. Compare paths, not totals: a `[[test]]` with another path keeps the name and runs another file (proven by test attacker 2).

## K-ci-023 — GNUmakefile and makefile win over Makefile
- Status: PROVEN
- Verified: 2026-12-31 · Source: fifth spec attacker of the CI core
- Detail: a check that make starts cannot forbid them, because the other file replaces the check itself. Call `make -f Makefile <word>`.

## K-ci-025 — git puts names with other letters in quotes
- Status: PROVEN
- Verified: 2026-12-31 · Source: fifth spec attacker of the CI core
- Detail: a search at the start or end of the line misses them. Use `-z`.

## K-ci-028 — python3 -m prefers a module in the current folder
- Status: PROVEN
- Verified: 2026-12-31 · Source: sixth spec attacker of the CI core
- Detail: a `unittest.py` at the root replaces the real one, exit 0. Use `python3 -P -m unittest`.

## K-ci-030 — `10 commits scanned` holds the text `0 commits scanned`
- Status: PROVEN
- Verified: 2026-12-31 · Source: tester 1 of t-037
- Detail: compare the whole number, not a part of the line.

## K-ci-041 — cargo audit prints all its lines to stderr
- Status: PROVEN
- Verified: 2026-12-31 · Source: tester 4 of t-037
- Detail: version 0.23.0. A check of its output has to read both streams.

## K-ci-046 — gitleaks sees nothing that a merge with three parents adds
- Status: PROVEN
- Verified: 2027-01-01 · Source: auditor 1 of t-037, run with the real tools
- Detail: `--remerge-diff` shows no change for a merge with more than two parents, so a key that was added in such a merge passed. Refuse such merges.

## K-ci-054 — `git diff-tree HEAD` and `git show --raw HEAD` list nothing for a clean merge
- Status: PROVEN
- Verified: 2027-01-01 · Source: attacker of the tests of t-911
- Detail: on a pull request HEAD is always a merge. Use `git diff HEAD^1 HEAD`; `diff-tree -m` also lists what only dev changed.

## K-ci-056 — `git diff --raw` without `--no-renames` names a moved link by its old path
- Status: PROVEN
- Verified: 2027-01-01 · Source: second attacker of the tests of t-911
- Detail: a moved file gets two paths in one line; a simple reader takes the first. With `--no-renames` it is one removed and one added file.

## K-ci-008 — Settings files can switch cargo tools off
- Status: PROVEN
- Verified: 2026-12-31 · Source: second spec attacker of the CI core
- Detail: an alias in `.cargo/config.toml` for fmt, clippy, llvm-cov or audit ends with 0; so does `disable_all_formatting`. A test holds that such files do not exist.

## K-ci-010 — cargo llvm-cov does not count some files
- Status: PROVEN
- Verified: 2026-12-31 · Source: second spec attacker of the CI core
- Detail: undeclared files, code behind a feature, `src/tests/` and `*_tests.rs` give 0 countable lines. Take "no code yet" only when no file in `src/` contains `fn `.

## K-ci-015 — cargo llvm-cov started inside cargo llvm-cov multiplies without end
- Status: PROVEN
- Verified: 2026-12-31 · Source: third spec attacker of the CI core
- Detail: the inherited RUSTC_WRAPPER calls itself: 3267 processes after 3.5 s. Tests use stand-ins for cargo and docker.

## K-ci-016 — test = false or a cargo runner switches tests off with exit 0
- Status: PROVEN
- Verified: 2026-12-31 · Source: third spec attacker of the CI core
- Detail: demand for each test file a line `Running tests/...` and its own `test result:` line.

## K-ci-018 — docker compose run builds a missing image
- Status: PROVEN
- Verified: 2026-12-31 · Source: fourth spec attacker of the CI core
- Detail: also with `--pull never` and `pull_policy: never`. Do not promise that a step never builds. After a red `ci-image` the next step builds the committed Dockerfile without a word, and later steps are `ok` on another image (builder of t-907).

## K-ci-020 — cargo llvm-cov ends with 1 on a crate without code
- Status: PROVEN
- Verified: 2026-12-31 · Source: fourth spec attacker of the CI core
- Detail: the message is `no coverage data found`. Do not call it for a crate without `fn `.

## K-ci-021 — A committed .env or a link named .cargo goes around a list of forbidden paths
- Status: PROVEN
- Verified: 2026-12-31 · Source: fourth spec attacker of the CI core
- Detail: `COMPOSE_FILE` in `.env` takes another Dockerfile; a link gives cargo a config that git lists under another name. Forbid the name itself, whatever it is.

## K-ci-026 — A make target that is not phony is switched off by a file of its name
- Status: PROVEN
- Verified: 2026-12-31 · Source: sixth spec attacker of the CI core
- Detail: also a helper such as FORCE: `make: ... is up to date`, exit 0. Put every plain target and helper in `.PHONY` and test it with planted empty files.

## K-ci-027 — build.rs runs from clippy on, without a line in Cargo.toml
- Status: PROVEN
- Verified: 2026-12-31 · Source: sixth spec attacker of the CI core
- Detail: it can rewrite scripts and later steps on the mounted checkout. Checks that run no foreign code come first; the reviewer reads every build.rs.

## K-ci-031 — Doc-tests print a result line without a Running line
- Status: PROVEN
- Verified: 2026-12-31 · Source: tester 1 of t-037
- Detail: a check that pairs `Running` with `test result:` must not count the result of the doc tests for a missing file.

## K-ci-033 — MAKEFLAGS=-n in a workflow makes every make word green and runs nothing
- Status: PROVEN
- Verified: 2026-12-31 · Source: tester 2 and the second attacker of round 2 of t-037, run with make
- Detail: a test refuses MAKEFLAGS, COMPOSE_FILE and PATH in the env of the workflow.

## K-ci-034 — Options of docker compose run can make every check in a container green
- Status: ASSUMED for docker's exit code (from its help text), PROVEN that the tests did not see it
- Verified: 2026-12-31 · Source: test attacker 1 of t-037
- Detail: `--detach`, `--entrypoint true`, or `entrypoint` and `command` in compose.yaml. Allow only `--rm`, `--user`, `--env`, `--volume`.

## K-ci-036 — SHELLOPTS=noexec or a function BASH_FUNC_make makes each bash step green
- Status: PROVEN
- Verified: 2026-12-31 · Source: test attacker 3 of t-037
- Detail: one variable in the env of the workflow is enough. Allow only the variables the workflow needs.

## K-ci-037 — RUSTFLAGS=--cap-lints=allow beats clippy -D warnings
- Status: PROVEN
- Verified: 2026-12-31 · Source: test attacker 3 of t-037
- Detail: exit 101 became 0. GITLEAKS_CONFIG_TOML replaces the rules of gitleaks when `--config` is missing. Name the allowed variables of the image and of compose.yaml.

## K-ci-039 — A step can change all later ones through GITHUB_ENV
- Status: PROVEN
- Verified: 2026-12-31 · Source: second attacker of round 2 of t-037
- Detail: `MAKEFLAGS=-n` written there made 14 of 15 steps green. Plant the files of GITHUB_ENV, GITHUB_PATH and GITHUB_OUTPUT and hold them empty.

## K-ci-042 — A .package-cache of root makes cargo audit skip the index with exit 0
- Status: PROVEN
- Verified: 2026-12-31 · Source: builder of t-037
- Detail: `couldn't update crates.io index` is only a warning; packages that were taken back are then not checked. Only a .package-cache that cannot be opened gives it; a registry folder without the right to write does not (0.23.0). Remove the lock files after `cargo install` in the image, and be red on that line.
