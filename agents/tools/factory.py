#!/usr/bin/env python3
"""factory.py — queue, gates and run state for the software factory.

stdlib only (RULES.md rule 5). Operating manual: agents/factory/FACTORY.md.
Pipeline spec: agents/factory/pipeline.spec.json.

Commands:
  new <id> "<title>"        create task file + run state, append to backlog
  next                      print the next queued task and its brief helpers
  status [<id>]             run state for one task, or all active runs
  gate <id> <phase>         check the phase gate; on pass, advance state
  flag <id> <key> [value]   set a judgement flag (tests_green, merged, distilled)
  prune <id>                delete the run workspace after distill gate passed
  report                    factory dashboard: queue, runs, misses, graph lint

Safety rules enforced here (audit C1, C2, C3, C6, C7):
  - ids must match ^t-\\d{3}$ and resolve inside temp-data/runs before any write or delete
  - a gate acts only on the run's current phase; it never skips or repeats
  - audit passes only with an explicit "verdict: PASS" and no "verdict: FAIL"
  - flags accept only the strict strings "true" / "false" and only known keys
  - state files are written atomically; a corrupt state file is reported, not a crash
"""
import json
import os
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
FACTORY = ROOT / "agents" / "factory"
BACKLOG = FACTORY / "backlog.md"
TASKS = FACTORY / "tasks"
RUNS = ROOT / "temp-data" / "runs"
DONE = FACTORY / "DONE.md"

SPEC_PATH = FACTORY / "pipeline.spec.json"


def _load_spec():
    """Load the pipeline spec. Fail closed: a missing or incomplete spec stops the tool."""
    try:
        spec = json.loads(SPEC_PATH.read_text())
    except (OSError, json.JSONDecodeError) as e:
        raise SystemExit(f"refused: cannot load {SPEC_PATH}: {e}")
    steps = spec.get("steps")
    if not steps or not all(isinstance(st, dict) and "id" in st and isinstance(st.get("check"), dict)
                            for st in steps):
        raise SystemExit(f"refused: {SPEC_PATH} must list steps, each with an id and a check")
    return spec, steps


SPEC, STEPS = _load_spec()
PHASES = [st["id"] for st in STEPS]
CHECKS = {st["id"]: st["check"] for st in STEPS}
for _phase, _check in CHECKS.items():
    if _check.get("type") not in {"spec_fields", "artifact", "dir_nonempty", "flag", "verdict", "flag_and_lint"}:
        raise SystemExit(f"refused: step {_phase!r} has unknown check type {_check.get('type')!r}")

ID_RE = re.compile(r"^t-\d{3}$")
VERDICT_PASS_RE = re.compile(r"^\s*verdict:\s*PASS\b", re.IGNORECASE | re.MULTILINE)
VERDICT_FAIL_RE = re.compile(r"^\s*verdict:\s*FAIL\b", re.IGNORECASE | re.MULTILINE)


class CorruptState(Exception):
    pass


def _valid_id(task_id):
    return isinstance(task_id, str) and bool(ID_RE.match(task_id))


def _run_dir(task_id):
    """Return RUNS/<id> only if the id is valid and the result stays inside RUNS."""
    if not _valid_id(task_id):
        raise ValueError(f"invalid task id {task_id!r}; expected t-NNN")
    run = (RUNS / task_id).resolve()
    if run.parent != RUNS.resolve():
        raise ValueError(f"task id {task_id!r} resolves outside temp-data/runs")
    return RUNS / task_id


def _state_path(task_id):
    return _run_dir(task_id) / "state.json"


def _load_state(task_id):
    p = _state_path(task_id)
    if not p.exists():
        return None
    try:
        return json.loads(p.read_text())
    except (json.JSONDecodeError, UnicodeDecodeError) as e:
        raise CorruptState(f"corrupt state for {task_id} at {p.relative_to(ROOT)}: {e}")


