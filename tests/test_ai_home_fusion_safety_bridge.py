import sys
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from pui89_home.fusion_safety_bridge import evaluate_fusion_for_human_review
from pui89_home.safety_gate import Decision
from pui89_home.time_alignment import (
    AlignmentReport, AlignedEvidence, KeyAssessment, KeyDisposition,
)


class FusionSafetyBridgeTests(unittest.TestCase):
    def item(self, source, value=True):
        return AlignedEvidence(source, "rgb", "presence", value, 10.0, 0.001,
                              None, "sha256:proof")

    def report(self, disposition=KeyDisposition.AGREEMENT, rejected=(), status="ALIGNED_EVIDENCE"):
        representative = True if disposition is KeyDisposition.AGREEMENT else None
        assessment = KeyAssessment("presence", disposition,
                                   (self.item("camera"), self.item("radar")),
                                   "test", representative, None)
        return AlignmentReport(status, (assessment,), tuple(rejected), 0.001, False)

    def test_two_source_agreement_requires_human_review(self):
        result = evaluate_fusion_for_human_review(self.report(), action_category="notify")
        self.assertEqual(result.decision, Decision.REVIEW_REQUIRED)
        self.assertFalse(result.actuator_authority)

    def test_conflict_holds(self):
        result = evaluate_fusion_for_human_review(
            self.report(KeyDisposition.CONFLICT, status="PARTIAL_WITH_CONFLICT_OR_UNKNOWN"),
            action_category="notify")
        self.assertEqual(result.decision, Decision.HOLD)

    def test_within_tolerance_without_representative_holds(self):
        result = evaluate_fusion_for_human_review(
            self.report(KeyDisposition.CONSISTENT_WITHIN_TOLERANCE),
            action_category="notify")
        self.assertEqual(result.decision, Decision.HOLD)

    def test_rejected_evidence_holds(self):
        result = evaluate_fusion_for_human_review(
            self.report(rejected=("evidence[2]:STALE_EVIDENCE",),
                        status="PARTIAL_EVIDENCE_REJECTED"),
            action_category="notify")
        self.assertEqual(result.decision, Decision.HOLD)

    def test_single_source_is_insufficient(self):
        a = KeyAssessment("presence", KeyDisposition.AGREEMENT,
                          (self.item("camera"),), "single", True, None)
        report = AlignmentReport("ALIGNED_EVIDENCE", (a,), (), 0.0, False)
        result = evaluate_fusion_for_human_review(report, action_category="notify")
        self.assertEqual(result.decision, Decision.HOLD)

    def test_no_assessments_holds(self):
        report = AlignmentReport("UNKNOWN", (), ("no evidence",), None, False)
        self.assertEqual(
            evaluate_fusion_for_human_review(report, action_category="notify").decision,
            Decision.HOLD)

    def test_restricted_action_is_blocked(self):
        result = evaluate_fusion_for_human_review(self.report(), action_category="motor")
        self.assertEqual(result.decision, Decision.BLOCKED)

    def test_empty_action_category_blocked(self):
        result = evaluate_fusion_for_human_review(self.report(), action_category="")
        self.assertEqual(result.decision, Decision.BLOCKED)

    def test_invalid_minimum_source_policy_holds(self):
        result = evaluate_fusion_for_human_review(
            self.report(), action_category="notify", minimum_independent_sources=1)
        self.assertEqual(result.decision, Decision.HOLD)

    def test_invalid_report_holds(self):
        result = evaluate_fusion_for_human_review(None, action_category="notify")
        self.assertEqual(result.decision, Decision.HOLD)


if __name__ == "__main__":
    unittest.main()
