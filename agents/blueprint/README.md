# Atomic blueprint system

Small local models build software reliably only when each job is one atom: one behaviour, one file, one proof, one fresh session. This system plans a project that way, then runs the plan one atom at a time with scripts judging the result.

## The parts

| File                             | Role                                                                                                                     |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| `atomic-master-prompt.md`        | Give to a frontier model. It interviews you, then writes the blueprint. It is the only "clever" step.                    |
| `PLAN-JSON-ADDENDUM.md`          | Append to the master prompt, so the same plan also comes out as `plan.json`.                                             |
| `atomic-blueprint-template.html` | The page you read the plan on. Its data block holds a worked example, "Cairn". Replace only that block for your project. |
| `example-plan.json`              | A small complete plan in the JSON shape the tools read. Use it as the reference when you write your own.                 |
| `../tools/blueprint.py`          | Checks a plan, prints the prompt of the next atom, and gates each atom. Standard library only.                           |

The HTML page is for people. `plan.json` is for the scripts. Keep the two in step: the script reads only `plan.json`.

## Use it

1. **Plan.** Give the model `atomic-master-prompt.md`, `PLAN-JSON-ADDENDUM.md` and `atomic-blueprint-template.html`. Answer its interview. Save its JSON as `temp-data/runs/<project>/plan.json`. That path is gitignored, so the plan stays private.
2. **Check.** Run the checker until it prints `0 errors`:
   ```bash
   python3 agents/tools/blueprint.py check temp-data/runs/<project>/plan.json
   ```
   It refuses cycles, writes outside a task's files, vague words, tests that no atom turns green, parallel atoms that write the same file, unknown facts or skills, and prompts over 1,200 words.
3. **Build.** Take the next atom, paste its prompt into a fresh session of a small model, then gate its result:
   ```bash
   python3 agents/tools/blueprint.py next temp-data/runs/<project>/plan.json
   python3 agents/tools/blueprint.py gate temp-data/runs/<project>/plan.json A01 --run
   ```
   `next` prints one prompt, whose first and last lines carry the same check code. The worker should repeat that code in its answer; the tool does not check this yet. `gate` refuses while a dependency is open, runs the atom's proof when you pass `--run`, fails on any changed file outside the task's files, and marks the atom done only when the proof succeeds.
4. **Track.** `status` lists done and pending atoms. The state file is `temp-data/runs/<project>/state.json`.
5. **Close.** The last atom of each task is a block-12 atom that writes a handoff note. Only then is the task closed.

## What the tool enforces, and what it does not

Enforced now:

- Structure: required fields, block 0 to 12, allowed roles, risk, research and needs values, title length.
- Limits: at most 3 reads, 2 skills, 5 do actions, 2 writes, 3 instead pairs, 1,200 words per prompt.
- Order: every `after` exists and the graph has no cycle. Parallel atoms that write the same path are refused.
- Tests: each named test is turned green by exactly one atom.
- Language: the vague words from section 10.8 of the master prompt.
- Gate: dependencies done, proof succeeds, changed files stay inside the task.

Not enforced yet. Each is part of the master prompt's design, and the tool does not check it:

- The attempt ladder (section 5.9): retries, fresh sessions and splits happen by hand.
- Hidden test sets, locked-test fingerprints and coverage thresholds (section 5.8).
- The council and the research levels R0 to R5 (sections 5.4 and 5.5). The tool only stores the level.
- The checkpoint every 8 atoms (section 5.3).
- The docker-only rule. The proof commands run in your shell from the repository root. A project that needs a container wrapper, such as `./ws`, must supply it, and its proofs must call it.
- The page's own checks (`node --check`, the stranger test, the self-check list in section 10).

## Safety

- `gate --run` executes the `proof.cmd` text from the plan. Read every proof command before you run it, and run only in a workspace you trust.
- The gate's file check reads `git status`. Run it in a clean tree, or pass `--no-tree-check` when you know the tree is clean for that atom.
- Plans hold private project detail. Keep them in `temp-data/`, which git ignores, or in your private copy.
