# Role graph: backend-engineer

## R-backend-engineer-001 — Name what no test covers
- Hit: 2026-12-31 · By: pipeline of barpraza-server
- Situation: T003: the builder found a leak that all tests missed and said so.
- Lesson: list your own rules without a test in the report; the tester turns them into tests.

## R-backend-engineer-002 — Read each "only", "never", "every" and "nothing" of a new comment against the code
- Hit: 2027-01-01 · By: the builder of t-926
- Situation: the audit stopped the run for one untrue "only". The second reading found six more sentences that said too much.
- Lesson: do this reading before the report, not after the audit.
