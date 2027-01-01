# Agent roster (L1)

Census and routing for `agents/`. The Owner ruling 2026-12-31: the full roster is kept.
Every role with an `AGENT.md` is provisionally hired and spawnable (PROTOCOL §7);
domain roles are used when a project's work names them.

## Pipeline core (the factory loop runs these)

| Role                | Folder                       | Files    | Use                                                   |
| ------------------- | ---------------------------- | -------- | ----------------------------------------------------- |
| Coordinator (Kai)   | `agents/coordinator`         | AGENT.md | plans, briefs, gates, distills; never codes (rule 23) |
| Researcher (Sol)    | `agents/researcher`          | 3        | research step, generic topics                         |
| Attacker (Rike)     | `agents/attacker`            | 3        | attacks any output; findings only                     |
| Test writer         | `agents/test-writer`         | 3        | tests first (TDD); mandatory                          |
| Auditor             | `agents/auditor`             | 3        | attacks the implementation; mandatory                 |
| Security specialist | `agents/security-specialist` | 3        | risk only; mandatory (PIPELINE step 6b)               |
| Reviewer            | `agents/reviewer`            | 3        | PR + repo integrity; merges; mandatory                |

## Builder pool (spawn as the role that fits the task, rule 14)

Engineering and craft roles: backend-engineer, frontend-engineer, mobile-engineer,
game-engineer, machine-learning-engineer, devops-engineer, data-engineer,
data-scientist, software-architect, prompt-engineer, ai-researcher, ai-evaluation-specialist,
lean-prover, 3d-artist, 3d-animator, 3d-specialist, concept-artist, vfx-artist,
video-producer, ux-designer, technical-writer, copywriter.
The Coordinator picks by task; a task that fits none names the gap in its spec.

## Domain researchers (project work names them)

aerodynamics, atmosphere, audio, business, camera, environment, game-feel, hud-ux,
lighting, marketing, particle-vfx, performance, propulsion, rendering, rocket-physics,
shader, web-platform researchers; neuromarketing, pricing, seo, social-media, sales,
lifecycle-marketer, brand-designer, business-strategist, business-intelligence-analyst,
competitive-intelligence-analyst specialists.

## Rules

- Every folder holds 3 files: `AGENT.md`, `memory.md`, `record.md` (LIFECYCLE §0). Roles missing files get them created before their first spawn.
- Strikes and deliveries land in `record.md`; lessons in `memory.md` and `graph/agents/<role>.md` (PROTOCOL §1 write rule — never twice).
- Research outputs never live in role folders; they live in `temp-data/runs/` or the project.
