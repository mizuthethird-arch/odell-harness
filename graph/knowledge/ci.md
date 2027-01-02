# Knowledge: CI

## K-ci-001 — A skipped required job counts as passed on GitHub
- Status: REPORTED-ONLY
- Verified: 2026-12-31 · Source: GitHub docs, read by the spec attacker
- Detail: the last job needs `if: ${{ always() }}` and is red unless every `needs.*.result` is exactly `success`. `!cancelled()` leaves the same hole when a run is cancelled.

## K-ci-002 — gitleaks can be green after scanning nothing
- Status: PROVEN
- Verified: 2026-12-31 · Source: measured by the first spec attacker of the CI core
- Detail: with a repository of another owner or a worktree mounted alone it ends with 0 and `0 commits scanned`. Red unless more than 0 commits were scanned. Merge commits need `--remerge-diff` in `--log-opts` (K-ci-014). It scans all fetched branches unless a range is given.

## K-ci-004 — The number of the user decides about target/ and the registry
- Status: PROVEN
- Verified: 2026-12-31 · Source: measured by the first spec attacker of the CI core
- Detail: GitHub machine 1001, image 1000: `Permission denied` on target/. Run the container with the number of the machine and a registry folder that this user may write.

## K-ci-006 — cargo test ends with 0 when a test is ignored, cargo audit when a warning is found
- Status: PROVEN
- Verified: 2026-12-31 · Source: measured by the first spec attacker of the CI core
- Detail: count `ignored` in the output; use `cargo audit --deny warnings`.

## K-ci-007 — A leak scan can be switched off inside the same pull request
- Status: PROVEN
- Verified: 2026-12-31 · Source: second spec attacker of the CI core
- Detail: `gitleaks:allow` in the line, `.gitattributes` with `-diff`, an own allowlist, or a fingerprint without a commit. Use `--ignore-gitleaks-allow`, `--remerge-diff --text` in `--log-opts`, a fixed config and ignore lines that start with 40 digits. `-v` prints the key: add `--redact`.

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

## K-ci-022 — gitleaks ends with 0 after a git error
- Status: PROVEN
- Verified: 2026-12-31 · Source: fourth spec attacker of the CI core
- Detail: the output shows an error and 0 commits. Check both, not only the exit code.

## K-ci-024 — A planted key written whole in a test turns the leak scan red for good
- Status: PROVEN
- Verified: 2026-12-31 · Source: fifth spec attacker of the CI core
- Detail: a later repair does not help, the key stays in the history. Join it from two parts when the test runs. Also a harmless dummy: `"tracking_token_hash": "0123456789abcdef".repeat(4)` was a hit (T012), because the rule looks at the name and at 10 signs or more; `"ab".repeat(32)` is none. Run gitleaks over `origin/dev..HEAD` before each push of new tests.

## K-ci-029 — The default rules of gitleaks skip some paths
- Status: PROVEN
- Verified: 2026-12-31 · Source: sixth spec attacker of the CI core
- Detail: svg, pdf, bin, node_modules and foreign lock files: a key there gives `no leaks found`. In the mode `git` it also misses commit messages, file names, UTF-16 and gzip (8.30.1, security step of t-904).

## K-ci-032 — A script in a container cannot write the summary of GitHub by itself
- Status: PROVEN
- Verified: 2026-12-31 · Source: tester 2 of t-037
- Detail: `docker compose run` knows neither `GITHUB_STEP_SUMMARY` nor its file. Hand over both with `--env` and `--volume`.

## K-ci-035 — --first-parent hides every commit of a pull request from the leak scan
- Status: PROVEN
- Verified: 2026-12-31 · Source: test attacker 3 of t-037
- Detail: HEAD of a pull request is GitHub's merge; only its first parent is read. No option may narrow the history: also `--max-count`, `--since`, `--diff-filter`, paths, `--enable-rule`.

## K-ci-038 — printf into grep -q loses a hit in a long output under pipefail
- Status: PROVEN
- Verified: 2026-12-31 · Source: test attacker of round 2 of t-037
- Detail: grep stops at its hit, printf dies by SIGPIPE, and the hit counts as none: an ignored test before 300 KB of output was `ok`. Use `grep ... <<< "$output"` or a file.

## K-ci-040 — gitleaks reads no commit messages, and --verbose prints names of files raw
- Status: PROVEN
- Verified: 2026-12-31 · Source: second attacker of round 2 of t-037
- Detail: a file name with a line end and `::` becomes an order to GitHub in the log.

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
