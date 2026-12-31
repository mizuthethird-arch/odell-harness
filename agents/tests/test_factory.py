"""Tests for agents/tools/factory.py gate, id and prune safety (audit C1, C2, C3, C6, C7).

Run: python3 -m unittest discover -s agents/tests/factory -v
Each test builds a throwaway repo layout under a temp dir and points the
module's path constants at it, so the real agents/factory/ directory is never touched.
"""
import importlib.util
import io
import json
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
_spec = importlib.util.spec_from_file_location("factory_tool", REPO / "agents" / "tools" / "factory.py")
factory = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(factory)


class FactoryTestCase(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        root = self.tmp
        fdir = root / "factory"
        self.saved = {k: getattr(factory, k) for k in ("ROOT", "FACTORY", "BACKLOG", "TASKS", "RUNS", "DONE")}
        factory.ROOT = root
        factory.FACTORY = fdir
        factory.BACKLOG = fdir / "backlog.md"
        factory.TASKS = fdir / "tasks"
        factory.RUNS = fdir / "runs"
        factory.DONE = fdir / "DONE.md"
        factory.TASKS.mkdir(parents=True)
        factory.RUNS.mkdir(parents=True)
        factory.BACKLOG.write_text("| id | title | deps | started | status |\n|---|---|---|---|---|\n")
        factory.DONE.write_text("# DONE\n")

    def tearDown(self):
        for k, v in self.saved.items():
            setattr(factory, k, v)
        shutil.rmtree(self.tmp, ignore_errors=True)

    def run_cmd(self, fn, *args):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = fn(*args)
        return rc, buf.getvalue()

    def make_run(self, tid="t-001"):
        rc, _ = self.run_cmd(factory.cmd_new, tid, "a task")
        self.assertEqual(rc, 0)
        spec = factory.TASKS / f"{tid}.md"
        text = spec.read_text()
        text = text.replace("- Goal: \n", "- Goal: do thing\n")
        text = text.replace("- Pass check: \n", "- Pass check: test passes\n")
        text = text.replace("- Scope boundary: \n", "- Scope boundary: tools only\n")
        text = text.replace("- project: \n", "- project: none\n")
        text = text.replace("- task-type: code\n", "- task-type: code\n")
        spec.write_text(text)
        return tid

    def phase(self, tid):
        return json.loads(factory._state_path(tid).read_text())["phase"]


class SpecDrivenTests(FactoryTestCase):
    """The tool reads phases and checks from agents/factory/pipeline.spec.json."""

    def test_phases_come_from_spec_including_security(self):
        self.assertEqual(factory.PHASES, [st["id"] for st in factory.STEPS])
        self.assertLess(factory.PHASES.index("audit"), factory.PHASES.index("security"))
        self.assertLess(factory.PHASES.index("security"), factory.PHASES.index("review-merge"))

    def test_security_gate_needs_pass_verdict(self):
        tid = self.make_run()
        state = json.loads(factory._state_path(tid).read_text())
        state["phase"] = "security"
        factory._save_state(tid, state)
        run = factory.RUNS / tid
        run.mkdir(exist_ok=True)
        (run / "security.md").write_text("verdict: FAIL\n")
        self.assertEqual(self.run_cmd(factory.cmd_gate, tid, "security")[0], 1)
        (run / "security.md").write_text("verdict: PASS\n")
        self.assertEqual(self.run_cmd(factory.cmd_gate, tid, "security")[0], 0)
        self.assertEqual(self.phase(tid), "review-merge")

    def test_spec_gate_needs_project_and_task_type(self):
        rc, _ = self.run_cmd(factory.cmd_new, "t-020", "no project yet")
        self.assertEqual(rc, 0)
        spec = factory.TASKS / "t-020.md"
        text = spec.read_text().replace("- Goal: \n", "- Goal: g\n").replace(
            "- Pass check: \n", "- Pass check: p\n").replace("- Scope boundary: \n", "- Scope boundary: s\n")
        spec.write_text(text.replace("- project: \n", "- project: \n"))
        rc, out = self.run_cmd(factory.cmd_gate, "t-020", "spec")
        self.assertEqual(rc, 1, out)
        self.assertIn("project is empty", out)

    def test_non_code_task_type_refused_until_enforced(self):
        tid = self.make_run("t-021")
        spec = factory.TASKS / f"{tid}.md"
        spec.write_text(spec.read_text().replace("- task-type: code", "- task-type: non-code"))
        rc, out = self.run_cmd(factory.cmd_gate, tid, "spec")
        self.assertEqual(rc, 1, out)
        self.assertIn("non-code", out)


class GateOrderTests(FactoryTestCase):
    """C1: gate must act only on the current phase; no skipping or rewinding."""

    def test_gate_refuses_future_phase(self):
        tid = self.make_run()
        rc, out = self.run_cmd(factory.cmd_gate, tid, "build")
        self.assertEqual(rc, 1, out)
        self.assertEqual(self.phase(tid), "spec")

    def test_gate_refuses_repeat_of_passed_phase(self):
        tid = self.make_run()
        self.assertEqual(self.run_cmd(factory.cmd_gate, tid, "spec")[0], 0)
        self.assertEqual(self.phase(tid), "research")
        rc, out = self.run_cmd(factory.cmd_gate, tid, "spec")
        self.assertEqual(rc, 1, out)
        self.assertEqual(self.phase(tid), "research")
        self.assertEqual(json.loads(factory._state_path(tid).read_text())["rounds"].get("spec"), 1)

    def test_flags_cannot_jump_phases(self):
        tid = self.make_run()
        self.run_cmd(factory.cmd_flag, tid, "tests_green", "true")
        self.run_cmd(factory.cmd_flag, tid, "merged", "true")
        self.run_cmd(factory.cmd_flag, tid, "distilled", "true")
        self.assertEqual(self.run_cmd(factory.cmd_gate, tid, "build")[0], 1)
        self.assertEqual(self.phase(tid), "spec")


class ArtifactAndFlagTests(FactoryTestCase):
    """C3 and C6: audit needs a PASS verdict; judgement flags must be exact booleans."""

    def at_phase(self, tid, phase):
        state = json.loads(factory._state_path(tid).read_text())
        state["phase"] = phase
        factory._save_state(tid, state)

    def test_audit_with_fail_verdict_blocks(self):
        tid = self.make_run()
        self.at_phase(tid, "audit")
        run = factory.RUNS / tid
        run.mkdir(exist_ok=True)
        (run / "audit.md").write_text("verdict: FAIL\n- critical: 2 findings\n")
        rc, out = self.run_cmd(factory.cmd_gate, tid, "audit")
        self.assertEqual(rc, 1, out)
        self.assertEqual(self.phase(tid), "audit")

    def test_audit_with_pass_verdict_passes(self):
        tid = self.make_run()
        self.at_phase(tid, "audit")
        run = factory.RUNS / tid
        run.mkdir(exist_ok=True)
        (run / "audit.md").write_text("verdict: PASS\n")
        rc, out = self.run_cmd(factory.cmd_gate, tid, "audit")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.phase(tid), "security")

    def test_audit_without_verdict_blocks(self):
        tid = self.make_run()
        self.at_phase(tid, "audit")
        run = factory.RUNS / tid
        run.mkdir(exist_ok=True)
        (run / "audit.md").write_text("looks fine to me\n")
        self.assertEqual(self.run_cmd(factory.cmd_gate, tid, "audit")[0], 1)

    def test_flag_stores_only_strict_booleans(self):
        tid = self.make_run()
        rc, _ = self.run_cmd(factory.cmd_flag, tid, "tests_green", "yes")
        self.assertEqual(rc, 1)
        rc, _ = self.run_cmd(factory.cmd_flag, tid, "tests_green", "true")
        self.assertEqual(rc, 0)
        state = json.loads(factory._state_path(tid).read_text())
        self.assertIs(state["flags"]["tests_green"], True)

    def test_flag_rejects_unknown_key(self):
        tid = self.make_run()
        rc, _ = self.run_cmd(factory.cmd_flag, tid, "whatever", "true")
        self.assertEqual(rc, 1)
        state = json.loads(factory._state_path(tid).read_text())
        self.assertNotIn("whatever", state.get("flags", {}))

    def test_hand_edited_string_flag_does_not_pass(self):
        tid = self.make_run()
        self.at_phase(tid, "build")
        state = json.loads(factory._state_path(tid).read_text())
        state["flags"] = {"tests_green": "false"}
        factory._save_state(tid, state)
        self.assertEqual(self.run_cmd(factory.cmd_gate, tid, "build")[0], 1)


