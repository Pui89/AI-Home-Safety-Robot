import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from pui89_home.time_alignment import (
    ClockSyncRecord, EvidenceQuality, KeyDisposition, TimedEvidence,
    TimeAlignedEvidenceFusion,
)


class TimeAlignedEvidenceFusionTests(unittest.TestCase):
    def make(self, **kwargs):
        return TimeAlignedEvidenceFusion(max_age_s=1.0, max_skew_s=0.05,
                                         max_clock_uncertainty_s=0.01, **kwargs)

    def clock(self, source, **changes):
        data = dict(source_id=source, clock_domain="mono", offset_to_reference_s=0.0,
                    uncertainty_s=0.001, measured_at_s=9.0, valid_until_s=20.0,
                    synchronized=True, clock_sync_id="sync-1")
        data.update(changes)
        return ClockSyncRecord(**data)

    def ev(self, source="cam", key="presence", value=True, **changes):
        data = dict(source_id=source, modality="rgb", semantic_key=key, value=value,
                    timestamp_s=10.0, unit=None, quality=EvidenceQuality.VALID,
                    provenance_ref="sha256:source", calibration_id="sensor-cal-1",
                    clock_domain="mono", clock_sync_id="sync-1")
        data.update(changes)
        return TimedEvidence(**data)

    def test_exact_boolean_agreement(self):
        report = self.make().assess([self.ev(), self.ev("radar", modality="mmwave")],
                                    {"cam": self.clock("cam"), "radar": self.clock("radar")},
                                    now_s=10.1)
        self.assertEqual(report.assessments[0].disposition, KeyDisposition.AGREEMENT)
        self.assertTrue(report.assessments[0].representative_value)
        self.assertFalse(report.actuator_authority)

    def test_boolean_conflict_is_preserved(self):
        report = self.make().assess([self.ev(value=True), self.ev("radar", value=False)],
                                    {"cam": self.clock("cam"), "radar": self.clock("radar")},
                                    now_s=10.1)
        self.assertEqual(report.assessments[0].disposition, KeyDisposition.CONFLICT)
        self.assertIsNone(report.assessments[0].representative_value)

    def test_numeric_values_outside_tolerance_conflict(self):
        report = self.make(conflict_tolerances={"range_m": 0.1}).assess(
            [self.ev(key="range_m", value=1.0, unit="m"),
             self.ev("radar", key="range_m", value=1.3, unit="m")],
            {"cam": self.clock("cam"), "radar": self.clock("radar")}, now_s=10.1)
        self.assertEqual(report.assessments[0].disposition, KeyDisposition.CONFLICT)

    def test_numeric_values_within_tolerance_are_not_averaged(self):
        report = self.make(conflict_tolerances={"range_m": 0.1}).assess(
            [self.ev(key="range_m", value=1.0, unit="m"),
             self.ev("radar", key="range_m", value=1.05, unit="m")],
            {"cam": self.clock("cam"), "radar": self.clock("radar")}, now_s=10.1)
        result = report.assessments[0]
        self.assertEqual(result.disposition, KeyDisposition.CONSISTENT_WITHIN_TOLERANCE)
        self.assertIsNone(result.representative_value)

    def test_unit_mismatch_is_unknown(self):
        report = self.make().assess(
            [self.ev(key="distance", value=1.0, unit="m"),
             self.ev("radar", key="distance", value=100.0, unit="cm")],
            {"cam": self.clock("cam"), "radar": self.clock("radar")}, now_s=10.1)
        self.assertEqual(report.assessments[0].disposition, KeyDisposition.UNKNOWN)

    def test_missing_clock_record_rejected(self):
        report = self.make().assess([self.ev()], {}, now_s=10.1)
        self.assertEqual(report.status, "UNKNOWN")
        self.assertIn("CLOCK_RECORD_MISSING", report.rejected[0])

    def test_unsynchronized_clock_rejected(self):
        report = self.make().assess([self.ev()], {"cam": self.clock("cam", synchronized=False)}, now_s=10.1)
        self.assertIn("CLOCK_SYNC_NOT_VALID", report.rejected[0])

    def test_expired_clock_record_rejected(self):
        report = self.make().assess([self.ev()], {"cam": self.clock("cam", valid_until_s=9.9)}, now_s=10.1)
        self.assertIn("CLOCK_SYNC_EXPIRED_OR_UNCERTAIN", report.rejected[0])

    def test_clock_uncertainty_above_limit_rejected(self):
        report = self.make().assess([self.ev()], {"cam": self.clock("cam", uncertainty_s=0.1)}, now_s=10.1)
        self.assertIn("CLOCK_SYNC_EXPIRED_OR_UNCERTAIN", report.rejected[0])

    def test_stale_evidence_rejected(self):
        report = self.make().assess([self.ev(timestamp_s=8.0)], {"cam": self.clock("cam")}, now_s=10.1)
        self.assertIn("STALE_EVIDENCE", report.rejected[0])

    def test_future_evidence_rejected(self):
        report = self.make().assess([self.ev(timestamp_s=10.2)], {"cam": self.clock("cam")}, now_s=10.1)
        self.assertIn("FUTURE_EVIDENCE", report.rejected[0])

    def test_cross_modal_skew_exceeded(self):
        report = self.make().assess(
            [self.ev(), self.ev("radar", timestamp_s=9.9)],
            {"cam": self.clock("cam"), "radar": self.clock("radar")}, now_s=10.1)
        self.assertEqual(report.assessments[0].disposition, KeyDisposition.UNKNOWN)

    def test_degraded_quality_rejected(self):
        report = self.make().assess([self.ev(quality=EvidenceQuality.DEGRADED)],
                                    {"cam": self.clock("cam")}, now_s=10.1)
        self.assertIn("QUALITY_NOT_VALID", report.rejected[0])

    def test_missing_provenance_rejected(self):
        report = self.make().assess([self.ev(provenance_ref="")],
                                    {"cam": self.clock("cam")}, now_s=10.1)
        self.assertIn("PROVENANCE_OR_CALIBRATION_MISSING", report.rejected[0])

    def test_mismatched_clock_sync_id_rejected(self):
        report = self.make().assess([self.ev(clock_sync_id="wrong")],
                                    {"cam": self.clock("cam")}, now_s=10.1)
        self.assertIn("CLOCK_SYNC_NOT_VALID", report.rejected[0])

    def test_clock_domain_mismatch_rejected(self):
        report = self.make().assess([self.ev(clock_domain="wall")],
                                    {"cam": self.clock("cam")}, now_s=10.1)
        self.assertIn("CLOCK_SYNC_NOT_VALID", report.rejected[0])

    def test_invalid_unit_rejected(self):
        report = self.make().assess([self.ev(unit="   ")],
                                    {"cam": self.clock("cam")}, now_s=10.1)
        self.assertIn("INVALID_UNIT", report.rejected[0])

    def test_nonfinite_values_rejected(self):
        report = self.make().assess([self.ev(value=float("nan"))],
                                    {"cam": self.clock("cam")}, now_s=10.1)
        self.assertIn("NONFINITE_VALUE", report.rejected[0])

    def test_mixed_value_types_unknown(self):
        report = self.make().assess(
            [self.ev(value=True), self.ev("radar", value=1)],
            {"cam": self.clock("cam"), "radar": self.clock("radar")}, now_s=10.1)
        self.assertEqual(report.assessments[0].disposition, KeyDisposition.UNKNOWN)

    def test_invalid_reference_time_rejected_by_caller_contract(self):
        with self.assertRaises(ValueError):
            self.make().assess([], {}, now_s=float("nan"))


if __name__ == "__main__":
    unittest.main()
