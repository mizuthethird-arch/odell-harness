#!/usr/bin/env python3
"""graph.py — memoryless retrieval tooling for the company graph.

stdlib only (RULES.md rule 5). Protocol: graph/README.md.

Commands:
  search <term>          grep ids, routing lines, signatures and entry text
  get <id>               print the index entry + detail location for an id
  bundle "<terms>" [-n N]  routing-only context bundle for a brief (default 40 lines)
  miss <term> <id|gap> [note]  append to misses.log (routing-gap tracking)
  lint                   index/detail consistency + caps + miss-gap report
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
GRAPH = ROOT / "graph"
INDEX = GRAPH / "index.md"
MISSES = GRAPH / "misses.log"

INDEX_LINE_CAP = 200
DETAIL_LINE_CAP = 300
ROLE_LINE_CAP = 100
ID_RE = re.compile(r"\b([SKRD]-[A-Za-z0-9_]+-\d+|[SRDK]-\d+)\b")


def _rows():
    """Yield (lineno, id, raw) for every routing table row in index.md."""
    if not INDEX.exists():
        return
    for lineno, line in enumerate(INDEX.read_text().splitlines(), 1):
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 4 or cells[0] in ("id", "") or set(cells[0]) <= {"-", ":"}:
            continue
        yield lineno, cells[0], line


def _detail_files():
    for sub in ("skills", "knowledge", "agents"):
        d = GRAPH / sub
        if d.is_dir():
            yield from sorted(p for p in d.glob("*.md") if p.name != "README.md")
    dec = GRAPH / "decisions.md"
    if dec.exists():
        yield dec


def cmd_search(term):
    term_l = term.lower()
    hits = 0
    for path in [INDEX, *sorted(GRAPH.rglob("*.md")), MISSES]:
        if not path.exists() or path.name == "README.md":
            continue
        for lineno, line in enumerate(path.read_text().splitlines(), 1):
            if term_l in line.lower():
                rel = path.relative_to(ROOT)
                print(f"{rel}:{lineno}: {line.strip()[:160]}")
                hits += 1
    if not hits:
        print(f"no match for {term!r} — derive it, then write it back and log a miss")
    return 0 if hits else 1


def cmd_get(id_):
    found = False
    for lineno, row_id, line in _rows():
        if row_id.lower() == id_.lower():
            print(f"index.md:{lineno}: {line.strip()}")
            found = True
    for path in _detail_files():
        text = path.read_text()
        for m in re.finditer(rf"^##+\s*{re.escape(id_)}\b.*$", text, re.M):
            start = text.count("\n", 0, m.start())
            block = text[m.start():].split("\n\n", 1)[0]
            print(f"{path.relative_to(ROOT)} (line {start + 1}):\n{block}")
            found = True
    if not found:
        print(f"{id_} not found in index or details")
    return 0 if found else 1


def _score(line, terms):
    low = line.lower()
    return sum(1 for t in terms if t and t.lower() in low)


def cmd_bundle(terms, budget):
    terms = [t for t in terms if t]
    if not terms:
        print('usage: bundle "<task keywords>" [-n N]', file=sys.stderr)
        return 2
    scored = []
    for lineno, row_id, line in _rows():
        s = _score(line, terms)
        if s > 0:
            scored.append((s, lineno, row_id, line))
    scored.sort(key=lambda x: (-x[0], x[1]))
    used, printed = 0, 0
    print("# bundle (routing only — fetch the details yourself)")
    for s, lineno, row_id, line in scored:
        if used + 1 > budget:
            print(f"# … {len(scored) - printed} more matches over budget; narrow the task or raise -n")
            break
        print(line)
        used += 1
        printed += 1
    if not printed:
        print("# no indexed match — the task needs knowledge the graph does not have yet")
    return 0


def cmd_miss(term, target, note):
    import datetime
    date = datetime.date.today().isoformat()
    MISSES.parent.mkdir(parents=True, exist_ok=True)
    with MISSES.open("a") as f:
        f.write(f"{date}\t{term}\t{target}\t{note}\n")
    print(f"logged miss: {term!r} -> {target}")
    return 0


def cmd_lint():
    problems = 0
    text = INDEX.read_text() if INDEX.exists() else ""
    lines = text.splitlines()
    if len(lines) > INDEX_LINE_CAP:
        print(f"FAIL index.md: {len(lines)} lines > cap {INDEX_LINE_CAP}")
        problems += 1

    ids_seen = {}
    for lineno, row_id, line in _rows():
        if row_id in ids_seen:
            print(f"FAIL duplicate id {row_id} (index.md:{ids_seen[row_id]} and :{lineno})")
            problems += 1
        ids_seen[row_id] = lineno
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        fetch = cells[3] if len(cells) >= 4 else ""
        target = fetch.split("§")[0].strip()
        if target and target not in ("-", ""):
            p = ROOT / target
            if not p.exists():
                print(f"FAIL {row_id}: fetch target missing: {target}")
                problems += 1
            elif "§" in fetch:
                section = fetch.split("§", 1)[1].strip()
                if section.lower() not in p.read_text().lower():
                    print(f"FAIL {row_id}: section {section!r} not found in {target}")
                    problems += 1

    indexed_ids = set(ids_seen)
    for path in _detail_files():
        n = len(path.read_text().splitlines())
        cap = ROLE_LINE_CAP if path.parent.name == "agents" else DETAIL_LINE_CAP
        if n > cap:
            print(f"FAIL {path.relative_to(ROOT)}: {n} lines > cap {cap}")
            problems += 1
        for m in ID_RE.finditer(path.read_text()):
            if m.group(1) not in indexed_ids and not m.group(1).endswith(("README",)):
                print(f"WARN {path.relative_to(ROOT)}: id {m.group(1)} not in index.md")

    if MISSES.exists():
        gaps = [l for l in MISSES.read_text().splitlines() if l.strip()]
        gap_count = sum(1 for l in gaps if "\tgap\t" in l)
        if gaps:
            print(f"INFO misses.log: {len(gaps)} misses, {gap_count} gaps (routing lines to fix)")
    print("lint OK" if problems == 0 else f"lint: {problems} problem(s)")
    return 0 if problems == 0 else 1


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    cmd, rest = argv[1], argv[2:]
    if cmd == "search" and rest:
        return cmd_search(" ".join(rest))
    if cmd == "get" and rest:
        return cmd_get(rest[0])
    if cmd == "bundle" and rest:
        budget = 40
        args = rest
        if "-n" in args:
            i = args.index("-n")
            try:
                budget = int(args[i + 1])
                args = args[:i] + args[i + 2:]
            except (IndexError, ValueError):
                pass
        return cmd_bundle(args, budget)
    if cmd == "miss" and len(rest) >= 2:
        return cmd_miss(rest[0], rest[1], " ".join(rest[2:]))
    if cmd == "lint":
        return cmd_lint()
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))