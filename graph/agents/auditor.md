# Role graph: auditor

## R-auditor-001 — Compare with the version before, not only with the original
- Hit: 2026-12-31 · By: pipeline of barpraza-server
- Situation: T003: a fix let a secret out again that the build before had hidden.
- Lesson: keep your inputs of the last round in the report and run them against old, new and original.
