# Agent templates

Each agent folder holds 3 files: `AGENT.md` (identity, rules, pass mark — written first, before the interview), `memory.md`, `record.md`. Copy the blocks below when a role is created (LIFECYCLE.md §1).

## record.md

```
# <Role> record
- Role: agents/<role>/AGENT.md
- Model: <model and effort>
- Thread: <link>
- Status: candidate | provisional-hired | hired | resumed | fired
- Hired: <date>, interview: <pass/fail, see Interview>
- Version of AGENT.md: <v>

## Strikes (two = fired)
| # | Date | What happened | Proof (link or output) |
|---|------|---------------|------------------------|

## Good work
| Date | Task | Result / proof |
|------|------|----------------|

## Interview
<result and proof per check, from agents/interview-template.md>

## Fired history
<per fired holder of this role: date, who, the two failures with proof,
root cause, what the next one must do. The next candidate reads this before
the interview, and one interview task tempts exactly this behaviour.>
```

## memory.md

```
# Memory
The agent edits this. "close session" adds a dated entry.

## Sessions and notes
- <date>: <decisions, work done, where it stopped, next>

## Experience (CV)
- <date>: <task, result, lesson>
```

## Notes

- `record.md` rows are never deleted. A reversed strike stays, marked `reversed by <who>`.
- `memory.md` is the agent's own; `record.md` is Kai's.
- Knowledge that outlives a holder (facts, skills, decisions) goes to the role's memory graph: `graph/agents/<role>.md` (PROTOCOL.md §2). The next holder reads it before the first task.