def _save_state(task_id, state):
    p = _state_path(task_id)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_text(json.dumps(state, indent=2) + "\n")
    os.replace(tmp, p)


def _task_ids():
    return sorted(p.stem for p in TASKS.glob("*.md") if p.name != "README.md" and _valid_id(p.stem))


def cmd_new(task_id, title):
    if not _valid_id(task_id):
        print(f"invalid task id {task_id!r}; expected t-NNN")
        return 1
    if "\n" in title or "\r" in title or "|" in title:
        print("title must be one line without '|'")
        return 1
    if _state_path(task_id).exists():
        print(f"run {task_id} already exists")
        return 1
    spec = TASKS / f"{task_id}.md"
    if not spec.exists():
        spec.write_text(
            f"# {task_id} — {title}\n"
            "- Goal: \n"
            "- Pass check: \n"
            "- Scope boundary: \n"
            "- project: \n"
            "- task-type: code\n"
            '- Context bundle: python3 agents/tools/graph.py bundle "<keywords>"\n'
            "- Fast path: no: full research\n"
        )
    _save_state(task_id, {"task": title, "phase": "spec", "started": date.today().isoformat(),
                          "rounds": {}, "flags": {}})
    row = f"| {task_id} | {title} | - | - | active |\n"
    text = BACKLOG.read_text()
    if not text.endswith("\n"):
        text += "\n"
    BACKLOG.write_text(text + row)
    print(f"created {spec.relative_to(ROOT)} and run state; backlog updated")
    return 0


def _backlog_rows():
    rows = []
    for line in BACKLOG.read_text().splitlines():
        if line.startswith("|") and not line.startswith("| id") and "---" not in line:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 5:
                rows.append(cells)
    return rows


def cmd_next():
    for cells in _backlog_rows():
        if cells[4] in ("queued", "active"):
            task_id = cells[0]
            print(f"next task: {task_id} — {cells[1]} (status {cells[4]})")
            spec = TASKS / f"{task_id}.md"
            if spec.exists():
                print(f"spec: {spec.relative_to(ROOT)}")
            state = _load_state(task_id) if _valid_id(task_id) else None
            if state:
                print(f"phase: {state['phase']}")
            else:
                print("no run state yet — agents/tools/factory.py new will start tracking")
            return 0
    print("backlog empty — nothing queued")
    return 1


def cmd_status(task_id=None):
    ids = [task_id] if task_id else _task_ids()
    rc = 0
    for tid in ids:
        if not _valid_id(tid):
            print(f"{tid!r}: invalid task id")
            rc = 1
            continue
        try:
            state = _load_state(tid)
        except CorruptState as e:
            print(f"{tid}: {e}")
            rc = 1
            continue
        if state is None:
            print(f"{tid}: no run state")
            continue
        flags = " ".join(f"{k}={v}" for k, v in state.get("flags", {}).items())
        rounds = " ".join(f"{k}:{v}" for k, v in state.get("rounds", {}).items())
        print(f"{tid}: phase={state['phase']} started={state.get('started')} {flags} {rounds}")
    return rc


def _audit_passes(text):
    return bool(VERDICT_PASS_RE.search(text)) and not VERDICT_FAIL_RE.search(text)


def _spec_field(text, name):
    """Value of a '- name: value' line in a task spec, or '' if absent."""
    for line in text.splitlines():
        m = re.match(r"^- ([A-Za-z -]+):\s*(.*)$", line)
        if m and m.group(1).strip().lower() == name.lower():
            return m.group(2).strip()
    return ""


