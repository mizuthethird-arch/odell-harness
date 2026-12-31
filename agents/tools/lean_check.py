#!/usr/bin/env python3
"""lean_check.py — machine check for Lean proofs in temp-data/lean/.

stdlib only (RULES.md rule 5). Role: agents/lean-prover/AGENT.md.

Usage: python3 agents/tools/lean_check.py [<dir>]   (default: temp-data/lean)

Checks, in order:
  1. Every *.lean file is free of `sorry` and `admit` (comments ignored).
  2. Every *.lean file compiles with the `lean` binary (exit 0).
  3. The summary document (*.md in the same folder) uses only the agreed
     status labels, and PROVEN-MACHINE appears only when all files passed.

Exit 0 = clean (or nothing to check). Exit 1 = any failure. A missing
toolchain with proofs present is a failure, never a silent pass.
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
DEFAULT_DIR = ROOT / "temp-data" / "lean"

LABELS = ("PROVEN-PAPER", "PROVEN-MACHINE", "REFUTED", "OPEN")
LABEL_RE = re.compile(r"\b(PROVEN-[A-Z]+|PAPER-VERIFIED|MACHINE-CHECKED|REFUTED|OPEN)\b")
FORBIDDEN_RE = re.compile(r"\b(sorry|admit)\b")
TIMEOUT_S = 600


def _rel(path):
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def strip_comments(text):
    text = re.sub(r"/-.*?-/", " ", text, flags=re.DOTALL)
    return re.sub(r"--[^\n]*", " ", text)


def check_forbidden(path):
    """Return a failure message if the file uses sorry/admit, else None."""
    hits = sorted(set(FORBIDDEN_RE.findall(strip_comments(path.read_text(errors="replace")))))
    if hits:
        return f"{path.name}: uses {', '.join(hits)} (proofs must be complete)"
    return None


def check_compiles(path, lean_bin):
    """Return a failure message if `lean` rejects the file, else None."""
    try:
        proc = subprocess.run([lean_bin, path.name], cwd=path.parent,
                              capture_output=True, text=True, timeout=TIMEOUT_S)
    except subprocess.TimeoutExpired:
        return f"{path.name}: lean timed out after {TIMEOUT_S}s"
    if proc.returncode != 0:
        detail = (proc.stdout + proc.stderr).strip().splitlines()[:3]
        return f"{path.name}: does not compile (exit {proc.returncode}): " + " | ".join(detail)
    return None


def check_summary(path, machine_ok):
    """Return failure messages for the status document, if any."""
    failures = []
    text = path.read_text(errors="replace")
    labels_used = set(LABEL_RE.findall(text))
    unknown = [l for l in labels_used if l not in LABELS]
    if unknown:
        failures.append(f"{path.name}: labels {sorted(unknown)} are not in {', '.join(LABELS)}")
    if "PROVEN-MACHINE" in labels_used and not machine_ok:
        failures.append(f"{path.name}: PROVEN-MACHINE claimed but not every .lean file compiled")
    return failures


def run(folder=DEFAULT_DIR, lean_bin=None):
    """Return (ok, messages). Pure enough to test with a stub lean_bin."""
    if not folder.exists():
        return True, [f"no {_rel(folder)}: nothing to check"]
    lean_files = sorted(folder.glob("*.lean"))
    summaries = sorted(folder.glob("*.md"))
    if not lean_files and not summaries:
        return True, [f"{_rel(folder)} has no proofs: nothing to check"]

    messages, failures = [], []
    if lean_files and lean_bin is None:
        lean_bin = shutil.which("lean")
        if lean_bin is None:
            return False, ["lean toolchain not on PATH but proofs exist; install via elan (needs Mizu's yes)"]

    machine_ok = bool(lean_files)
    for path in lean_files:
        msg = check_forbidden(path)
        if msg is None:
            msg = check_compiles(path, lean_bin)
        if msg:
            failures.append(msg)
            machine_ok = False
        else:
            messages.append(f"PASS {path.name}")
    for path in summaries:
        failures.extend(check_summary(path, machine_ok))
    if failures:
        return False, messages + [f"FAIL {m}" for m in failures]
    return True, messages + ["lean check OK"]


def main(argv):
    folder = Path(argv[1]) if len(argv) > 1 else DEFAULT_DIR
    ok, messages = run(folder)
    for m in messages:
        print(m)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
