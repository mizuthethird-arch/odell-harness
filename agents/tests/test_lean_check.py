"""Tests for agents/tools/lean_check.py. Stub `lean` binary, no toolchain needed.

Run: python3 -m unittest discover -s agents/tests -v
"""
import importlib.util
import os
import shutil
import stat
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
_spec = importlib.util.spec_from_file_location("lean_check", REPO / "agents" / "tools" / "lean_check.py")
lean_check = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(lean_check)


def make_stub(dir_path, exit_code):
    """A fake `lean` that exits with exit_code and prints one line."""
    stub = dir_path / "lean_stub"
    stub.write_text(f"#!/bin/sh\necho stub-output\nexit {exit_code}\n")
    stub.chmod(stub.stat().st_mode | stat.S_IEXEC)
    return str(stub)


class LeanCheckTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.folder = self.tmp / "lean"
        self.folder.mkdir()

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_empty_folder_is_clean(self):
        ok, msgs = lean_check.run(self.folder, lean_bin="unused")
        self.assertTrue(ok)

    def test_sorry_fails_even_if_compiler_accepts(self):
        (self.folder / "a.lean").write_text("theorem t : 1 = 1 := sorry\n")
        ok, msgs = lean_check.run(self.folder, lean_bin=make_stub(self.tmp, 0))
        self.assertFalse(ok)
        self.assertTrue(any("sorry" in m for m in msgs))

    def test_sorry_in_comment_is_ignored(self):
        (self.folder / "a.lean").write_text("-- no sorry here\n/- admit sorry -/\ntheorem t : 1 = 1 := rfl\n")
        ok, _ = lean_check.run(self.folder, lean_bin=make_stub(self.tmp, 0))
        self.assertTrue(ok)

    def test_compile_failure_fails(self):
        (self.folder / "a.lean").write_text("theorem t : 1 = 2 := rfl\n")
        ok, msgs = lean_check.run(self.folder, lean_bin=make_stub(self.tmp, 1))
        self.assertFalse(ok)
        self.assertTrue(any("does not compile" in m for m in msgs))

    def test_compile_success_passes(self):
        (self.folder / "a.lean").write_text("theorem t : 1 = 1 := rfl\n")
        ok, msgs = lean_check.run(self.folder, lean_bin=make_stub(self.tmp, 0))
        self.assertTrue(ok, msgs)
        self.assertIn("PASS a.lean", msgs)

    def test_unknown_label_fails(self):
        (self.folder / "a.lean").write_text("theorem t : 1 = 1 := rfl\n")
        (self.folder / "00-summary.md").write_text("- t: PROVEN-MAYBE\n")
        ok, msgs = lean_check.run(self.folder, lean_bin=make_stub(self.tmp, 0))
        self.assertFalse(ok)

    def test_proven_machine_requires_all_files_compile(self):
        (self.folder / "a.lean").write_text("theorem t : 1 = 2 := rfl\n")
        (self.folder / "00-summary.md").write_text("- t: PROVEN-MACHINE\n")
        ok, msgs = lean_check.run(self.folder, lean_bin=make_stub(self.tmp, 1))
        self.assertFalse(ok)
        self.assertTrue(any("PROVEN-MACHINE claimed" in m for m in msgs))

    def test_proven_paper_allowed_without_toolchain_check_passing(self):
        (self.folder / "00-summary.md").write_text("- t: PROVEN-PAPER\n- u: OPEN\n")
        ok, msgs = lean_check.run(self.folder, lean_bin=make_stub(self.tmp, 1))
        self.assertTrue(ok, msgs)

    def test_missing_toolchain_with_proofs_fails(self):
        (self.folder / "a.lean").write_text("theorem t : 1 = 1 := rfl\n")
        saved = os.environ.get("PATH")
        os.environ["PATH"] = str(self.tmp)
        try:
            ok, msgs = lean_check.run(self.folder)
        finally:
            os.environ["PATH"] = saved
        self.assertFalse(ok)
        self.assertTrue(any("toolchain" in m for m in msgs))

    @unittest.skipUnless(shutil.which("lean"), "real lean toolchain not installed")
    def test_real_lean_accepts_and_rejects(self):
        (self.folder / "good.lean").write_text("theorem two : 2 + 2 = 4 := by decide\n")
        ok, msgs = lean_check.run(self.folder)
        self.assertTrue(ok, msgs)
        (self.folder / "bad.lean").write_text("theorem bad : 1 = 2 := by decide\n")
        ok, msgs = lean_check.run(self.folder)
        self.assertFalse(ok)


if __name__ == "__main__":
    unittest.main()
