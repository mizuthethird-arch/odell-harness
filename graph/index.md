# Graph index (L1)
Routing table only. Format: `| id | keywords / signature | one-line | fetch |`
Rules, budgets and protocol: `graph/README.md`. Keep ≤ 200 lines; prune, do not pad.
Rows below marked EXAMPLE show the format. Replace them with your own entries.

## Pipeline & rules
| id | keywords / signature | one-line | fetch |
|---|---|---|---|
| R-coordinator-001 | brief, atomic, delegate | Coordinator briefs are small and self-contained; agent must start with zero memory | graph/agents/coordinator.md § R-coordinator-001 |
| R-coordinator-002 | interrupt, stop, session, relayed yes | Never interrupt a worker; an answer must be typed in the blocked session | graph/agents/coordinator.md § R-coordinator-002 |
| R-coordinator-003 | pipeline, attackers, auditor, skipped step | Compare the flow with PIPELINE.md before the first task; only agents run tests | graph/agents/coordinator.md § R-coordinator-003 |
| R-coordinator-004 | brief, rule, regression, scrubber | A rule in a brief can cause the fault; have it attacked first | graph/agents/coordinator.md § R-coordinator-004 |

## Skills
| id | keywords / signature | one-line | fetch |
|---|---|---|---|

## Knowledge
| id | keywords / signature | one-line | fetch |
|---|---|---|---|
| K-example-001 | example, template, format | EXAMPLE: a fact with its source and date | graph/knowledge/example-fact.md § K-example-001 |
| K-brief-1 | barpraza, blueprint, port, rust, mysql, monolith | The blueprint is the research brief of its 341 tasks | graph/knowledge/briefs.md § K-brief-1 |
| K-tool-001 | merge, pull request, email, noreply | GitHub's own merge writes the account's email into the commit | graph/knowledge/tool.md § K-tool-001 |
| K-tool-002 | coverage, docker, rustup, UnknownIssuer, proxy | The coverage image needs the proxy's CA | graph/knowledge/tool.md § K-tool-002 |

## Decisions
| id | keywords / signature | one-line | fetch |
|---|---|---|---|
| D-001 | example, decision, format | EXAMPLE: one decision with its reason | graph/decisions.md § D-001 |
| D-002 | barpraza, pipeline, attackers, auditors | Full pipeline for every barpraza task | graph/decisions.md § D-002 |
| D-003 | barpraza, research, brief, confirm attack | The blueprint is the research; 2 confirm attackers per task | graph/decisions.md § D-003 |
| D-004 | session, reuse, archive, new round | Every order gets a new session; a finished one is closed at once | graph/decisions.md § D-004 |
| D-005 | CI, checks, workflow, merge, pull request | CI is mandatory; no merge past a red or missing check | graph/decisions.md § D-005 |
| D-006 | next task, order, merge, parked, repair | The next task starts only after the current one passed CI and is merged | graph/decisions.md § D-006 |
| D-007 | spec, task sheet, confirm attack, research | Correct a faulty sheet and attack again until clean | graph/decisions.md § D-007 |
