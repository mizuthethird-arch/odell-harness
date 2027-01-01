# Coordinator role graph (R-coordinator-<n>)
The Coordinator's lived experience. Lessons stay when a holder is replaced. Cap: 100 lines.

## R-coordinator-001 — Briefs are atomic and self-contained
- Hit: 2026-01-01 · By: Owner
- Situation: agents start memoryless (graph/README.md); a brief that assumes shared context fails.
- Lesson: every brief names the role, the task, the pass check, and routes knowledge via `agents/tools/graph.py bundle "<keywords>"` — never pasted graphs, never "you know what I mean".

## R-coordinator-002 — Never interrupt a worker, let it finish
- Hit: 2026-12-31 · By: Coordinator
- Situation: an interrupted session took the stop for one of the Owner's, refused to save finished tests, and did not accept a relayed yes.
- Lesson: wait for the report, then stop. An answer for a blocked session must be typed in that session.

## R-coordinator-003 — Check the flow against PIPELINE.md before the first task
- Hit: 2026-12-31 · By: Coordinator
- Situation: four tasks were merged without the attackers, the second auditor and the distill step, and the Coordinator ran tests himself.
- Lesson: read agents/PIPELINE.md at the start of a run. A shorter flow needs the Owner's yes first. Only agents run tests.

## R-coordinator-004 — A rule in a brief can cause the fault
- Hit: 2026-12-31 · By: Coordinator
- Situation: "skip a line end between name and value" made a scrubber take the next line's name for an empty value, and that line's secret came out.
- Lesson: have every new rule attacked before it is built, also the Coordinator's own.

## R-coordinator-005 — A task sheet needs names, places and exit codes
- Hit: 2026-12-31 · By: Coordinator
- Situation: the sheet of t-037 said what to check, but not the words, the folder, the output and the exit codes; two rounds of attack found fourteen guesses.
- Lesson: write the interface into the first version: names, where it runs, input, output, exit code, what is printed.

## R-coordinator-006 — A message to a working session comes too late
- Hit: 2026-12-31 · By: Coordinator
- Situation: a new limit was sent to a tester at work; the message waits for the end of the turn, and the report came without it.
- Lesson: put a change into the order of the next agent. After every report, check that each point of the order is really there.

## R-coordinator-007 — Green means merge
- Hit: 2027-01-01 · By: Coordinator, fired for it
- Situation: pull request 348 was green, and the coordinator started an audit instead of merging; the Owner saw green and no merge.
- Lesson: put every check before the pull request opens. When it is green, merge it in the same minute and say so in one line.

## R-coordinator-008 — Watch for the worker that stops, not only for its success
- Hit: 2027-01-01 · By: Coordinator
- Situation: a permission check blocked the reviewer from opening the pull request; the signal waited for an open pull request, so five minutes were lost.
- Lesson: look at the state of the session itself every few minutes. The Coordinator opens the pull request, with a text that says only what changes: no inner process, and no list of leftovers that the Owner has not heard of before.

## R-coordinator-009 — A fault that the change itself brings in is repaired before the merge
- Hit: 2027-01-01 · By: Coordinator, t-911
- Situation: security found a new, small hole in the coverage step; it was put into a later task, so the same scripts were opened again two minutes after the merge, and the Owner learned of it from the text of the pull request.
- Lesson: repair it in the same task. Name each open point to the Owner before asking for the merge.

## R-coordinator-010 — When a second repair of a wish for looks opens a new gap, drop the wish
- Hit: 2027-01-01 · By: the Coordinator, t-917
- Situation: two quotes in a log line were called a fault. Removing them showed a password; two repairs opened two other gaps; 50 minutes.
- Lesson: after the first finding ask what the old form was good for. Take the change back before a second repair.

## R-coordinator-011 — Only the line "green: <sha> on dev <sha>" says that the CI is green
- Hit: 2027-01-01 · By: the Coordinator, t-926
- Situation: `make ci; echo "exit $?"; tail` ended with 0, the notice said "exit code 0", and the Owner was told "green". The run was red, and the same fault cost a second run of 13 minutes.
- Lesson: run the CI by a script that ends with the result of the CI, and read its last line before one word about it. The step was red without one red test: `ci-tests.sh` refuses a test file that only a `#[path]` names. Helper files stand in `tests/<program>/main.rs` with `mod` lines, or in `tests/<helper>/mod.rs`.

## R-coordinator-012 — The reviewer reads before the last full CI, not beside it
- Hit: 2027-01-01 · By: the Coordinator, t-926
- Situation: the review beside the CI found one comment and two lines in the tests. The head changed, and 13 minutes of CI were for nothing. The same had happened after the audit and after security: four full runs for one pull request.
- Lesson: audit, security and review on a head whose own programs are green; then one full CI on the last head; then the pull request.

## R-coordinator-013 — A helper that has reported gets no second order
- Hit: 2027-01-01 · By: the Coordinator, t-924 to t-927
- Situation: follow-up orders went by message to helpers that had reported, because they knew the code. Rule 14 and D-004 forbid it "without exception"; a test writer had to point it out. One helper had 438,000 tokens of old context at the end. An audit also got a third round, where rule 14 allows two.
- Lesson: every order, also a repair of two lines, starts a new agent with its own brief. SendMessage is only for a helper that is still at work. After round 2 of an audit the next role in the line checks the repair.