def _check_phase(task_id, run, state, phase):
    """Return (ok, reasons) using the check declared for this phase in the spec."""
    check = CHECKS[phase]
    kind = check["type"]
    if kind == "spec_fields":
        spec = TASKS / f"{task_id}.md"
        if not spec.exists():
            return False, [f"missing {spec.relative_to(ROOT)}"]
        text = spec.read_text()
        why = []
        for name in check["required"]:
            if name in ("Goal", "Pass check", "Scope boundary"):
                if not _spec_field(text, name):
                    why.append(f"{name} is empty")
            elif not _spec_field(text, name):
                why.append(f"{name} is empty")
        if _spec_field(text, "task-type") == "non-code":
            why.append("task-type non-code is not enforced by the tool yet; use the code flow or ask for a fix")
        return not why, why
    if kind == "dir_nonempty":
        target = run / check["path"]
        ok = target.is_dir() and any(p.is_file() for p in target.rglob("*"))
        return ok, [] if ok else [f"{(run / check['path']).relative_to(ROOT)} missing or empty"]
    if kind == "artifact":
        target = run / check["path"]
        ok = target.is_file() and target.stat().st_size > 0
        return ok, [] if ok else [f"missing/empty {target.relative_to(ROOT)}"]
    if kind == "verdict":
        target = run / check["path"]
        ok = target.is_file() and _audit_passes(target.read_text(errors="replace"))
        return ok, [] if ok else [f"{target.relative_to(ROOT)} must contain 'verdict: PASS' and no 'verdict: FAIL'"]
    if kind == "flag":
        ok = state.get("flags", {}).get(check["flag"]) is True
        return ok, [] if ok else [f"flag {check['flag']} not set to true (use: flag {task_id} {check['flag']} true)"]
    if kind == "flag_and_lint":
        why = []
        if state.get("flags", {}).get(check["flag"]) is not True:
            why.append(f"flag {check['flag']} not set to true (use: flag {task_id} {check['flag']} true)")
        lint = subprocess.run([sys.executable, str(ROOT / "agents" / "tools" / "graph.py"), "lint"],
                              capture_output=True, text=True)
        if lint.returncode != 0:
            why.append("graph lint failed; fix the graph before distill-prune")
        return not why, why
    return False, [f"unknown check type {kind!r}"]


def cmd_gate(task_id, phase):
    if not _valid_id(task_id):
        print(f"invalid task id {task_id!r}; expected t-NNN")
        return 1
    if phase not in PHASES:
        print(f"unknown phase {phase!r}; phases: {', '.join(PHASES)}")
        return 2
    state = _load_state(task_id)
    if state is None:
        print(f"no run state for {task_id}")
        return 1
    if phase != state["phase"]:
        print(f"GATE REFUSED {task_id}/{phase}: run is at {state['phase']!r}; "
              f"only the current phase can be gated")
        return 1
    run = _run_dir(task_id)
    ok, why = _check_phase(task_id, run, state, phase)
    if ok:
        idx = PHASES.index(phase)
        state["phase"] = PHASES[idx + 1] if idx + 1 < len(PHASES) else "complete"
        state.setdefault("rounds", {})[phase] = state["rounds"].get(phase, 0) + 1
        _save_state(task_id, state)
        print(f"GATE PASS {task_id}/{phase} -> next phase: {state['phase']}")
    else:
        print(f"GATE FAIL {task_id}/{phase}: " + "; ".join(why))
    return 0 if ok else 1


ALLOWED_FLAG_KEYS = frozenset(c["flag"] for c in CHECKS.values() if "flag" in c)
FLAG_VALUES = {"true": True, "false": False}


def cmd_flag(task_id, key, value="true"):
    if not _valid_id(task_id):
        print(f"invalid task id {task_id!r}; expected t-NNN")
        return 1
    if key not in ALLOWED_FLAG_KEYS:
        print(f"unknown flag {key!r}; allowed: {', '.join(sorted(ALLOWED_FLAG_KEYS))}")
        return 1
    if value not in FLAG_VALUES:
        print(f"flag value must be exactly 'true' or 'false', got {value!r}")
        return 1
    state = _load_state(task_id)
    if state is None:
        print(f"no run state for {task_id}")
        return 1
    state.setdefault("flags", {})[key] = FLAG_VALUES[value]
    _save_state(task_id, state)
    print(f"{task_id}: {key}={state['flags'][key]}")
    return 0


