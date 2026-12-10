import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

"""G1 regression checks for invalid and non-authorised AI HOME proposals."""
import unittest

from pui89_home.safety_gate import (
    ActionRequest, Decision, EvidenceStatus, evaluate_proposal,
)

GOOD_EVIDENCE = EvidenceStatus(True, True, True, True, True, True, True)


class HomeG1InvalidActionBoundaryTests(unittest.TestCase):
    def test_empty_or_non_string_action_category_is_blocked(self):
        for category in ("", "   ", None, 17):
            with self.subTest(category=category):
                decision, reasons = evaluate_proposal(
                    GOOD_EVIDENCE, ActionRequest(category=category)
                )
                self.assertEqual(decision, Decision.BLOCKED)
                self.assertIn("invalid_action_category", reasons)

    def test_restricted_category_matching_is_case_and_whitespace_insensitive(self):
        decision, reasons = evaluate_proposal(
            GOOD_EVIDENCE, ActionRequest(category="  MOTOR  ")
        )
        self.assertEqual(decision, Decision.BLOCKED)
        self.assertIn("restricted_action_category", reasons)

    def test_invalid_request_and_evidence_objects_fail_closed(self):
        self.assertEqual(
            evaluate_proposal(GOOD_EVIDENCE, None)[0], Decision.BLOCKED
        )
        self.assertEqual(
            evaluate_proposal(None, ActionRequest(category="report"))[0],
            Decision.HOLD,
        )

    def test_complete_evidence_still_never_authorises_execution(self):
        decision, reasons = evaluate_proposal(
            GOOD_EVIDENCE, ActionRequest(category="report")
        )
        self.assertEqual(decision, Decision.REVIEW_REQUIRED)
        self.assertIn("human_decision_required", reasons)


if __name__ == "__main__":
    unittest.main()
