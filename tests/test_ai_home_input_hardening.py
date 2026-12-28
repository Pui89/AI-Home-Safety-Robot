"""Fail-closed regression tests for malformed sensor and safety inputs."""
import sys
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
sys.path.insert(0,str(ROOT/"pui89_models"))
from pui89_perception.indoor import Detection, IndoorFrame, ProposalKind, build_indoor_world_state
from pui89_home.safety_gate import ActionRequest, Decision, EvidenceStatus, evaluate_proposal
from pui89_shared_core_v01 import build_home_v01_records

class InputHardeningTests(unittest.TestCase):
    def frame(self, **kw):
        d=dict(timestamp="2026-12-28T00:00:00+07:00",frame_id="f1",camera_available=True,
               frame_age_seconds=0.1,localization_confidence=0.9,detections=())
        d.update(kw)
        return IndoorFrame(**d)

    def test_non_numeric_detection_is_rejected_without_crash(self):
        bad=Detection("chair","high",(0.1,0.1,0.4,0.4),1.0,"adapter")
        result=build_indoor_world_state(self.frame(detections=(bad,)))
        self.assertEqual(result.proposal.kind,ProposalKind.SAFE_HOLD)
        self.assertIn("INVALID_DETECTION",{x.code for x in result.failures})

    def test_boolean_bbox_coordinate_is_rejected(self):
        bad=Detection("chair",0.9,(True,0.1,0.4,0.4),1.0,"adapter")
        result=build_indoor_world_state(self.frame(detections=(bad,)))
        self.assertEqual(result.proposal.kind,ProposalKind.SAFE_HOLD)

    def test_malformed_threshold_fails_with_value_error(self):
        with self.assertRaises(ValueError):
            build_indoor_world_state(self.frame(),confidence_threshold="0.5")

    def test_invalid_frame_clock_type_fails_closed(self):
        with self.assertRaises(ValueError):
            build_indoor_world_state(self.frame(frame_age_seconds="fresh"))

    def test_non_boolean_camera_health_is_rejected(self):
        with self.assertRaises(ValueError):
            build_indoor_world_state(self.frame(camera_available=1))

    def test_truthy_strings_cannot_pass_safety_evidence(self):
        evidence=EvidenceStatus("yes",True,True,True,True,True,True)
        decision,reasons=evaluate_proposal(evidence,ActionRequest("report"))
        self.assertEqual(decision,Decision.HOLD)
        self.assertIn("invalid_evidence_flag_type",reasons)

    def test_non_boolean_execution_flag_is_blocked(self):
        decision,reasons=evaluate_proposal(
            EvidenceStatus(True,True,True,True,True,True,True),
            ActionRequest("report",execution_requested="false"))
        self.assertEqual(decision,Decision.BLOCKED)
        self.assertIn("invalid_action_flags",reasons)

    def test_shared_core_rejects_naive_timestamp(self):
        with self.assertRaises(ValueError):
            build_home_v01_records(observation_id="x",source_ref="synthetic://x",
                observed_at="2026-12-28T00:00:00",detections=[{"label":"x"}])

if __name__=="__main__":
    unittest.main()
