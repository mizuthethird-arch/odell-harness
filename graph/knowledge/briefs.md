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
