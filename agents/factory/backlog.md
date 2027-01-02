# Backlog (TEMPLATE)
The factory queue. One line per task, in value/risk order. Status: `queued` → `active` → `done` | `blocked`.
Add tasks here (Owner or Coordinator). `agents/tools/factory.py new <id> "<title>"` creates the task file and state.

| id | title | value | risk | status |
|----|-------|-------|------|--------|
| t-001 | example task | - | - | queued |
| t-037 | Core of the CI of barpraza-server (T037a) | - | - | done |
| t-901 | factory.py refuses a gate without the graph entries of the step | high | low | queued |
| t-902 | store a worker report in its run and close a merged task (atoms, issue, page state) by script | high | medium | queued |
| t-903 | check a harness commit before the push: address, attribution, personal data, graph lint | medium | low | queued |
| t-904 | CI of the harness itself: tests, graph lint, format with Prettier, commit check, leak scan | high | medium | done |
| t-905 | Prettier and a JavaScript lint for the web files, JSON, YAML and Markdown of barpraza-server, as steps of its job `ci` | medium | low | queued |
| t-906 | a runner for broken rules: file, old text, new text, tests -> red or GREEN, in a clean copy without target/ | high | low | queued |
| t-908 | compare the old and the new scrub() on random texts and list what only the new one shows | medium | low | queued |
| t-909 | compare a merged Cargo.lock with both parents: new, missing and changed entries | medium | low | queued |
| t-910 | a second mode of `make ci` with failing tools, which counts the checks that stay green (split from t-907) | medium | low | queued |
| t-911 | Close the gaps that the audit of the CI core found (T037c) | - | - | done |
| t-915 | barpraza-server: `.claude/settings.json` that turns off the credit lines of the tool (Owner, 2027-01-01) | right after t-913 | low | done |
| t-914 | Extra test cases that the audits of t-913 named, and `has_code` without links; sheet written | low | low | queued |
| t-913 | The nine points that t-911 left open (holds t-912) | - | - | done |
| t-916 | T029 The local stack: make secrets, make up, make down | - | - | done |
| t-907 | make ci: every step of the workflow in Docker on the own machine, on the merge with dev | - | - | done |
| t-918 | The recipe for `make ci` behind the proxy as two files in agents/tools/ with a test, in place of text to copy (auditors, builders) | medium | low | queued |
| t-917 | T003 finish: the request id for the handler and the decided rows of the log lines | - | - | done |
| t-919 | T006: workers that survive a panic | high | medium | done |
| t-920 | The hook and the tests of the installer without GIT_DIR: in a linked worktree they set core.bare in the shared config (old fault, found at t-904) | medium | low | queued |
| t-921 | T012: the order and payment contracts | high | low | done |
| t-922 | Two extra rows for the worker tests, with T007 | low | low | done |
| t-923 | T011, T013, T014, T015, T016: the other contracts, in one pull request | high | low | done |
| t-924 | T017, T018: all contracts at once, and the ports between modules | high | medium | done |
| t-925 | T020, T021: pools, transactions, and the migration command | high | medium | done |
| t-926 | T022, T025, T034: outbox, relay, and the test databases | high | medium | done |
| t-927 | T005, T008, T004: router base, limits on heavy work, telemetry | high | medium | done |
| t-928 | T026, T027, T028: the subscribers of events, with retries, order and dead messages | high | medium | done |
| t-930 | T037: the CI runs the test programs at the same time | high | low | done |
| t-929 | T007, T009: shutdown, requests that run to their end, guards, tokens | high | medium | done |
| t-931 | T023, T024: flags, jobs, Madrid time, rate limits and safe repeats | high | medium | done |
| t-933 | T005: `JsonBody` refuses a list where the route wants an object (serde reads a struct from a list too) | medium | low | with t-932 |
| t-932 | T026 and T005: events of one order keep their order; `JsonBody` refuses a list | high | medium | active |
| t-934 | The gates enforce rules 25 and 26: `factory.py` refuses a sheet without `Root cause:` and `Hot path:`, and an audit or a merge without their proof; next after t-932 | high | high | queued |
| t-935 | The leak scan of the harness knows the place of one more dummy; its CI was red since 2027-01-01 | high | low | done |
| t-936 | Tests of the leak scan see two more ways to hide a key: a line in `ci.sh` that writes `.gitleaksignore`, and a control sign that Python drops and gitleaks keeps | medium | low | queued |
