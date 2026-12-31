#!/usr/bin/env python3
"""blueprint.py: check and run an atomic plan (see agents/blueprint/README.md).

stdlib only (RULES rule 5). The plan is JSON, shaped like agents/blueprint/example-plan.json.

Commands:
  check  <plan.json>                      validate the plan (master prompt, section 10, the rules a script can test)
  prompt <plan.json> <atom>               print the nine-part worker prompt for one atom
  next   <plan.json> [--task T001]        print the prompt of the next atom whose dependencies are done
  gate   <plan.json> <atom> [--run] [--no-tree-check]
                                          refuse if a dependency is open; run the atom's proof with --run;
                                          fail on any changed file outside the task's files; mark done on pass
  status <plan.json>                      done and pending atoms

State lives in temp-data/runs/<plan-name>/state.json (gitignored).
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
ROLES = {"researcher", "critic", "judge", "writer", "tester", "builder", "auditor", "librarian", "script"}
RISKS = {"none", "low", "high"}
RESEARCH = {"R0", "R1", "R3", "R5"}
NEEDS = {"small", "large", "person"}
REQUIRED = ["id", "block", "role", "t", "goal", "why", "after", "read", "facts", "skills",
            "do", "write", "instead", "proof", "risk", "research", "needs"]
VAGUE = ["properly", "correctly", "appropriate", "handle", "similar", "etc", "as needed",
         "and so on", "see above", "as before", "like the other"]
MAX_WORDS = 1200


def load_plan(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def covers(pattern, path):
    """A pattern ending in '/' covers every path under that folder; otherwise it covers one file."""
    if pattern.endswith("/"):
        return path == pattern or path.startswith(pattern)
    return path == pattern


def overlap(a, b):
    return covers(a, b) or covers(b, a)


def all_atoms(plan):
    """Return {atom_id: (task_id, atom)}, keeping the first occurrence of each id."""
    out = {}
    for tid, task in plan.get("tasks", {}).items():
        for atom in task.get("atoms", []):
            out.setdefault(atom.get("id"), (tid, atom))
    return out


def dependencies(plan, atoms, atom):
    """Atom ids this atom waits for. A task reference means every atom of that task."""
    deps = set()
    for ref in atom.get("after", []):
        if ref in atoms:
            deps.add(ref)
        elif ref in plan.get("tasks", {}):
            deps.update(a["id"] for a in plan["tasks"][ref].get("atoms", []))
    return deps


def check_fields(plan, tid, atom, errors):
    aid = atom.get("id", "<missing id>")
    for key in REQUIRED:
        if key not in atom:
            errors.append(f"{aid}: missing field '{key}'")
    if not isinstance(atom.get("block"), int) or not 0 <= atom.get("block", -1) <= 12:
        errors.append(f"{aid}: block must be an integer 0-12")
    if atom.get("role") not in ROLES:
        errors.append(f"{aid}: role '{atom.get('role')}' is not one of {sorted(ROLES)}")
    if len(atom.get("t", "")) > 60:
        errors.append(f"{aid}: title is longer than 60 characters")
    if len(atom.get("read", [])) > 3:
        errors.append(f"{aid}: reads more than 3 files")
    if len(atom.get("skills", [])) > 2:
        errors.append(f"{aid}: loads more than 2 skills")
    for s in atom.get("skills", []):
        if s not in plan.get("skills", {}):
            errors.append(f"{aid}: unknown skill '{s}'")
    for f in atom.get("facts", []):
        if f not in plan.get("facts", {}):
            errors.append(f"{aid}: unknown fact '{f}'")
    if not 1 <= len(atom.get("do", [])) <= 5:
        errors.append(f"{aid}: needs 1 to 5 'do' actions")
    writes = atom.get("write", [])
    if not 1 <= len(writes) <= 2:
        errors.append(f"{aid}: writes must list 1 or 2 paths")
    files = plan["tasks"][tid].get("files", [])
    for w in writes:
        if not any(covers(f, w) for f in files):
            errors.append(f"{aid}: writes '{w}', which is outside the task files")
    if len(atom.get("instead", [])) > 3 or any(len(p) != 2 for p in atom.get("instead", [])):
        errors.append(f"{aid}: 'instead' needs at most 3 [not, but] pairs")
    proof = atom.get("proof", {})
    if not proof.get("cmd") or not proof.get("success"):
        errors.append(f"{aid}: proof needs 'cmd' and 'success'")
    if atom.get("risk") not in RISKS:
        errors.append(f"{aid}: risk must be one of {sorted(RISKS)}")
    if atom.get("research") not in RESEARCH:
        errors.append(f"{aid}: research must be one of {sorted(RESEARCH)}")
    if atom.get("needs") not in NEEDS:
        errors.append(f"{aid}: needs must be one of {sorted(NEEDS)}")
    text = " ".join([atom.get("goal", ""), atom.get("why", "")] + atom.get("do", [])
                    + [" ".join(p) for p in atom.get("instead", [])])
    for word in VAGUE:
        if re.search(r"\b" + re.escape(word) + r"\b", text, re.IGNORECASE):
            errors.append(f"{aid}: vague word '{word}' (section 10.8: say the exact thing)")


def check(plan):
    errors, warnings = [], []
    tasks = plan.get("tasks", {})
    if not tasks:
        errors.append("plan has no tasks")
    for tid, task in tasks.items():
        if not re.fullmatch(r"T\d{3}", tid):
            errors.append(f"{tid}: task id must match T001")
        for d in task.get("deps", []):
            if d not in tasks:
                errors.append(f"{tid}: depends on unknown task {d}")
        if not task.get("atoms"):
            errors.append(f"{tid}: has no atoms")

    seen = {}
    for tid, task in tasks.items():
        for atom in task.get("atoms", []):
            aid = atom.get("id", "<missing id>")
            if aid in seen:
                errors.append(f"{aid}: duplicate atom id")
            seen[aid] = True
    atoms = all_atoms(plan)

    for tid, task in tasks.items():
        for atom in task.get("atoms", []):
            check_fields(plan, tid, atom, errors)
            for ref in atom.get("after", []):
                if ref not in atoms and ref not in tasks:
                    errors.append(f"{atom.get('id')}: after '{ref}' does not exist")

    # cycles
    state = {}

    def visit(aid, trail):
        if state.get(aid) == 2:
            return
        if state.get(aid) == 1:
            errors.append(f"cycle through {' -> '.join(trail + [aid])}")
            return
        state[aid] = 1
        if aid in atoms:
            for dep in dependencies(plan, atoms, atoms[aid][1]):
                visit(dep, trail + [aid])
        state[aid] = 2

    for aid in atoms:
        visit(aid, [])

    # tests: every named test is turned green by exactly one atom
    test_names = {}
    for name, ts in plan.get("testSets", {}).items():
        if ts.get("hidden"):
            continue
        for test in ts.get("tests", []):
            test_names[test[0]] = name
    greens = {}
    for aid, (tid, atom) in atoms.items():
        for t in atom.get("turnsGreen", []):
            greens.setdefault(t, []).append(aid)
    for t in greens:
        if t not in test_names:
            errors.append(f"turnsGreen names unknown test '{t}'")
    for t in test_names:
        n = len(greens.get(t, []))
        if n != 1:
            errors.append(f"test '{t}' is turned green by {n} atoms (must be exactly 1)")

    # parallel atoms (no path between them) must not write overlapping paths
    def reach(a, b):
        """True if atom b waits, directly or through others, for atom a."""
        stack, found = [b], set()
        while stack:
            cur = stack.pop()
            if cur not in atoms:
                continue
            for dep in dependencies(plan, atoms, atoms[cur][1]):
                if dep == a:
                    return True
                if dep not in found:
                    found.add(dep)
                    stack.append(dep)
        return False

    ids = list(atoms)
    for i, a in enumerate(ids):
        for b in ids[i + 1:]:
            if atoms[a][0] != atoms[b][0]:
                continue
            if reach(a, b) or reach(b, a):
                continue
            for wa in atoms[a][1].get("write", []):
                for wb in atoms[b][1].get("write", []):
                    if overlap(wa, wb):
                        errors.append(f"{a} and {b} can run in parallel and both write '{wa}'")

    for aid, (tid, atom) in atoms.items():
        words = len(render(plan, aid, atom).split())
        if words > MAX_WORDS:
            errors.append(f"{aid}: prompt is {words} words (limit {MAX_WORDS})")

    if not any(a[1].get("block") == 12 for a in atoms.values()):
        warnings.append("no atom in block 12 (close): add a commit and handoff atom")
    return errors, warnings


def check_code(plan_name, atom):
    digest = hashlib.sha256((plan_name + json.dumps(atom, sort_keys=True)).encode()).hexdigest()
    return digest[:4].upper()


def render(plan, aid, atom):
    code = check_code(plan.get("meta", {}).get("project", "plan"), atom)
    reads = "; ".join(f"{r[0]} {r[1]}" if len(r) > 1 else r[0] for r in atom.get("read", [])) or "Nothing in the project."
    facts = "\n          ".join(plan.get("facts", {}).get(f, {}).get("text", f"MISSING FACT {f}")
                              for f in atom.get("facts", [])) or "Nothing extra."
    skills = []
    for s in atom.get("skills", []):
        sk = plan.get("skills", {}).get(s)
        if sk is None:
            skills.append(f"[{s}] MISSING SKILL")
            continue
        skills.append(f"[{s}] use when {sk['useWhen']}. Steps: {'; '.join(sk['steps'])}. "
                      f"Right: {sk['right']} Wrong: {sk['wrong']} Proof: {sk['proof']}")
    dos = "\n          ".join(f"{i}. {d}" for i, d in enumerate(atom.get("do", []), 1))
    instead = "\n          ".join(f"Not {p[0]}, but {p[1]}." for p in atom.get("instead", [])) or "None."
    lines = [
        f"CHECK {code}",
        f"ATOM {aid} | role: {atom.get('role')}",
        f"GOAL      {atom.get('goal')}",
        f"WHY       {atom.get('why')}",
        f"READ      {reads}",
        f"FACTS     {facts}",
        f"SKILLS    {' '.join(skills) or 'None.'}",
        f"DO        {dos}",
        f"WRITE     {', '.join(atom.get('write', []))}",
        f"INSTEAD   {instead}",
        f"PROOF     {atom['proof']['cmd']}",
        f"          Success: {atom['proof']['success']}",
        "ANSWER    DONE, NEED: <question> or FAIL: <reason>. One LEARNED line if useful. Then stop.",
        f"CHECK {code}",
    ]
    return "\n".join(lines)


def state_path(plan_path, explicit=None):
    if explicit:
        return Path(explicit)
    return ROOT / "temp-data" / "runs" / Path(plan_path).stem / "state.json"


def load_state(path):
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return {"done": []}


def save_state(path, state):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, indent=2), encoding="utf-8")
    tmp.replace(path)


def ordered_ids(plan):
    out = []
    for task in plan.get("tasks", {}).values():
        out.extend(a["id"] for a in task.get("atoms", []))
    return out


def cmd_check(args):
    plan = load_plan(args.plan)
    errors, warnings = check(plan)
    for w in warnings:
        print(f"WARN  {w}")
    for e in errors:
        print(f"ERROR {e}")
    atoms = all_atoms(plan)
    print(f"{len(plan.get('tasks', {}))} tasks, {len(atoms)} atoms, {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


def cmd_prompt(args):
    plan = load_plan(args.plan)
    atoms = all_atoms(plan)
    if args.atom not in atoms:
        print(f"unknown atom {args.atom}")
        return 1
    print(render(plan, args.atom, atoms[args.atom][1]))
    return 0


def cmd_next(args):
    plan = load_plan(args.plan)
    atoms = all_atoms(plan)
    state = load_state(state_path(args.plan, args.state))
    done = set(state["done"])
    for aid in ordered_ids(plan):
        tid, atom = atoms[aid]
        if args.task and tid != args.task:
            continue
        if aid in done:
            continue
        if dependencies(plan, atoms, atom) <= done:
            print(render(plan, aid, atom))
            return 0
    print("TASK CLOSED" if all(a in done for a in ordered_ids(plan)) else "WAIT: no atom is free")
    return 0


def changed_paths():
    out = subprocess.run(["git", "status", "--porcelain", "--untracked-files=all"],
                         cwd=ROOT, capture_output=True, text=True)
    paths = []
    for line in out.stdout.splitlines():
        p = line[3:].strip()
        if " -> " in p:
            p = p.split(" -> ", 1)[1]
        paths.append(p)
    return paths


def cmd_gate(args):
    plan = load_plan(args.plan)
    atoms = all_atoms(plan)
    if args.atom not in atoms:
        print(f"unknown atom {args.atom}")
        return 1
    tid, atom = atoms[args.atom]
    path = state_path(args.plan, args.state)
    state = load_state(path)
    done = set(state["done"])
    open_deps = sorted(dependencies(plan, atoms, atom) - done)
    if open_deps:
        print(f"REFUSE {args.atom}: waits for {', '.join(open_deps)}")
        return 1
    if not args.no_tree_check:
        files = plan["tasks"][tid].get("files", [])
        stray = [p for p in changed_paths() if not any(covers(f, p) for f in files)]
        if stray:
            print(f"FAIL {args.atom}: changed files outside the task: {', '.join(stray)}")
            return 1
    if not args.run:
        print(f"PROOF NOT RUN. Run it, then rerun with --run:\n  {atom['proof']['cmd']}")
        return 2
    proc = subprocess.run(atom["proof"]["cmd"], shell=True, cwd=ROOT,
                          capture_output=True, text=True, timeout=900)
    output = proc.stdout + proc.stderr
    tail = "\n".join(output.splitlines()[-12:])
    if proc.returncode != 0 or atom["proof"]["success"] not in output:
        print(f"FAIL {args.atom}: proof did not succeed\n{tail}")
        return 1
    state["done"] = sorted(done | {args.atom})
    save_state(path, state)
    print(f"PASS {args.atom}\n{tail}")
    return 0


def cmd_status(args):
    plan = load_plan(args.plan)
    state = load_state(state_path(args.plan, args.state))
    done = set(state["done"])
    for aid in ordered_ids(plan):
        print(f"{'done   ' if aid in done else 'pending'} {aid}")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check and run an atomic plan.")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("check")
    p.add_argument("plan")
    p = sub.add_parser("prompt")
    p.add_argument("plan")
    p.add_argument("atom")
    p = sub.add_parser("next")
    p.add_argument("plan")
    p.add_argument("--task")
    p.add_argument("--state")
    p = sub.add_parser("gate")
    p.add_argument("plan")
    p.add_argument("atom")
    p.add_argument("--run", action="store_true")
    p.add_argument("--no-tree-check", action="store_true")
    p.add_argument("--state")
    p = sub.add_parser("status")
    p.add_argument("plan")
    p.add_argument("--state")
    args = parser.parse_args(argv)
    handlers = {"check": cmd_check, "prompt": cmd_prompt, "next": cmd_next,
                "gate": cmd_gate, "status": cmd_status}
    return handlers[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
