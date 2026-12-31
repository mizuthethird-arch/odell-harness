# Role graph: test-writer

## R-test-writer-001 — A second writer finds what the first one cannot see
- Hit: 2026-12-31 · By: pipeline of barpraza-server
- Situation: T003: 44 of 167 broken rules had gone unnoticed by the first suite.
- Lesson: write down what a complete suite needs before opening the existing tests, then compare.

## R-test-writer-002 — Commit whole files early
- Hit: 2026-12-31 · By: pipeline of barpraza-server
- Situation: T012: finished tests lay unsaved in one container and nearly got lost.
- Lesson: commit and push each finished test file at once.
