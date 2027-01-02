# Decisions (D-<n>)
One entry per decision. Superseding links both ids. Never delete; mark `SUPERSEDED by D-<n>`.

Format:
```
## D-<n> — <one-line decision>
- Date: <date> · By: <who>
- Why: <reason>
- Supersedes: <D-<n> or ->
```

## D-001 — EXAMPLE: keep the example format until a real decision replaces it
- Date: 2026-01-01 · By: Owner
- Why: shows the entry shape so new decisions match it
- Supersedes: -

## D-002 — barpraza-server runs the full pipeline for every task
- Date: 2026-12-31 · By: Owner
- Why: the first tasks ran a shorter check (1 test writer, no attackers on the tests, 1 auditor). The Owner was shown the difference and its cost and chose the full pipeline: 2 test writers, 10 attackers on the tests with up to 5 rounds, 2 auditors, security, review, distill.
- Applies to: all open tasks at once. T001, T002, T010 and T019 get the missing steps before `dev` goes into `main`.
- Supersedes: -

## D-003 — the barpraza blueprint serves as the research brief of its tasks
- Date: 2026-12-31 · By: Coordinator, reported to the Owner
- Why: the blueprint already holds the facts, the original cases and the sources of every task, and three attackers checked it. A new task therefore starts with 2 attackers in 1 round against its own part of the blueprint. Any new finding means full research for that task (agents/PIPELINE.md, fast path).
- Limit: the brief is REPORTED-ONLY, because its last attack round was not free of findings. The confirm attack of each task carries the proof.
- Supersedes: -

## D-004 — Sessions are never reused
- Date: 2026-12-31 · By: Owner
- Why: a new order starts with a clean context. This ends the old exception for a fix to the same task.
- Applies to: every order and every round (RULES.md rule 14).
- Supersedes: -

## D-005 — Every product repository has CI, and nothing is merged past a red check
- Date: 2026-12-31 · By: Owner
- Why: the integrity of the repository must not depend on what an agent reports.
- Applies to: barpraza-server at once. The core of T037 (format, lint, build, tests, coverage, leak scan, package check) is built before any other merge; the rest of T037 and T038 follow in their planned order.
- Supersedes: -

## D-006 — One task until it is merged
- Date: 2026-12-31 · By: Owner
- Why: the pull request of a task passes CI and is merged before the next task starts. A failing task is repaired until it passes.
- Transition: tasks that were already begun wait untouched and are finished one by one: first the core of T037, because CI does not exist yet, then T003, T029, T006, T012. New tasks start after them.
- Supersedes: -

## D-007 — A faulty task sheet is corrected and attacked again until clean
- Date: 2026-12-31 · By: Coordinator, with the Owner's yes to decide such things alone
- Why: the confirm attackers bring measured facts; ten more agents of research would repeat them. Full research stays for a task whose approach itself falls.
- Changes: the last sentence of the "Why" of D-003.
- Supersedes: -

## D-008 — Gates and the graph are enforced at every step
- Date: 2026-12-31 · By: Owner
- Why: the data of each step has to become context, knowledge and skills for the next one; the pipeline must not depend on good will.
- How: RULES.md rule 14 (gates, graph), PROTOCOL.md §6 (`Graph:` line), PIPELINE.md (graph loop). Next: `factory.py` itself refuses a gate when the graph entries of the step are missing (backlog t-901, right after the CI core).
- Supersedes: -

## D-009 — Scripts in place of inference, proven by an independent attack
- Date: 2026-12-31 · By: Owner
- Why: mechanical work is done better by a script than by a model, and the claim has to be proven by somebody who did not write it.
- How: RULES.md rule 5 (self-improvement), PROTOCOL.md §6 (`Script:` line), PIPELINE.md (script lane).
- First cases: t-901 and t-902 in the backlog. The Coordinator's own two helpers (store a report, close a task) were never attacked; t-902 replaces them.
- Supersedes: -

## D-010 — CI also for the harness, and Prettier for everything that is not Rust
- Date: 2026-12-31 · By: Owner
- Why: the Owner looked for a workflow with tests, lint and Prettier and found none.
- How: t-037 brings the first workflow of barpraza-server, t-904 the one of the harness, t-905 Prettier for barpraza-server. This is the Owner's yes for Prettier, pinned, in CI only.
- Supersedes: -

## D-011 — CI shows unit, integration, smoke and end to end tests as steps of their own
- Date: 2026-12-31 · By: Owner
- Why: it must be seen at one look that each kind of test ran, beside format (`cargo fmt`) and lint (`cargo clippy`).
- How: steps 11 to 14 of t-037, sorted by file name.
- Supersedes: -

## D-012 — Two attackers, two rounds, no more
- Date: 2026-12-31 · By: Owner
- Why: more rounds cost hours; the first ones find most of what matters.
- Changes: the numbers of D-002 (10 attackers, 5 rounds) and the "until clean" of D-007. Two test writers and two auditors stay.
- For t-037: its first round had three attackers when the rule came; the findings are repaired, then one round with two attackers, then the build.
- Supersedes: -

