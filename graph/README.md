# Graph system: memoryless by design
The company does not remember by loading everything. It remembers by **fetching the right line at the right moment**. Every agent starts memoryless; the graph is what makes it durable across sessions.

## The rule
> Never load more than the current step needs. Identity is always loaded; knowledge is loaded per fetch, within budget.

## Tiers (load order, and what may load when)

| Tier | What | When | Cap |
|---|---|---|---|
| **L0 Identity** | `RULES.md`, `agents/PROTOCOL.md`, `agents/LIFECYCLE.md`, `agents/<role>/AGENT.md` | Always, at start | fixed, small |
| **L1 Index** | `graph/index.md` | Once per task, to route | ≤ 200 lines |
| **L2 Detail** | `graph/skills/*.md`, `graph/knowledge/*.md`, `graph/decisions.md`, `graph/agents/<role>.md` | Per fetch, by id / § section / keyword | one entry per read; ≤ fetch budget |
| **L3 Archive** | `graph/archive/` (superseded entries, retired skills, old role graphs) | Only when L1/L2 point there | uncapped, read rarely |

**Fetch budget:** a task step may pull at most **5 detail entries (~150 lines)** without naming the overflow in its report. If a step needs more, it is too big for one step (RULES.md rule 13): split it, or state the overflow as a deviation. The budget is what keeps "fetch on demand" from becoming "fetch everything slowly".

## Layout
```
graph/
  index.md          L1 routing table. The only file read "to remember".
  skills/           one file per skill: procedure, traps, pass check. ids S-<n>
  knowledge/        facts by domain (code, tool, godot, blender, …). ids K-<domain>-<n>
                    includes knowledge/briefs.md: surviving Research Briefs (K-brief-<n>)
                    — the factory's fast-path cache (agents/PIPELINE.md). Each brief entry
                    carries status and verified date; the Coordinator expires any brief
                    older than 90 days (full research instead).
  decisions.md      decision log with supersession chains. ids D-<n>
  agents/<role>.md  per-role lived experience: pitfalls, lessons, what the last holder learned
  misses.log        append-only: every time an agent derived something already in the graph
  archive/          L3: superseded/retired entries, kept for forensics
```

**Run artifacts are not graph entries.** `temp-data/runs/<task-id>/` is ephemeral scratch (gitignored): distilled into graph entries at the run's end, then pruned (PIPELINE.md Step 8). The graph holds only what survived distillation — that is the zero-waste contract.
Per-project (PROTOCOL.md §1–2): `research/ledgers/<role>.md` inside the project's own folder, for project-task errors. The company graph is the only graph; project-local memory is the ledger and the project repo's own history.

## IDs and entry format
- `S-001` skill · `K-<domain>-001` fact · `D-001` decision · `R-<role>-001` role lesson. Sequential, never reused; retired entries keep their id, marked `RETIRED`/`SUPERSEDED`.
- Every detail entry: id, content, `verified <date>` + source, and **where the detail lives** (`file § section`). The index line *is* the memory; the detail file is the disk.

## Routing: two keys, not one
An index line answers two different searches:
1. **Task keywords** — what the next agent will type ("import", "pdf", "ci", "merge").
2. **Failure signatures** — the exact error text or symptom an agent will *see* when it hits the trap ("E0601", "413", "test passes on wrong code"). Errors are how memoryless agents search; route for them first.

```
| id | keywords / signature | one-line | fetch |
| K-godot-002 | import, reimport, E0601 | Godot 4: rename requires reimport or refs break | graph/knowledge/godot.md § imports |
```
Write routing lines for the words the *next* agent will type or see — never the words you used today.

## Fetch protocol (per task)
1. Start memoryless: L0 only.
2. Read `graph/index.md` once per task (not per step; refresh after your own write-back); route the current step's keywords **and** any error text you are about to hit.
3. Fetch matched entries only — the named § section, never a whole file "to be safe". Stay within the fetch budget.
4. No match and the step needs knowledge: `agents/tools/graph.py search <term>`; still nothing → derive it, then write it back (§ Write-back) **and** log a miss (§ The graph learns).
5. Never re-derive what an entry already points to. If a fetch turns out stale, correct it in place the same delivery (`SUPERSEDED` line in archive, new id if the fact changed).

## Write-back (after every delivery — it is a deliverable, not a bonus)
- Fact learned/verified → knowledge entry + routing line. **No proof, no entry** (PROTOCOL.md §4): entries carry source and date; an unverified claim enters as `ASSUMED`.
- Skill used/invented → skills entry (procedure + traps + pass check) + routing line.
- Decision → decisions.md + routing line; superseding a decision links both ids.
- Error → project ledger; if it generalizes, also a knowledge line routed by its **error signature**.
- Prune on write: stale → `SUPERSEDED`/`RETIRED` in place, moved to archive; never delete.

## The graph learns (miss log)
Every time an agent derives, re-reads or re-fixes something an entry already covered, it appends one line to `graph/misses.log`:
`<date> <term tried> <what existed: id or "gap"> <note: role and context>`
(written by `agents/tools/graph.py miss <term> <id|gap> <note>` — the note carries the role.)
- `gap` = nothing was indexed → the write-back must add the routing line (this is the fix loop).
- `id` = it existed but routing didn't surface it → the **keywords/signature line is wrong**; rewrite it.
Kai reviews misses.log at each hire/audit: a routing line that missed twice gets rewritten; a gap missed twice becomes a standing index section. The index improves from real failures, not from imagination.

## Bundles (Coordinator's side of the same system)
The Coordinator never pastes whole graphs into briefs (RULES.md rule 13). It runs:
`python3 agents/tools/graph.py bundle <keywords> [--budget 40]` (keywords space separated, no quotes)
which scores index lines by keyword/signature overlap and prints the top matching lines within budget — the brief's context section, fetch-sized. Agents then fetch the details themselves; the bundle only routes.

## Tools
`agents/tools/graph.py` (python3 stdlib only — rule 5):
- `search <term>` — grep ids, routing lines, signatures and entry text.
- `get <id>` — print the entry and its detail location.
- `bundle <terms> [--budget N]` — routing-only context bundle for briefs (terms space separated).
- `miss <term> <id|gap> <note>` — append to misses.log (note carries the role).
- `lint` — index/detail consistency: every routing line resolves to an existing file § section, every detail id is indexed, caps respected (index ≤ 200, detail ≤ 300, role graph ≤ 100 lines), misses.log gap count reported. Run before any write-back commit.

## Caps (enforced by `lint`)
- `index.md` ≤ 200 lines. Over: merge, generalize, retire to archive — do not pad.
- Each detail file ≤ 300 lines. Over: split by subdomain, ids stay stable.
- `graph/agents/<role>.md` ≤ 100 lines.
- Fetch budget: 5 entries / ~150 lines per step, overflow named in the report.