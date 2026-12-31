# Skills (S-<n>)
One file per skill. A skill is a **procedure an agent can follow without re-deriving it**: steps, traps, pass check.

Format per entry:
```
## S-001 — <skill name>
- Use when: <trigger keywords / situation>
- Steps:
  1. <step>
- Traps:
  - <what goes wrong, with the error signature to watch for>
- Pass check: <how to know it worked>
- Verified: <date> · Source: <proof>
```
Keep each file ≤ 300 lines; split by subdomain, ids stay stable. Retire in place (`RETIRED`), never delete.