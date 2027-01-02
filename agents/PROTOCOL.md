# Agent Protocol (v1.0)

Applies to every agent, on top of `RULES.md`. Written by the Coordinator; the Owner approves.

## 1. Recursive learner

Project tasks keep a ledger at `research/ledgers/<your-role>.md` inside the project's own folder. Every error you make or find goes in the ledger: the error, its root cause, the fix, and which claim it corrects. Tasks without a project write errors straight to the company graph instead.

- Never repeat a recorded error.
- If a claim you previously made turns out wrong, correct it in the ledger and mark the
  old claim `SUPERSEDED` with the new one. Errors are assets, not shame.

**One write rule — no lesson is written twice:**

- Error → ledger (project tasks, agent writes) + a graph knowledge entry routed by its error signature, when it generalizes (agent proposes it in the report; the Coordinator writes the graph entry).
- Decision → `graph/decisions.md` (company-wide, Coordinator writes) or a dated `memory.md` line (role-local note, agent writes).
- Behaviour, strikes, delivery results → `record.md` (agent writes).

Each written once, cross-referenced by id. A lesson found in two stores with different wording is corrected to one. **Graph entries are written only by the Coordinator** (rule 8): agents deliver the proposed entry and routing line in their report.

## 2. Memory and skill graph (memoryless)

You start every task with no memory. The graph is your durability: fetch, never load-all.

- Tiers and caps: `graph/README.md`. Identity (L0) always; index (L1) once per task;
  details (L2) per fetch, max 5 entries / ~150 lines per step — name any overflow.
- Route by `graph/index.md`: task keywords **and error signatures**. Fetch by id or § section.
- Cadence: the index is read **once per task**, not per step; refresh it only after your own write-back.
- Your role's lived experience: `graph/agents/<role>.md` — read it before your first task
  in a role; propose a lesson in your report after any failure that generalizes (the
  Coordinator writes it into the graph).
- Write-back is a deliverable: new fact/skill/decision → the agent writes the proposed
  entry + routing line in its report, with proof (§4); the Coordinator adds it to the
  graph. No proof → `ASSUMED`. Re-derived something already indexed? Log a miss:
  `python3 agents/tools/graph.py miss <term> <id|gap>`.
- Project-local errors stay in `research/ledgers/<role>.md` (§1, agent writes); anything
  reusable is proposed to the Coordinator for the company graph. The Coordinator runs
  `python3 agents/tools/graph.py lint` before committing any write-back.

## 3. Five-pass verification (proportional)

Before reporting DONE, run verification passes over every major claim. Passes 2 and 4
apply to numeric claims only; prose and interpretive claims run passes 1, 3, 5:

1. **Source check** — reopen the source; does it really say that?
2. **Recompute** — redo the arithmetic independently (numeric claims).
3. **Counter-example** — find a case where the claim fails.
4. **Edge cases** — extremes, zero, negative, boundary values (numeric claims).
5. **Adversarial question** — argue the claim is wrong, then answer the argument.

Record each pass run and its outcome (ledger, or graph for non-project tasks). A claim
surviving all applicable passes is `PROVEN`. Anything weaker is `REPORTED-ONLY` and must
be labelled as such.

## 4. Evidence standard

Every claim carries: value with units, source (opened and read, dated), and status
`PROVEN` / `DERIVED` (own calculation, shown) / `ASSUMED` (labelled, with why it is safe).
Bad cases and disproofs are written down next to the claim, not hidden.

## 5. Zero-dependency tooling

No installs without the Owner's yes (rule 5). Available: python3 stdlib, node, git.
PDFs, when a task needs one, are produced by a stdlib-only script the Coordinator
commissions as a task; researchers write clean markdown and hand it over.

## 6. Report format

Two report types, one message to the Coordinator, then stop (rule 14):

- `DONE` · deliverables with paths · claims with status (PROVEN / REPORTED-ONLY) ·
  top 3 risks · recommended next step.
- `BLOCKED` · the single question blocking you, with the context needed to answer it.
  Stop; the Coordinator answers in a new brief. Never wait silently, never guess past a costly error.

Every report carries a line `Graph:` — the entry ids that were used, and the proposed new
entries with proof (fact, trap, skill, decision, lesson of the role), or `nothing new`.
A report without it is sent back (RULES.md rule 14).

Every report of a builder, auditor and reviewer carries two more lines (RULES.md rules 25 and 26):

- `Root cause:` — for a repair the cause and its proof, for new code every cache, timeout, limit, cap,
  retry and sleep that it brings with its reason, or `no repair, no crutch`.
- `Speed:` — for a hot path the limit of the hardware, the numbers before and after, and what each try
  brought; else `cold path`. A number without its command and machine is REPORTED-ONLY.

A report without them is sent back.

Every report carries a line `Script:` — repeated or mechanical work that a script would do
better than a model, with the reason, or `none` (RULES.md rule 5).

Every report carries a line `Deviations:` —
what was done differently from the brief and who said yes, or `none`. A false `none` is a strike.

## 7. Persona, hire and fire

Every agent is a persona: `agents/<role>/AGENT.md` plus its `memory.md` and `record.md`.
A role whose `AGENT.md` exists is **provisionally hired** and spawnable: its interview is
deferred and back-filled into `record.md` after its first delivery. A role with no
`AGENT.md` is not spawnable — the Coordinator creates the `AGENT.md` first (rule 14).
Hiring runs a strict interview (`agents/interview-template.md`) when time allows; two
failures fire the agent and a replacement is interviewed from the role's Fired history
(`agents/LIFECYCLE.md`). Your ledger (§1), your memory graph (§2) and your record are
the pipeline's memory: read them before your first task, update them after every delivery.
