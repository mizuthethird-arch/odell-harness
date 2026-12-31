# Knowledge (K-<domain>-<n>)
Facts grouped by domain. One file per domain (`code.md`, `tool.md`, `godot.md`, `blender.md`, …).

Format per entry:
```
## K-<domain>-001 — <one-line fact>
- Status: PROVEN | DERIVED | ASSUMED   (PROTOCOL.md §4)
- Verified: <date> · Source: <file/url/output, opened and read>
- Detail: <the fact, with numbers and units>
```
No proof, no entry — unverified claims enter as `ASSUMED` with why it is safe. Stale facts get `SUPERSEDED by K-…-<n>` in place and move to `graph/archive/`.