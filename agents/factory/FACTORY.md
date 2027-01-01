# The Factory

`<company-name>` is a software factory: it takes tasks from a backlog and ships verified, merged code with almost no human in the loop. The Owner states goals and rules; the factory states everything else.

**Values, in order: reliability > verification > zero-waste > speed.** A slower shipment that cannot be wrong beats a fast one that might be. Speed is a side effect of graph caching and of never redoing work, never of skipped checks. One agent runs at a time (RULES.md rule 24); concurrency is not a value here.

## The factory loop (autonomous)

```
┌→ 1. INTAKE    read agents/factory/backlog.md; pick the next task (value/risk order)
│  2. SPEC      Coordinator writes the atomic task spec + pass check;
│               checks the graph for a cached Research Brief (fast path)
│  3. RUN       execute agents/PIPELINE.md; every artifact lands in
│               temp-data/runs/<task-id>/ — nothing exists outside it
│  4. GATES     each phase exits only on its gate (agents/factory/pipeline.spec.json);
│               the tool checks order, artifacts and state; the Coordinator judges
│               content gates. No phase trusts the previous phase's self-report
│  5. MERGE     reviewer checks PR + CI + repo integrity, merges
│  6. DISTILL   reusable knowledge → graph/ (with proof, routed)
│  7. PRUNE     delete temp-data/runs/<task-id>/ — raw data is scrap,
│               the graph is the memory
└── 8. LOG      one line to agents/factory/DONE.md; the Owner is told only exceptions
   repeat until the backlog is empty or an escalation fires
```

## Autonomy contract

The factory decides **alone**: task decomposition, agent counts within caps, model routing, research topics, test design, fix iterations, retries inside a step, pruning.

The factory **stops and escalates** only for (RULES.md rule 2):

- money (purchases, paid credits),
- installing software or new dependencies,
- security-sensitive decisions (secrets, network, deletion from outside),
- a task whose ambiguity would make a permanent mistake,
- **two consecutive failures of the same task** → the run stops, the holder takes a strike (LIFECYCLE.md §3), replacement path per §4.

Everything else is decided, logged, and reported after the fact in one line.

## Zero-waste data contract

1. **Generate:** every phase writes to `temp-data/runs/<task-id>/` only (research drafts, attack findings, audit docs). Runs are ephemeral by design.
2. **Distill:** after merge, the Coordinator extracts what generalizes — verified facts, traps, error signatures, skills, decisions — into `graph/` entries with routing lines and proof. A run that produced no graph entries produced no durable value; say so in the log line.
3. **Prune:** delete the run directory — only after the distill gate passed. `prune <id> "<distilled entry ids | no durable value>"` writes the DONE line; the tool never claims distillation it did not see. The graph is the only survivor. Re-deriving from a pruned run is impossible by design — that is the point.
4. **Cache:** the distilled Research Brief is indexed as `K-brief-<n>` in `graph/knowledge/briefs.md` with status and verified date, so the next similar task **skips research entirely** (PIPELINE.md fast path). The Coordinator owns expiry: a brief older than 90 days is full research. The factory gets faster the more it ships; waste never accumulates.

## Roles in the loop

- **the Owner (Human/Owner):** goals, rules, reversals. Nothing else.
- **Kai (Coordinator):** drives the loop, writes specs and briefs, routes attacks, counts builders, judges gates, distills. Writes no code. Runs **one agent at a time** (RULES.md rule 24): spawn, receive report, next.
- **Pipeline agents** (`agents/<role>/AGENT.md`): researchers, attackers, test writers, lean testers, builders, auditors, reviewer. Hired per LIFECYCLE.md, memoryless per PROTOCOL.md §2, struck and fired per LIFECYCLE.md §3–4.
- **Graph + tools:** `graph/` is the factory's memory; `agents/tools/factory.py` drives the queue and gates; `agents/tools/graph.py` routes knowledge.

## Directory map

```
agents/factory/
  FACTORY.md          this file — the operating manual
  pipeline.spec.json  machine-readable pipeline: steps, caps, gates, artifacts
  backlog.md          the queue: what the factory will build next
  tasks/<id>.md       one atomic task spec per file (project, task-type required)
  temp-data/runs/<id>/          ephemeral run workspace (distilled, then pruned)
  attack-synthesis.md the 200x program: ranked findings and fix plan (waves 1–6)
  DONE.md             append-only shipping log, one line per task
agents/tools/
  factory.py          queue, gates, run state, distill/prune checks, report
  graph.py            memoryless retrieval (graph/README.md)
<project folders>/  anywhere the user chooses; each is its own git repo (code lives and merges there)
projects/<name>.md  optional card in the workspace: repo address, path, status, key information.
                    Cards are siblings, not files inside the project folders: a project's own
                    .git is a boundary the outer repo will not cross.
```

Built code lands in the task's project repo (the spec's `project:` field), or in `agents/tools/`
and the governance files here when there is no project. The "nothing exists outside the
run folder" rule scopes to non-source artifacts: research drafts, attack findings, audit
docs.

## Starting / stopping

- **Start:** `python3 agents/tools/factory.py next` → spec complete (goal, pass check, scope, project, task-type)? → run the pipeline per spec and task type.
- **Pause:** the backlog is the state. Anything unfinished lives in `temp-data/runs/<id>/state.json`; a new session resumes from the recorded phase, memoryless.
- **Health:** `python3 agents/tools/factory.py report` — queue depth, active runs, gate status, strikes, miss gaps, graph lint. Run it at every session start.
