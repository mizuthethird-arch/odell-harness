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
- No credit of an AI, a tool or a person in commits, code and documents. Author and committer: mizuthethird-arch with the noreply address. In a pull request the cloud adds its line by itself; the Coordinator opens every pull request and does not ask the Owner (D-019).
- `barpraza-server` and this harness are public: no secret, no personal data, no weakness of the running system.

**State of barpraza-server**

- `dev` = a252b1f (2027-01-01, 21:09 UTC), CI green: T001, T002, T003, T006, T010 to T022, T025, T029, T034, the CI core with t-911, t-913, t-915 and t-907 (`make ci`, pull request 353). `main` = 5f009ed. 20 of 341 issues are closed.
- t-037: done with t-911 and t-913. Issue 37 stays open: the rest of T037 (hook before a push, source check, reports, contracts checksums) comes in its old place. Extra test cases: t-914.
- T029 (local stack): done, pull request 347. `make secrets`, `make up only=infra`, `make down`. T030 brings the server, T020 the migrations.
- T006 (workers): done, pull request 355. Notes for T007, T008, T023, T025, T026, T046 in K-barpraza-002 (59); two extra rows in t-922, with T007.
- T012 (order and payment contracts): done, pull request 356, by the branch feature/T012b-foundation-api-orders. Its helpers in crates/contracts/tests/common/ serve t-923.
- T001, T002, T010, T019: no late checks any more (D-018).
- Branches from before 2816bff merge the newest dev first, or the commit check is red.
- Two merged branches could not be deleted from here (T001, T002); the Owner can do it.

**Order of the work**

1. t-927 (T005 with T008 and T004), at work since 21:12 UTC.
2. Product first, plan tasks of one shape in one run with one pull request (D-021). The runs to the end of the foundation, in this order:
   T026 with T027 and T028 · T007 with T009 and t-922 · T023 with T024 · T030 with T031 · T032 with T033 · T035 with T036 · the rest of T037 with T038, T039, T040, T041 · T042, a pull request dev -> main.
3. Scripts in between, one after two product tasks at most: t-905 Prettier, t-918, t-902, t-901, t-906, t-914.
4. In one batch later: a plan author works the lines of graph/knowledge/barpraza.md into the plan, then the issues and the page are made anew.

**How things are done here**

- Closing a task: `python3 blueprint/tools/sync.py tick <atom>` and `complete <task>`, then the state file goes to the page's database, and it is read back.
- Harness: `agents/tools/ci.sh` before each push, all five steps ok; the check `ci` runs on each push (t-904). Documents pass `npx prettier@3.10.3 --write <file>`.
- Merge: R-coordinator and S-002. A merge commit made here with the noreply address, pushed to `dev`; GitHub then marks the pull request as merged. Never the button: it writes the private address of the account.
- The logs of GitHub Actions are not readable from here; `commits/<sha>/check-runs` and the annotations are.
- Workers run as helpers inside the session of the Coordinator (Agent tool) since 2027-01-01: they report the moment they end. Each order, also a small repair, gets a new helper (R-coordinator-013). A clone for the task lies in the scratchpad; `make ci` runs here by the proxy recipe (t-907) in /srv/ci, once, on the last head after the review (R-coordinator-012); only its line `green:` counts (R-coordinator-011). Messages to another cloud session are refused by the service: do not try again.

**Open with the Owner** (told, no answer yet)

- "Keep my email addresses private" in GitHub; branch protection for `dev` and `main` with the check `ci`.
- For the switch-over, later: 408 retired cases and approved differences; whether the nightly clean-up of old data is on; the salt for hidden phone numbers of today's system (never in chat); the secret for signing in with Google; no real payment provider exists yet; a wait of 7 days before the old system is turned off; the old repositories are public.

## Experience (CV)

- 2026-12-31: blueprint, CI core. Lessons: graph/agents/coordinator.md R-coordinator-001 to 007.
