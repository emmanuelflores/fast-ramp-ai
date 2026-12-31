"""Local workflow tests using fictional data and scripted stand-ins only."""
import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import fastramp as f

CLAIM = """STRUCTURED CLAIM
Status: case-supported
Claim: Synthetic losses increased.
Basis: The two case periods list 700 and 850 losses.
Next check: Investigate reasons before recommending spend."""
GAP = """STRUCTURED GAP
Type: evidence
Gap: Retention reasons are unknown.
Decision impact: Affects acquisition versus retention priority.
Next step: Inspect an appropriately segmented fictional cohort."""
DECISION = """STRUCTURED DECISION
Recommendation: Investigate retention before committing spend.
Basis: Synthetic losses rose; no causal evidence supplied.
Alternative: Acquisition weakness.
Unknown: Causes of the losses.
Ready now: Request an analysis.
Premature: Increase the budget.
Next test: Compare churn reasons and cohort patterns.
Approval: Budget owner for any spending."""

class V02Tests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.a = f.start(self.base / "a", "onboarding")

    def ready(self, path):
        f.record(path, "learner", "practice", "Scripted practice, not a human result.")
        f.record(path, "learner", "decision", DECISION)

    def test_structured_same_log_and_proposed_labels(self):
        for kind, text in (("claim", CLAIM), ("gap", GAP), ("decision", DECISION)):
            f.record(self.a, "learner", kind, text)
        state = f.load(self.a)
        self.assertEqual(len(state["entries"]), 3)
        self.assertEqual(f.structured("claim", state["entries"][0]["text"])["Status"], "case-supported")
        self.assertEqual(f.structured("gap", state["entries"][1]["text"])["Type"], "evidence")
        self.assertIn("Ready now: Request an analysis.", f.guide(state))
        self.assertIn("proposed claim statuses", f.independent_review(state))
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(f.main(["status", str(self.a)]), 0)
        self.assertIn("claim (learner-proposed)", output.getvalue())
        self.assertIn("gap (learner-proposed)", output.getvalue())
        self.assertIn("Premature: Increase the budget.", output.getvalue())
        self.assertNotIn("verified claim", output.getvalue())

    def test_invalid_structured_records_leave_state_unchanged(self):
        invalid = (
            ("claim", "unstructured claim"),
            ("claim", CLAIM.replace("case-supported", "confirmed by AI")),
            ("claim", CLAIM + "\nStatus: assumed"),
            ("claim", CLAIM.replace("Basis:", "Proof:")),
            ("gap", GAP.replace("Type: evidence", "Type: irrelevant")),
            ("decision", DECISION.replace("Approval: Budget owner for any spending.", "")),
        )
        for kind, text in invalid:
            with self.subTest(kind=kind, text=text), self.assertRaises(f.UserError):
                f.record(self.a, "learner", kind, text)
        self.assertEqual(f.load(self.a)["revision"], 0)

    def test_free_text_gap_and_decision_remain_valid(self):
        f.record(self.a, "learner", "gap", "Need new data.")
        f.record(self.a, "learner", "decision", "Investigate only.")
        self.assertEqual([e["text"] for e in f.load(self.a)["entries"]],
                         ["Need new data.", "Investigate only."])

    def test_legacy_session_read_only_then_write_upgrade(self):
        file = self.a / "session.json"
        legacy = f.load(self.a)
        legacy["version"] = "0.1"
        legacy["entries"] = [{"role": "learner", "kind": "gap", "text": "Old fictional gap."}]
        legacy["revision"] = 1
        file.write_text(json.dumps(legacy))
        original = file.read_bytes()
        self.assertIn("Old fictional gap.", f.guide(f.load(self.a)))
        self.assertEqual(file.read_bytes(), original)
        f.record(self.a, "learner", "claim", CLAIM)
        new = f.load(self.a)
        self.assertEqual(new["version"], f.VERSION)
        self.assertEqual(new["entries"][0], legacy["entries"][0])
        self.assertEqual(new["revision"], 2)

    def test_assessment_prerequisite_and_single_attempt(self):
        self.assertRaises(f.UserError, f.open_assessment, self.a)
        self.assertRaises(f.UserError, f.record, self.a, "learner", "transfer", "Not opened.")
        self.ready(self.a)
        self.assertNotIn("fitness membership business", f.guide(f.load(self.a)))
        self.assertNotIn("fitness membership business", f.independent_review(f.load(self.a)))
        before = f.load(self.a)["revision"]
        question = f.open_assessment(self.a)
        self.assertIn("fitness membership business", question)
        self.assertEqual(f.load(self.a)["revision"], before + 1)
        self.assertEqual(f.open_assessment(self.a), question)
        self.assertEqual(f.load(self.a)["revision"], before + 1)
        f.record(self.a, "learner", "transfer", "Scripted independent-response marker.")
        self.assertEqual(f.assessment_state(f.load(self.a)), "submitted")
        self.assertRaises(f.UserError, f.open_assessment, self.a)
        self.assertRaises(f.UserError, f.record, self.a, "learner", "transfer", "Second attempt.")
        state = f.load(self.a)
        review = f.independent_review(state)
        self.assertIn(question.splitlines()[0], review)
        self.assertIn("Scripted independent-response marker.", review)
        self.assertIn("do not assume unaided completion was independently verified", review)
        self.assertNotIn("Scripted independent-response marker.", f.conventional(state))
        self.assertNotIn("fitness membership business", f.conventional(state))

    def test_pending_assessment_blocks_coach_and_recording(self):
        self.ready(self.a)
        f.open_assessment(self.a)
        state = f.load(self.a)
        for fn in (f.guide, f.independent_review, f.conventional):
            self.assertRaises(f.UserError, fn, state)
        self.assertRaises(f.UserError, f.record, self.a, "assistant", "reply", "Hint.")
        self.assertRaises(f.UserError, f.record, self.a, "learner", "answer", "Ask for help.")
        with patch.object(f, "claude_response") as model, contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(f.main(["coach", str(self.a), "--claude", "--send-synthetic"]), 2)
            self.assertEqual(f.main(["run", str(self.a), "--claude", "--send-synthetic"]), 2)
            model.assert_not_called()
        self.assertEqual(f.load(self.a), state)

    def test_transfer_scenarios_distinct_and_isolated(self):
        questions = {}
        for case in f.CASES:
            p = f.start(self.base / case, case)
            self.ready(p)
            questions[case] = f.open_assessment(p)
            f.record(p, "learner", "transfer", "Unique answer " + case)
            review = f.independent_review(f.load(p))
            self.assertIn("Unique answer " + case, review)
            for other in f.CASES:
                if other != case:
                    self.assertNotIn("Unique answer " + other, review)
        self.assertEqual(len(set(questions.values())), 3)

    def test_altered_assessment_snapshot_rejected(self):
        self.ready(self.a)
        f.open_assessment(self.a)
        file = self.a / "session.json"
        state = json.loads(file.read_text())
        state["entries"][-1]["text"] = "Unapproved alternate assessment."
        file.write_text(json.dumps(state))
        self.assertRaises(f.UserError, f.load, self.a)

    def test_pending_entries_cannot_be_injected(self):
        self.ready(self.a)
        f.open_assessment(self.a)
        file = self.a / "session.json"
        state = json.loads(file.read_text())
        state["entries"].append({"role": "assistant", "kind": "reply", "text": "Injected hint."})
        state["revision"] += 1
        file.write_text(json.dumps(state))
        self.assertRaises(f.UserError, f.load, self.a)

    def test_transfer_reserves_two_slots(self):
        self.ready(self.a)
        for i in range(f.MAX_ENTRIES - 3):
            f.record(self.a, "learner", "answer", "Test extra entry.")
        self.assertEqual(len(f.load(self.a)["entries"]), f.MAX_ENTRIES - 1)
        self.assertRaises(f.UserError, f.open_assessment, self.a)
        self.assertEqual(f.assessment_state(f.load(self.a)), "not started")

    def test_transfer_fixture_calculations(self):
        self.assertEqual(330 - 210, 120)
        self.assertEqual(370 - 330, 40)
        self.assertEqual(6000 * .30 * (6 - 3) / 60, 90)
        self.assertEqual(6000 * .30 * .5 * (6 - 3) / 60, 45)

if __name__ == "__main__":
    unittest.main()
