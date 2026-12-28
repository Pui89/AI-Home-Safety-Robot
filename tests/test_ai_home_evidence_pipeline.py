import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from pui89_home.evidence_pipeline import AIHomeEvidencePipeline
from pui89_home.sensor_gateway import (
    CanonicalSensorEvent, SensorGateway, SensorSourceConfig,
)
from pui89_home.safety_gate import Decision
from pui89_home.time_alignment import (
    ClockSyncRecord, EvidenceQuality, TimedEvidence, TimeAlignedEvidenceFusion,
)


class AIHomeEvidencePipelineTests(unittest.TestCase):
    def make_pipeline(self):
        sources = {
            "depth": SensorSourceConfig("depth", "base_link", "mono-depth", True),
            "radar": SensorSourceConfig("radar", "base_link", "mono-radar", True),
        }
        gateway = SensorGateway(sources)
        aligner = TimeAlignedEvidenceFusion(
            max_age_s=1.0, max_skew_s=0.05,
            max_clock_uncertainty_s=0.01,
        )
        return AIHomeEvidencePipeline(gateway, aligner)

    def event(self, source, seq=1, **changes):
        config = {
            "depth": ("mono-depth", "cal-depth"),
            "radar": ("mono-radar", "cal-radar"),
        }[source]
        values = dict(
            source_id=source, sequence=seq, source_timestamp_s=10.0,
            receive_timestamp_s=10.01, frame_id="base_link",
            clock_domain=config[0], calibration_id=config[1],
            calibration_valid=True, firmware_version="fw-1",
            provenance_ref=f"sha256:{source}", x_m=0.1, y_m=0.2, z_m=0.3,
            confidence=0.9, valid=True, synchronized=True,
        )
        values.update(changes)
        return CanonicalSensorEvent(**values)

    def evidence(self, source, value=True, **changes):
        config = {
            "depth": ("mono-depth", "sync-depth", "cal-depth"),
            "radar": ("mono-radar", "sync-radar", "cal-radar"),
        }[source]
        values = dict(
            source_id=source, modality="range", semantic_key="presence",
            value=value, timestamp_s=10.0, unit=None,
            quality=EvidenceQuality.VALID, provenance_ref=f"sha256:{source}",
            calibration_id=config[2], clock_domain=config[0],
            clock_sync_id=config[1],
        )
        values.update(changes)
        return TimedEvidence(**values)

    def clocks(self):
        return {
            "depth": ClockSyncRecord(
                "depth", "mono-depth", 0.0, 0.001, 9.0, 20.0, True, "sync-depth"),
            "radar": ClockSyncRecord(
                "radar", "mono-radar", 0.0, 0.001, 9.0, 20.0, True, "sync-radar"),
        }

    def test_two_source_agreement_reaches_human_review_only(self):
        result = self.make_pipeline().process(
            [self.event("depth"), self.event("radar")],
            [self.evidence("depth"), self.evidence("radar")],
            self.clocks(), now_s=10.1,
        )
        self.assertEqual(result.status, "REVIEW_REQUIRED")
        self.assertEqual(result.review_result.decision, Decision.REVIEW_REQUIRED)
        self.assertFalse(result.actuator_authority)
        self.assertEqual(result.accepted_source_ids, ("depth", "radar"))

    def test_gateway_rejection_stops_before_alignment(self):
        result = self.make_pipeline().process(
            [self.event("depth"), self.event("radar", calibration_valid=False)],
            [self.evidence("depth"), self.evidence("radar")],
            self.clocks(), now_s=10.1,
        )
        self.assertEqual(result.status, "HOLD")
        self.assertIsNone(result.alignment_report)
        self.assertIn("GATEWAY_REJECTED", result.reasons)

    def test_missing_event_holds(self):
        result = self.make_pipeline().process([], [], self.clocks(), now_s=10.1)
        self.assertEqual(result.reasons, ("NO_SENSOR_EVENTS",))

    def test_missing_timed_evidence_holds(self):
        result = self.make_pipeline().process(
            [self.event("depth")], [], self.clocks(), now_s=10.1)
        self.assertEqual(result.reasons, ("NO_TIMED_EVIDENCE",))

    def test_source_set_mismatch_holds(self):
        result = self.make_pipeline().process(
            [self.event("depth"), self.event("radar")],
            [self.evidence("depth")], self.clocks(), now_s=10.1)
        self.assertIn("GATEWAY_EVIDENCE_SOURCE_SET_MISMATCH", result.reasons)

    def test_missing_clock_record_holds(self):
        result = self.make_pipeline().process(
            [self.event("depth"), self.event("radar")],
            [self.evidence("depth"), self.evidence("radar")],
            {"depth": self.clocks()["depth"]}, now_s=10.1)
        self.assertEqual(result.status, "HOLD")
        self.assertIn("HUMAN_REVIEW_GATE_NOT_PASSED", result.reasons)

    def test_stale_evidence_holds(self):
        result = self.make_pipeline().process(
            [self.event("depth"), self.event("radar")],
            [self.evidence("depth", timestamp_s=1.0), self.evidence("radar")],
            self.clocks(), now_s=10.1)
        self.assertEqual(result.status, "HOLD")

    def test_conflicting_evidence_holds(self):
        result = self.make_pipeline().process(
            [self.event("depth"), self.event("radar")],
            [self.evidence("depth", True), self.evidence("radar", False)],
            self.clocks(), now_s=10.1)
        self.assertEqual(result.status, "HOLD")
        self.assertEqual(result.review_result.decision, Decision.HOLD)

    def test_restricted_action_is_blocked(self):
        result = self.make_pipeline().process(
            [self.event("depth"), self.event("radar")],
            [self.evidence("depth"), self.evidence("radar")],
            self.clocks(), now_s=10.1, action_category="motor")
        self.assertEqual(result.status, "HOLD")
        self.assertEqual(result.review_result.decision, Decision.BLOCKED)

    def test_replayed_event_holds(self):
        pipeline = self.make_pipeline()
        events = [self.event("depth"), self.event("radar")]
        evidence = [self.evidence("depth"), self.evidence("radar")]
        self.assertEqual(
            pipeline.process(events, evidence, self.clocks(), now_s=10.1).status,
            "REVIEW_REQUIRED")
        replay = pipeline.process(events, evidence, self.clocks(), now_s=10.1)
        self.assertEqual(replay.status, "HOLD")
        self.assertIn("GATEWAY_REJECTED", replay.reasons)

    def test_within_tolerance_is_not_promoted_to_review(self):
        result = self.make_pipeline().process(
            [self.event("depth"), self.event("radar")],
            [self.evidence("depth", 1.0), self.evidence("radar", 1.001)],
            self.clocks(), now_s=10.1)
        self.assertEqual(result.status, "HOLD")

    def test_invalid_reference_time_fails_closed(self):
        result = self.make_pipeline().process(
            [self.event("depth"), self.event("radar")],
            [self.evidence("depth"), self.evidence("radar")],
            self.clocks(), now_s=float("nan"))
        self.assertEqual(result.status, "HOLD")
        self.assertEqual(result.reasons, ("ALIGNMENT_INPUT_INVALID",))

    def test_no_actuator_authority_even_on_positive_result(self):
        result = self.make_pipeline().process(
            [self.event("depth"), self.event("radar")],
            [self.evidence("depth"), self.evidence("radar")],
            self.clocks(), now_s=10.1)
        self.assertFalse(result.actuator_authority)
        self.assertFalse(result.review_result.actuator_authority)



    def test_calibration_mismatch_between_gateway_and_evidence_holds(self):
        result = self.make_pipeline().process(
            [self.event("depth"), self.event("radar")],
            [self.evidence("depth", calibration_id="wrong-calibration"), self.evidence("radar")],
            self.clocks(), now_s=10.1)
        self.assertEqual(result.status, "HOLD")
        self.assertIsNone(result.alignment_report)
        self.assertEqual(result.reasons, ("GATEWAY_EVIDENCE_METADATA_MISMATCH[0]",))

    def test_clock_domain_mismatch_between_gateway_and_evidence_holds(self):
        result = self.make_pipeline().process(
            [self.event("depth"), self.event("radar")],
            [self.evidence("depth", clock_domain="unrelated-clock"), self.evidence("radar")],
            self.clocks(), now_s=10.1)
        self.assertEqual(result.status, "HOLD")
        self.assertIsNone(result.alignment_report)
        self.assertEqual(result.reasons, ("GATEWAY_EVIDENCE_METADATA_MISMATCH[0]",))

    def test_duplicate_gateway_source_event_holds(self):
        result = self.make_pipeline().process(
            [self.event("depth", seq=1), self.event("depth", seq=2), self.event("radar")],
            [self.evidence("depth"), self.evidence("radar")],
            self.clocks(), now_s=10.1)
        self.assertEqual(result.status, "HOLD")
        self.assertIsNone(result.alignment_report)
        self.assertEqual(result.reasons, ("DUPLICATE_GATEWAY_SOURCE_EVENT",))

if __name__ == "__main__":
    unittest.main()
