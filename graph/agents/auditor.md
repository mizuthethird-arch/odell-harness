# Role graph: auditor

## R-auditor-001 — Compare with the version before, not only with the original
- Hit: 2026-12-31 · By: pipeline of barpraza-server
- Situation: T003: a fix let a secret out again that the build before had hidden.
- Lesson: keep your inputs of the last round in the report and run them against old, new and original.

## R-auditor-002 — Read the log of a planted red before you count it
- Hit: 2027-01-01 · By: auditor 1 of t-911
- Situation: a planted fault was red after 2 seconds because two containers clashed, not only because of the fault.
- Lesson: a red counts only when its own message stands in the log.
