# Research Briefs (K-brief-<n>)
The factory's fast-path cache (PIPELINE.md). One entry per surviving Research Brief.
Schema per entry:

```
## K-brief-<n> — <topic>
- Status: PROVEN | REPORTED-ONLY
- Verified: <date>
- Task: <task-id that produced it>
- Approach: <chosen approach, one line>
- Evidence: <key proof>
- Rejected: <alternatives and why>
- Edge cases: <known>
```

## K-brief-1 — barpraza-server: port of the bp-platform services to one Rust and MySQL monolith
- Status: REPORTED-ONLY
- Verified: 2026-12-31
- Task: blueprint of barpraza-server (341 tasks, 2,621 atoms, 6,875 original cases)
- Approach: one modular monolith, one crate per module, tests ported one to one before the code
- Evidence: `blueprint/plan.json` and `blueprint/ledger.csv` in the project repository; every fact names its source file and commit
- Rejected: a new design without the old cases (behaviour could drift unseen)
- Edge cases: in the facts of each task; corrections found during the build are collected by the Coordinator

## K-brief-2 — CI core of a Rust workspace on GitHub
- Status: REPORTED-ONLY
- Verified: 2026-12-31
- Task: t-037 of barpraza-server
- Approach: one workflow with one job; each step is a word of `make -f Makefile`; checks without foreign code first
- Evidence: six attackers in five rounds; the last round still had findings, all repaired; green on GitHub on the first day, 3 min 56 s (pull request 348)
- Rejected: several jobs with a guard job (can be skipped), a cache (can be filled by a pull request), a read-only mount (more machinery than use)
- Edge cases: K-ci-001 to K-ci-029
