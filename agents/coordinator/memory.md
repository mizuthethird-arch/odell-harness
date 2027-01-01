# Memory
The agent edits this. "close session" adds a dated entry.

## Handover of 2027-01-01 (read this first)
**The Owner's orders in force** (the rules hold them in full; where to look: graph/decisions.md D-002 to D-015)
- Main order: refactor the microservices `bp-*` into one modular monolith in Rust and MySQL, `barpraza-server`. All `bp-*` repositories are read-only; every fix goes only into the monolith; tests one to one with the originals, plus every edge case.
- Coordinator only coordinates. Workers are new sessions, one at a time, Sonnet or Opus, never Haiku; never reuse a session; archive it after its report.
- Pipeline with gates; at most 2 attackers and 2 rounds; coverage at least 75 %, aim 80 %; 95 % for identity, gateway, payments, fiscal.
- feature -> dev -> main. The whole CI green in Docker on the own machine before a pull request opens; green on GitHub -> merge at once; the next task starts after the merge.
- Every report feeds the graph; every brief carries its bundle. Mechanical work becomes a script that an independent agent attacks.
- "Do your defaults, stop asking." Ask only before money, the live system, deleting data and the switch-over. Short, plain reports.
- No credit of an AI, a tool or a person in commits, code and documents. Author and committer: mizuthethird-arch with the noreply address. Exception: issues, pull requests and comments of barpraza-server.
- `barpraza-server` and this harness are public: no secret, no personal data, no weakness of the running system.

**State of barpraza-server**
- `dev` = 292629e: T001, T002, T010, T019, T003 (not finished), the CI core (t-037). `main` = 5f009ed. 4 of 341 issues are closed.
- The CI run on `dev` at 292629e was running at the handover: see that it is green.
- t-037: merged on the Owner's word before the audit. Auditor 1 (code) is still at work; his findings, a second auditor (honesty of the tests) and the security check follow as a small pull request of their own. Issue 37 stays open: the rest of T037 (hook before a push, source check, reports, contract checksums, renovate).
- T003 (logging): code on dev is green, issue 3 is open. Findings of two attackers wait in agents/factory/tasks/t-003-attacks.md, with the decisions; K-barpraza-002 (57) names rules without a test.
- T029 (local stack): built on its branch (cecc23d), pull request 347. Open: merge dev, docker/.dockerignore, secrets hidden from the workspace container, tests to saphyr, K-barpraza-004. Then audit, security, review.
- T006 (workers): tests on its branch (c265457), 18 red, no code yet. One panic hook for the whole process (K-barpraza-002).
- T012 (order contracts): tests on its branch (adbd899). Open: each event schema of asyncapi.yaml checked alone, a missing `patch` in METHODS, the dummy key joined at run time (the leak scan takes it for a real one).
- T001, T002, T010, T019 still get their attackers and second auditor before dev goes into main.
- Branches from before 2816bff merge the newest dev first, or the commit check is red.
- Two merged branches could not be deleted from here (T001, T002); the Owner can do it.

**Order of the work**
1. CI on dev green; findings of the audit of t-037.
2. t-907 `make ci`. 3. t-904 CI of this harness. 4. t-905 Prettier. 5. t-901, t-902, t-906 (scripts).
6. T003, T029, T006, T012, then new tasks: T011, T013 to T016, T018, T020, T030, T031. T042 closes the phase with a pull request dev -> main.
7. In one batch later: a plan author works the lines of graph/knowledge/barpraza.md into the plan, then the issues and the page are made anew.

**How things are done here**
- Closing a task: `python3 blueprint/tools/sync.py tick <atom>` and `complete <task>`, then the state file goes to the page's database, and it is read back.
- Merge: R-coordinator and S-002. A merge commit made here with the noreply address, pushed to `dev`; GitHub then marks the pull request as merged. Never the button: it writes the private address of the account.
- The logs of GitHub Actions are not readable from here; `commits/<sha>/check-runs` and the annotations are.
- A worker can push only its own branch. A message to a worker at work arrives after its turn. Never interrupt one.

**Open with the Owner** (told, no answer yet)
- "Keep my email addresses private" in GitHub; branch protection for `dev` and `main` with the check `ci`.
- For the switch-over, later: 408 retired cases and approved differences; whether the nightly clean-up of old data is on; the salt for hidden phone numbers of today's system (never in chat); the secret for signing in with Google; no real payment provider exists yet; a wait of 7 days before the old system is turned off; the old repositories are public.

## Experience (CV)
- 2026-12-31: blueprint, CI core. Lessons: graph/agents/coordinator.md R-coordinator-001 to 007.