class IdAndPruneSafetyTests(FactoryTestCase):
    """C2: ids are validated; prune only deletes inside RUNS and writes records first."""

    def test_new_rejects_traversal_id(self):
        rc, _ = self.run_cmd(factory.cmd_new, "../evil", "x")
        self.assertEqual(rc, 1)
        self.assertFalse((factory.FACTORY / "evil.md").exists())
        self.assertFalse((factory.TASKS.parent / "evil.md").exists())

    def test_new_rejects_absolute_and_odd_ids(self):
        for bad in ("/tmp/x", "t-1", "T-001", "t-001/../x"):
            rc, _ = self.run_cmd(factory.cmd_new, bad, "x")
            self.assertEqual(rc, 1, bad)

    def test_prune_refuses_path_outside_runs(self):
        outside = self.tmp / "outside"
        outside.mkdir()
        (outside / "keep.txt").write_text("precious")
        rc, _ = self.run_cmd(factory.cmd_prune, "../../outside")
        self.assertEqual(rc, 1)
        self.assertTrue((outside / "keep.txt").exists())

    def test_prune_writes_records_before_delete(self):
        tid = self.make_run()
        state = json.loads(factory._state_path(tid).read_text())
        state["phase"] = "complete"
        factory._save_state(tid, state)
        rc, out = self.run_cmd(factory.cmd_prune, tid)
        self.assertEqual(rc, 0, out)
        self.assertFalse((factory.RUNS / tid).exists())
        self.assertIn(f"| {tid} |", factory.BACKLOG.read_text())
        self.assertIn("done", [l for l in factory.BACKLOG.read_text().splitlines() if tid in l][0])


class StateIntegrityTests(FactoryTestCase):
    """C7: corrupt state must not crash status; writes must be atomic."""

    def test_status_survives_truncated_state(self):
        tid = self.make_run()
        factory._state_path(tid).write_text('{"phase": "sp')
        rc, out = self.run_cmd(factory.cmd_status, tid)
        self.assertEqual(rc, 1)
        self.assertIn("corrupt", out.lower())

    def test_save_state_leaves_no_temp_files(self):
        tid = self.make_run()
        leftovers = [p for p in factory._state_path(tid).parent.iterdir() if p.name != "state.json"]
        self.assertEqual(leftovers, [])


if __name__ == "__main__":
    unittest.main()