def cmd_prune(task_id):
    if not _valid_id(task_id):
        print(f"invalid task id {task_id!r}; expected t-NNN")
        return 1
    state = _load_state(task_id)
    if state is None:
        print(f"no run state for {task_id}")
        return 1
    if state["phase"] != "complete":
        print(f"refusing: {task_id} is at {state['phase']!r}; the distill-prune gate must pass first")
        return 1
    run = _run_dir(task_id)
    # Write the records first, delete last: a crash after this leaves a recorded
    # run with its evidence still on disk, never a deleted run with no record.
    rows = []
    for line in BACKLOG.read_text().splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.startswith("|") else None
        if cells and len(cells) >= 5 and cells[0] == task_id:
            cells[4] = "done"
            rows.append("| " + " | ".join(cells) + " |")
        else:
            rows.append(line)
    BACKLOG.write_text("\n".join(rows) + "\n")
    title = str(state.get("task", "")).replace("\n", " ")
    with DONE.open("a") as f:
        f.write(f"- {date.today().isoformat()} {task_id} {title} — pruned; distillation recorded in graph\n")
    if run.exists():
        import shutil
        shutil.rmtree(run)
    print(f"pruned {run.relative_to(ROOT)}; logged to DONE.md")
    return 0


def cmd_report():
    rows = _backlog_rows()
    queued = sum(1 for r in rows if r[4] == "queued")
    active = sum(1 for r in rows if r[4] == "active")
    done = sum(1 for r in rows if r[4] == "done")
    print(f"backlog: {queued} queued, {active} active, {done} done")
    rc = 0
    for tid in _task_ids():
        try:
            state = _load_state(tid)
        except CorruptState as e:
            print(f"  run {tid}: {e}")
            rc = 1
            continue
        if state:
            print(f"  run {tid}: phase={state['phase']}")
    misses = ROOT / "graph" / "misses.log"
    if misses.exists():
        lines = [l for l in misses.read_text().splitlines() if l.strip()]
        gaps = sum(1 for l in lines if "\tgap\t" in l)
        print(f"graph misses: {len(lines)} total, {gaps} gaps")
    lint = subprocess.run([sys.executable, str(ROOT / "agents" / "tools" / "graph.py"), "lint"],
                          capture_output=True, text=True)
    print(lint.stdout.strip().splitlines()[-1] if lint.stdout else "graph lint: no output")
    if lint.returncode != 0:
        rc = 1
    tests = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "agents/tests"],
                           cwd=ROOT, capture_output=True, text=True)
    print("factory tests: " + ("OK" if tests.returncode == 0 else "FAIL (run: python3 -m unittest discover -s agents/tests -v)"))
    if tests.returncode != 0:
        rc = 1
    lean = subprocess.run([sys.executable, str(ROOT / "agents" / "tools" / "lean_check.py")],
                          capture_output=True, text=True)
    print("lean proofs: " + ("OK" if lean.returncode == 0 else "FAIL (run: python3 agents/tools/lean_check.py)"))
    if lean.returncode != 0:
        rc = 1
    return rc


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    cmd, rest = argv[1], argv[2:]
    try:
        if cmd == "new" and len(rest) >= 2:
            return cmd_new(rest[0], " ".join(rest[1:]))
        if cmd == "next":
            return cmd_next()
        if cmd == "status":
            return cmd_status(rest[0] if rest else None)
        if cmd == "gate" and len(rest) >= 2:
            return cmd_gate(rest[0], rest[1])
        if cmd == "flag" and len(rest) >= 2:
            return cmd_flag(rest[0], rest[1], rest[2] if len(rest) > 2 else "true")
        if cmd == "prune" and rest:
            return cmd_prune(rest[0])
        if cmd == "report":
            return cmd_report()
    except (ValueError, CorruptState) as e:
        print(f"refused: {e}")
        return 1
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
