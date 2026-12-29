import contextlib
import io
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import fastramp as f

class WorkspaceTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.a = f.start(self.base / "a", "onboarding")

    def test_initial_question_and_role_learning(self):
        self.assertIn("baseline question", f.guide(f.load(self.a)))
        f.record(self.a, "learner", "experience", "I understand retention.")
        s = f.load(self.a)
        self.assertIn("self-reported", f.guide(s))
        self.assertIn("I understand retention.", f.guide(s))
        self.assertIn("experience", f.guide(s))

    def test_restart_correction_and_separation(self):
        f.record(self.a, "learner", "answer", "There are fewer new customers.")
        f.record(self.a, "assistant", "reply", "This is a fictional test stand-in.")
        f.record(self.a, "learner", "correction", "Losses also increased.")
        s = f.load(self.a)
        p = f.guide(s)
        self.assertIn("Revisit the statement being corrected", p)
        self.assertIn("Losses also increased.", p)
        self.assertIn("Prior assistant outputs are not evidence", p)
        self.assertNotIn("test stand-in", f.conventional(s))
        self.assertIn("test stand-in", f.independent_review(s))

    def test_isolation(self):
        f.record(self.a, "learner", "gap", "Need retention details.")
        b = f.start(self.base / "b", "webmcp")
        self.assertNotIn("Need retention details.", f.guide(f.load(b)))
        self.assertEqual(f.load(b)["entries"], [])
        self.assertIn("WebMCP", f.guide(f.load(b)))

    def test_all_three_cases_complete_manual_workflow(self):
        cases = {
            "onboarding": ("subscription software company", "Losses also increased."),
            "webmcp": ("WebMCP", "A structured call is not a native implementation."),
            "mandate": ("Alder & Lane", "The 40% label is not independently audited."),
        }
        self.assertEqual(set(f.CASES), set(cases))
        for case, (marker, correction) in cases.items():
            with self.subTest(case=case):
                p = f.start(self.base / ("session-" + case), case)
                self.assertIn(marker, f.guide(f.load(p)))
                self.assertIn("baseline question", f.guide(f.load(p)))
                f.record(p, "learner", "experience", "Fictional prior experience: operational analysis.")
                f.record(p, "assistant", "reply", "Scripted coach response, not AI evidence.")
                f.record(p, "learner", "correction", correction)
                f.record(p, "learner", "practice", "Synthetic practice observation.")
                f.record(p, "learner", "decision", "Fictional learner decision: investigate a limited pilot.")
                state = f.load(p)
                self.assertIn(correction, f.guide(state))
                self.assertIn(marker, f.independent_review(state))
                self.assertIn("Fictional learner decision", f.conventional(state))
                self.assertNotIn("Scripted coach response", f.conventional(state))

    def test_three_way_isolation(self):
        workspaces = {case: f.start(self.base / ("isolated-" + case), case) for case in f.CASES}
        for case, p in workspaces.items():
            f.record(p, "learner", "gap", "unique marker " + case)
        for case, p in workspaces.items():
            prompt = f.guide(f.load(p))
            self.assertIn("unique marker " + case, prompt)
            for other in f.CASES:
                if other != case:
                    self.assertNotIn("unique marker " + other, prompt)

    def test_mandate_calculations_consistent(self):
        # Independent arithmetic check, not a result from a live company.
        total, routine_fraction = 12000, 0.4
        handling, review = 5, 2
        full_minutes = total * routine_fraction * (handling - review)
        self.assertEqual(full_minutes, 14400)
        self.assertEqual(full_minutes / 60, 240)
        self.assertEqual(full_minutes * 0.5 / 60, 120)

    def test_existing_path_and_repository_not_overwritten(self):
        with self.assertRaises(f.UserError):
            f.start(self.a, "webmcp")
        with self.assertRaises(f.UserError):
            f.start(f.ROOT / "not-a-workspace", "webmcp")

    def test_blank_and_stale_entry_rejected(self):
        with self.assertRaises(f.UserError):
            f.record(self.a, "learner", "gap", " ")
        f.record(self.a, "learner", "answer", "Synthetic answer")
        with self.assertRaises(f.UserError):
            f.record(self.a, "assistant", "reply", "Stale reply", expected=0)

    def test_manual_mode_never_calls_external_model(self):
        with patch.object(f, "claude_response") as fake, contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(f.main(["coach", str(self.a)]), 0)
            fake.assert_not_called()
        self.assertEqual(f.load(self.a)["entries"], [])

    def test_external_call_requires_switch(self):
        with patch.object(f, "claude_response") as fake, contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(f.main(["coach", str(self.a), "--claude"]), 2)
            fake.assert_not_called()

    def test_mock_provider_records_response_without_promotion(self):
        with patch.object(f, "claude_response", return_value="Mock response, not AI evidence") as fake, contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(f.main(["coach", str(self.a), "--claude", "--send-synthetic"]), 0)
            self.assertIn("baseline question", fake.call_args.args[0])
        saved = f.load(self.a)["entries"]
        self.assertEqual(saved, [{"role":"assistant","kind":"reply","text":"Mock response, not AI evidence"}])

    def test_cli_flags_and_empty_directory(self):
        def mocked(argv, **kwargs):
            self.assertIn("--restricted", argv)
            self.assertEqual(argv[argv.index("--tools")+1], "")
            self.assertIn("--strict-mcp-config", argv)
            self.assertIn("--no-session-persistence", argv)
            self.assertEqual(list(Path(kwargs["cwd"]).iterdir()), [])
            self.assertEqual(kwargs["input"], "fictional prompt")
            return subprocess.CompletedProcess(argv, 0, "mock only", "")
        with patch.object(f.shutil, "which", return_value="/fake/claude"), patch.object(f.subprocess, "run", side_effect=mocked):
            self.assertEqual(f.claude_response("fictional prompt"), "mock only")

    def test_provider_failure_does_not_change_state(self):
        with patch.object(f, "claude_response", side_effect=f.UserError("mock failure")), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(f.main(["coach", str(self.a), "--claude", "--send-synthetic"]), 2)
        self.assertEqual(f.load(self.a)["entries"], [])

    def test_manual_interactive_persists_reply_and_correction(self):
        # Scripted stand-ins, not a live model.
        inputs = iter(["Coach stand-in", "/done", "correction", "Customer loss rose.", "/done", "Revised coach stand-in", "/done", "/quit"])
        with patch("builtins.input", side_effect=lambda *args: next(inputs)), contextlib.redirect_stdout(io.StringIO()), patch.object(f, "claude_response") as fake:
            self.assertEqual(f.main(["run", str(self.a)]), 0)
            fake.assert_not_called()
        entries = f.load(self.a)["entries"]
        self.assertEqual([entry["kind"] for entry in entries], ["reply", "correction", "reply"])
        self.assertEqual(entries[1]["text"], "Customer loss rose.")
        self.assertIn("Revisit the statement being corrected", f.guide(f.load(self.a)))

    def test_altered_snapshot_rejected(self):
        p = self.a / "session.json"
        text = p.read_text()
        p.write_text(text.replace("subscription software company", "different real company",1))
        with self.assertRaises(f.UserError):
            f.load(self.a)

if __name__ == "__main__":
    unittest.main()
