# Addendum to the master prompt: also emit plan.json

Append this to `atomic-master-prompt.md` when you give it to the frontier model. The master prompt builds the blueprint page. This addendum makes the same plan available to the checker and the runner, which read JSON.

---

## Also output `plan.json`

After the blueprint and its checks, output one JSON file, `plan.json`, with exactly these top-level keys: `meta`, `facts`, `skills`, `testSets`, `tasks`. Follow `agents/blueprint/example-plan.json` for the shape. Rules:

- Every atom's `id` is unique across the whole plan, such as `A01`, `A02`. Atom ids sort in running order.
- Every task id is `T` followed by three digits, such as `T001`, with no gaps.
- `after` lists atom ids or task ids that already exist.
- `write` lists only paths inside the task's `files`. A path ending in `/` covers everything under that folder.
- Each `turnsGreen` test name appears in exactly one `testSets` entry. Each test is turned green by exactly one atom.
- `proof.cmd` runs from the repository root without any wrapper that is not in the plan. `proof.success` is a text that must appear in the command's output.
- Use no vague words: properly, correctly, appropriate, handle, similar, etc., as needed, and so on, see above, as before, like the other.
- Output only the JSON in one fenced block. No comments inside it.

Then run `python3 agents/tools/blueprint.py check plan.json` and repair until it prints `0 errors`.
