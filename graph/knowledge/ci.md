# Knowledge: CI

## K-ci-001 — A skipped required job counts as passed on GitHub
- Status: REPORTED-ONLY
- Verified: 2026-12-31 · Source: GitHub docs, read by the spec attacker
- Detail: the last job needs `if: ${{ always() }}` and is red unless every `needs.*.result` is exactly `success`. `!cancelled()` leaves the same hole when a run is cancelled.

## K-ci-002 — gitleaks can be green after scanning nothing
- Status: PROVEN
- Verified: 2026-12-31 · Source: measured by the first spec attacker of the CI core
- Detail: with a repository of another owner or a worktree mounted alone it ends with 0 and `0 commits scanned`. Red unless more than 0 commits were scanned. Merge commits need `-m` in `--log-opts`. It scans all fetched branches unless a range is given.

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
