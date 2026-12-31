"""Tests for agents/tools/blueprint.py: the plan checker, the prompt renderer and the gate."""
import copy
import importlib.util
import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
EXAMPLE = ROOT / "agents" / "blueprint" / "example-plan.json"

spec = importlib.util.spec_from_file_location("blueprint", ROOT / "agents" / "tools" / "blueprint.py")
blueprint = importlib.util.module_from_spec(spec)
spec.loader.exec_module(blueprint)


def example():
    return json.loads(EXAMPLE.read_text(encoding="utf-8"))


def atom(plan, aid):
    for task in plan["tasks"].values():
        for a in task["atoms"]:
            if a["id"] == aid:
                return a
    raise KeyError(aid)


class CheckTests(unittest.TestCase):
    def test_example_plan_is_valid(self):
        errors, warnings = blueprint.check(example())
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_cycle_is_refused(self):
        plan = example()
        atom(plan, "A01")["after"] = ["A02"]
        errors, _ = blueprint.check(plan)
        self.assertTrue(any("cycle" in e for e in errors), errors)

    def test_write_outside_task_files_is_refused(self):
        plan = example()
        atom(plan, "A02")["write"] = ["other/x.py"]
        errors, _ = blueprint.check(plan)
        self.assertTrue(any("outside the task files" in e for e in errors), errors)

    def test_vague_word_is_refused(self):
        plan = example()
        atom(plan, "A02")["do"][0] = "Create src/add.py and handle errors properly."
        errors, _ = blueprint.check(plan)
        self.assertTrue(any("vague word 'properly'" in e for e in errors), errors)

    def test_test_turned_green_by_nobody_is_refused(self):
        plan = example()
        atom(plan, "A02")["turnsGreen"] = ["test_add_two_numbers"]
        errors, _ = blueprint.check(plan)
        self.assertTrue(any("'test_add_rejects_text' is turned green by 0" in e for e in errors), errors)

    def test_unknown_green_test_is_refused(self):
        plan = example()
        atom(plan, "A02")["turnsGreen"].append("test_missing")
        errors, _ = blueprint.check(plan)
        self.assertTrue(any("unknown test 'test_missing'" in e for e in errors), errors)

    def test_parallel_atoms_writing_one_file_are_refused(self):
        plan = example()
        extra = copy.deepcopy(atom(plan, "A01"))
        extra["id"] = "A04"
        extra["write"] = ["src/add.py"]
        extra["turnsGreen"] = []
        plan["tasks"]["T001"]["atoms"].append(extra)
        errors, _ = blueprint.check(plan)
        self.assertTrue(any("can run in parallel and both write 'src/add.py'" in e for e in errors), errors)

    def test_unknown_fact_is_refused(self):
        plan = example()
        atom(plan, "A02")["facts"].append("F-NOPE")
        errors, _ = blueprint.check(plan)
        self.assertTrue(any("unknown fact 'F-NOPE'" in e for e in errors), errors)


class PromptTests(unittest.TestCase):
    def test_prompt_has_check_code_at_both_ends_and_nine_parts(self):
        plan = example()
        text = blueprint.render(plan, "A02", atom(plan, "A02"))
        lines = text.splitlines()
        self.assertEqual(lines[0], lines[-1])
        self.assertTrue(lines[0].startswith("CHECK "))
        for label in ("ATOM", "GOAL", "WHY", "READ", "FACTS", "SKILLS", "DO", "WRITE", "INSTEAD", "PROOF", "ANSWER"):
            self.assertIn(label, text)


class GateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.state = Path(self.tmp.name) / "state.json"

    def tearDown(self):
        self.tmp.cleanup()

    def run_cli(self, *argv):
        out = io.StringIO()
        with redirect_stdout(out):
            code = blueprint.main(list(argv))
        return code, out.getvalue()

    def write_plan(self, plan):
        path = Path(self.tmp.name) / "plan.json"
        path.write_text(json.dumps(plan), encoding="utf-8")
        return str(path)

    def test_gate_refuses_when_dependency_is_open(self):
        path = self.write_plan(example())
        code, out = self.run_cli("gate", path, "A02", "--no-tree-check", "--state", str(self.state))
        self.assertEqual(code, 1)
        self.assertIn("waits for A01", out)

    def test_gate_asks_for_the_proof_run_without_run_flag(self):
        path = self.write_plan(example())
        code, out = self.run_cli("gate", path, "A01", "--no-tree-check", "--state", str(self.state))
        self.assertEqual(code, 2)
        self.assertIn("PROOF NOT RUN", out)

    def test_gate_with_passing_proof_marks_done_and_next_moves_on(self):
        plan = example()
        atom(plan, "A01")["proof"] = {"cmd": "echo PROOF-OK", "success": "PROOF-OK"}
        path = self.write_plan(plan)
        code, out = self.run_cli("gate", path, "A01", "--run", "--no-tree-check", "--state", str(self.state))
        self.assertEqual(code, 0, out)
        code, out = self.run_cli("next", path, "--state", str(self.state))
        self.assertIn("ATOM A02", out)


if __name__ == "__main__":
    unittest.main()