## D-013 — Coverage: 75 % is the floor, 80 % the aim
- Date: 2026-12-31 · By: Owner
- Why: a hard floor that every crate can hold, with the wish for more.
- With it: all edge cases we can think of are tested; the percent are only the floor. The test writer hands over a list of them.
- How: RULES.md rule 14 (test layers), t-037. 95 % stays for identity, gateway, payments and fiscal (Coordinator's default).
- Changes: the 80 % limit of the plan and of the Makefile.
- Supersedes: -

## D-014 — The CI is green on the own machine before a pull request opens
- Date: 2026-12-31 · By: Owner
- Why: GitHub should see only work that is already green.
- How: RULES.md rule 20; t-907 brings `make ci`. No copy of GitHub Actions (such as `act`): our workflow is one checkout and fifteen words of make that already run in our own containers, so the same commands run here without an image of several GB. `act` comes back on the table when a workflow uses more actions of others.
- Supersedes: -

## D-015 — A green pull request is merged at once
- Date: 2027-01-01 · By: Owner ("im seeing the pr in green. WHY THE HELL IS NOT MERGE?")
- Why: a green pull request that waits is finished work that nobody has.
- How: audit, security check and review come before the pull request opens (RULES.md rule 20).
- Supersedes: -

## D-016 — The right agent for each step, and no agent longer than 20 minutes without a result
- Date: 2027-01-01 · By: Owner ("zero tolerance mode")
- Why: an auditor worked 37 minutes on a merged pull request, at the end on a test of the far future, and gave no report; roles in `agents/` were not chosen by the task.
- How: RULES.md rule 14; the first line of a report names the loaded AGENT.md; the Coordinator looks after 10 and 20 minutes and stops at 20.
- Supersedes: R-coordinator-002 where it says to wait for the report: after 20 minutes without a result the agent is stopped.

## D-017 — The Coordinator opens the pull request and edits the credit line out of it
- Date: 2027-01-01 · By: Owner ("you should do it and edit it to remove it in the same PR")
- Why: no credit line in a pull request.
- How: RULES.md rule 10; read the text back after the edit and say so when the line came back (K-tool-005).
- Supersedes: the exception of 2026-12-31 in rule 10.

## D-018 — No check on merged code
- Date: 2027-01-01 · By: Owner ("no attack after merged code, if we merge it is because it's good")
- Why: a check after the merge means that the merge came too early.
- How: RULES.md rule 20. T001, T002, T010 and T019 get no late attackers and no late auditor any more. t-913 is finished first: its checks run on its own branch, before its merge.
- Supersedes: the late checks of T001, T002, T010 and T019 in agents/coordinator/memory.md.

## D-019 — The Coordinator opens every pull request, the Owner is not asked
- Date: 2027-01-01 · By: Owner ("I cannot be paying attention to open every PR, do it")
- Why: the work must not wait for the Owner. The Owner knows that the line of the cloud then stands in the text (K-tool-005).
- How: agents and the Coordinator still write no credit line anywhere. The edit that takes the line out is not repeated: it came back after every edit so far.
- Supersedes: the edit and the read-back of D-017.

## D-020 — Only dev and main are long-term branches
- Date: 2027-01-01 · By: Owner ("do a cleanup of branches, only dev and main are long term branches")
- Why: a branch that stays after its merge hides what is still open.
- How: RULES.md rule 20. GitHub deletes the branch of a pull request at the merge. A branch without a pull request is not pushed any more (`review/…`, `audit/…`). A cloud session cannot delete a branch (403), so the Owner deletes the three old ones: feature/T001-foundation-workspace, feature/T002-foundation-kernel-config, review/barpraza.
- 2027-01-02, Owner ("do not keep adding and stacking branches"): beside main and dev there is one work branch at a time in barpraza-server, and it goes with its merge. No second branch for the same task: a new start of a task goes on the branch that is there. Tried again: git push --delete and the API are both refused in the cloud. An unmerged branch is never deleted without the Owner's word. feature/T012-foundation-api-orders is the older copy of pull request 356; the Owner was asked about it.

## D-021 — Plan tasks of one shape go through the pipeline in one run
- Date: 2027-01-01 · By: Coordinator
- Why: the steps around a task (attack, audit, security, full CI twice, review, merge) take about 50 minutes, whether it is 13 tests or 300. T011 and T013 to T016 have the same shape and the same files.
- How: one sheet, one branch, one pull request that names each issue; each commit starts with its own plan task; each issue closes with its own atoms. At most about 350 cases or 60 tests of new behaviour in a run, so that the audit still reads all of it. Nothing of the pipeline is left out.
- Also: the workers run as helpers inside the session of the Coordinator and report at once; the full CI runs beside the audit or the security check.

## D-022 — GitHub merges each pull request into dev as one commit, so it is Verified
- Date: 2027-01-02 · By: Owner ("Email is private, switch", "just from now ahead")
- Why: every commit from the cloud is signed with a key that is on no account, so GitHub shows it as Unverified. GitHub signs what it merges itself.
- How: a squash merge by the API with our own title and text, never the default text. Before it, the trial merge of GitHub (`refs/pull/<n>/merge`) must have the noreply address as author, else stop and tell the Owner. Read back `verified` after it. First one: 9dcd0f4 (pull request 362), verified. dev into main is a merge commit, not a squash.
- Old commits stay as they are: no history is rewritten for a badge. The cloud key never goes on the Owner's account.

## D-023 — No shortcuts, and keep going
- Date: 2027-01-02 · By: Owner (a picture with the two rules, "add this two new rules and enforce it")
- Why: root causes instead of workarounds, and hot paths near the limit of the hardware instead of the first working result. Cold repairs stay simple.
- How: RULES.md rules 25 and 26 hold the words of the Owner. The lines `Root cause:` and `Hot path:` in the sheet, `Root cause:` and `Speed:` in the reports, and a finding for each shortcut. They hold from now on, also for the running task t-932 (Owner: "Enforce those rules from now").
- The gate: t-934 teaches `factory.py` to refuse a sheet, an audit and a pull request without these lines. Until then the Coordinator checks them by hand.
- Read by the Coordinator: a limit against strangers, a dead dependency or a full memory is no crutch. It never stands in for slow code.
