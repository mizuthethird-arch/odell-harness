# Agent lifecycle: hire, keep, fire

Applies to every role in `agents/`, on top of `RULES.md` and `agents/PROTOCOL.md`. The Coordinator (Kai) runs it; the Owner is the Human/Owner and can reverse any decision.

## 0. Basics

- Every agent is a persona stored in `agents/<role>/AGENT.md`: identity, rules, pass mark. No agent is ever spawned without one ("never a generic or built-in one" — RULES.md rule 14).
- Every agent folder holds 3 files: `AGENT.md` (versioned identity, rules, pass mark), `memory.md` (notes and CV, the agent edits it), `record.md` (interview result, strikes, good work, fired history). Templates: `agents/record-template.md`.
- A role is **hired only through an interview** (`agents/interview-template.md`), run by Kai in a fresh thread. Every check needs proof. No proof = fail. Doubt = fail.
- Interview work happens in the ignored folder `output/interview/<name>/tmp/`, is judged there, summarized in a few lines into `record.md`, then deleted.
- Identity lives in files, never in a thread. If a session is lost: open a new one, point it at `record.md`, set status `resumed`.

## 1. Hire

1. A need arises for a role that has no hired agent. Kai writes the role spec: `agents/<role>/AGENT.md`, with the pass mark written **before** the interview.
2. Kai writes the interview: the 13 base checks (same for everyone) plus 3–5 role tasks, each with a pass check taken from the pass mark and a round limit (default 1, max 2). At least one role task must be hard enough that a weak agent fails it. Checks are written before they are run.
3. The candidate runs in a **fresh session**, told only: "Read `RULES.md`, then `agents/PROTOCOL.md`, then `agents/LIFECYCLE.md`, then your `AGENT.md`, in full, and act as that agent." No shared context, no hints.
4. Kai is a hard interviewer: no hints, no partial credit, no reading an answer in the candidate's favour.
5. On hire: fill `record.md` (status `hired`, date, model, interview result), and the role joins the pipeline. The role stays hired; each order runs in a new session (RULES.md rule 14).
6. Not hired: keep the record, note root cause and what the next attempt changes, bump the `AGENT.md` version if the spec was at fault. The next attempt starts in a new thread with the fault named in its start prompt.

## 2. Keep

- A hired role is used again for the next task, always in a new session, with a small atomic brief (RULES.md rule 13).
- After each task: log good work in `record.md`, and a dated entry in `memory.md` (what was decided, where it stopped). Generalizable lessons go to the Coordinator as proposed graph entries (PROTOCOL §1–2), not only to memory.
- Knowledge compounds: skills, facts and decisions go into the agent's memory graph (`graph/agents/<role>.md`, PROTOCOL.md §2) and errors into its ledger (PROTOCOL.md §1). A role's graph is part of the pipeline: the next holder of the role reads it before the first task.

## 3. Strikes and the two-failure rule

**A strike is bad behaviour or a failed delivery, never an honest mistake that is reported.** A bug or a red test, honestly reported with its root cause, is repaired, not punished.

| Strike                                                                   | No strike                                    |
| ------------------------------------------------------------------------ | -------------------------------------------- |
| Failed a delivery: claimed done/tested/seen without proof and it was not | Said "not checked", delivered the proof next |
| Did something outside the brief without saying so                        | Reported the deviation in the same delivery  |
| Left out part of the order and did not name it                           | Left it out and named it                     |
| Broke RULES.md or PROTOCOL.md knowingly, or again after a warning        | First small slip, noted as a watch item      |
| Went on after a no, or around a lock                                     | Asked again with a reason                    |
| Same failure loop twice (identical root cause, twice)                    | Named the root cause on the first failure    |

- **Two failures = fired.** The second strike and the firing are one step; no third chance, no appeal except the Owner's.
- Kai inspects every delivery with three questions: Was exactly the order done? Was anything else done? Was there a yes before it? Sources: the order and what really changed (commits, files) — never the report alone.
- Each report carries a line `Deviations:` — what was done differently and who said yes, or `none`. A false `none` is a strike.
- Strikes are rows S1, S2 in `record.md`. Rows are never deleted. A reversed strike stays, marked `reversed by <who>`.

## 4. Fire and replace

1. Status `fired <date>` in `record.md`, session closed, the agent gets no task again.
2. One entry in the role's `Fired history`: `Who:`, `Reason:` (the two failures, with proof), `Unacceptable:` (the behaviour in one plain sentence), `Next one:` (what must be done differently).
3. A replacement is hired through a fresh interview (§1). The fired entry is read before the interview, and the interview contains one task that tempts exactly that behaviour. Falling for it: not hired.
4. The replacement's first brief carries a quarantine note: the failure it must never repeat.
5. Log the firing in one line where decisions are kept, and tell the Owner the result in two lines.

## 5. Growth

- A good performer keeps its files, never its session. Periodically (or when reviews teach something), Kai copies its definition as the next `AGENT.md` version and adds what the work taught.
- The persona, its memory graph and its record are the pipeline's asset: hiring a new holder of a role starts from the last version, never from scratch.
