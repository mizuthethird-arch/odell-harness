# Backlog (TEMPLATE)
The factory queue. One line per task, in value/risk order. Status: `queued` → `active` → `done` | `blocked`.
Add tasks here (Owner or Coordinator). `agents/tools/factory.py new <id> "<title>"` creates the task file and state.

| id | title | value | risk | status |
|----|-------|-------|------|--------|
| t-001 | example task | - | - | queued |
| t-037 | Core of the CI of barpraza-server (T037a) | - | - | active |
| t-901 | factory.py refuses a gate without the graph entries of the step | high | low | queued |
| t-902 | store a worker report in its run and close a merged task (atoms, issue, page state) by script | high | medium | queued |
| t-903 | check a harness commit before the push: address, attribution, personal data, graph lint | medium | low | queued |
