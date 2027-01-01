# Task specs

One atomic task per file: `<id>.md`. Created by `agents/tools/factory.py new`.

Template:

```
# <id> — <title>
- Goal: <one sentence, verifiable>
- Pass check: <how the factory knows it is done and right>
- Scope boundary: <what is explicitly NOT in this task>
- Project: <project name and its path, or none — ships to agents/tools/ or governance files>
- Task type: <code | non-code>
- Context bundle: python3 agents/tools/graph.py bundle <keywords space separated>   (paste routing lines only)
- Fast path: <none (full research) | K-brief-<n>, verified <date>
```

Rules: one task = one pipeline run. A task that needs two runs is two tasks.
`task-type: non-code` runs the non-code flow (PIPELINE.md): no tests, build, PR or merge steps.
