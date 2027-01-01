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
