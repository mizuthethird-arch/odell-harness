# Knowledge: CI

## K-ci-002 — gitleaks can be green after scanning nothing
- Status: PROVEN
- Verified: 2026-12-31 · Source: measured by the first spec attacker of the CI core
- Detail: with a repository of another owner or a worktree mounted alone it ends with 0 and `0 commits scanned`. Red unless more than 0 commits were scanned. Merge commits need `--remerge-diff` in `--log-opts` (K-ci-014). It scans all fetched branches unless a range is given.

## K-ci-004 — The number of the user decides about target/ and the registry
- Status: PROVEN
- Verified: 2026-12-31 · Source: measured by the first spec attacker of the CI core
- Detail: GitHub machine 1001, image 1000: `Permission denied` on target/. Run the container with the number of the machine and a registry folder that this user may write.

## K-ci-012 — One job is simpler and safer than several with a guard job
- Status: DERIVED
- Verified: 2026-12-31 · Source: second spec attacker of the CI core
- Detail: with one required job nothing can be skipped beside it, and the image is built once: about 5 to 10 minutes by the measured times.

## K-ci-013 — A pull request can rewrite its own guards
- Status: PROVEN
- Verified: 2026-12-31 · Source: second spec attacker of the CI core
- Detail: workflow, scripts, limits and their test can change together and stay green. Only the reviewer stops that; the run lists the changed guard files.

## K-ci-022 — gitleaks ends with 0 after a git error
- Status: PROVEN
- Verified: 2026-12-31 · Source: fourth spec attacker of the CI core
- Detail: the output shows an error and 0 commits. Check both, not only the exit code.

## K-ci-024 — A planted key written whole in a test turns the leak scan red for good
- Status: PROVEN
- Verified: 2026-12-31 · Source: fifth spec attacker of the CI core
- Detail: a later repair does not help, the key stays in the history. Join it from two parts when the test runs. Also a harmless dummy: the 16 hex digits in a row, repeated, behind the name `tracking_token_hash` was a hit (T012), because the rule looks at the name and at 10 signs or more; `"ab".repeat(32)` is none. Run gitleaks over `origin/dev..HEAD` before each push of new tests. The first wording of this entry held the dummy whole and turned the scan of the harness red from 2027-01-01 on, and nobody read that result: its place stands in `.gitleaksignore` now. After each push of the harness read its CI too. A line in `.gitleaksignore` is compared whole: with the commit it hides one rule on one line of one commit, without the commit it hides that place in every one. A rebase gives a commit a new number, and the hit comes back: the harness goes into main by a merge commit. The rule lets a key of hex digits with low entropy pass, so a green scan is no proof.

## K-ci-032 — A script in a container cannot write the summary of GitHub by itself
- Status: PROVEN
- Verified: 2026-12-31 · Source: tester 2 of t-037
- Detail: `docker compose run` knows neither `GITHUB_STEP_SUMMARY` nor its file. Hand over both with `--env` and `--volume`.

## K-ci-038 — printf into grep -q loses a hit in a long output under pipefail
- Status: PROVEN
- Verified: 2026-12-31 · Source: test attacker of round 2 of t-037
- Detail: grep stops at its hit, printf dies by SIGPIPE, and the hit counts as none: an ignored test before 300 KB of output was `ok`. Use `grep ... <<< "$output"` or a file.

## K-ci-043 — clippy -D warnings does not cover the manifest warnings of cargo
- Status: PROVEN
- Verified: 2026-12-31 · Source: builder of t-037
- Detail: 22 crates have `unused dependency` and the exit code stays 0.

## K-ci-044 — Containers reach a proxy on localhost through a relay on 172.17.0.1
- Status: PROVEN
- Verified: 2026-12-31 · Source: builder of t-037
- Detail: a small relay on the bridge address and `proxies` in DOCKER_CONFIG; the image build also needs the CA (K-tool-002).

## K-ci-058 — The cloud machine restarts by itself, and Docker does not come back
- Status: PROVEN
- Verified: 2027-01-02 · Source: two restarts in t-927, the CI ended after seconds with `docker does not answer`
- Detail: look at `uptime` first. The files stay; dockerd, the relay and the test MySQL must be started again before a test or the CI. The red of such a run says nothing about the code.
