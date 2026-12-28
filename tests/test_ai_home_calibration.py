import sys
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from pui89_home.calibration import (
    CalibrationRecord, transform_point, validate_calibration,
)


class CalibrationTransformTests(unittest.TestCase):
    def record(self, **changes):
        data = dict(
            calibration_id="cal-001", parent_frame="base_link",
            child_frame="camera_optical", translation_xyz_m=(1.0, 0.0, 0.0),
            rotation_matrix=((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0)),
            residual_m=0.001, valid_from_s=0.0, valid_until_s=100.0,
            evidence_reference="calibration-report://001", approved=True,
        )
        data.update(changes)
        return CalibrationRecord(**data)

    def test_valid_record(self):
        self.assertEqual(validate_calibration(self.record(), now_s=10), ())

    def test_child_to_parent_translation(self):
        result = transform_point(self.record(), (1, 2, 3),
            source_frame="camera_optical", target_frame="base_link", now_s=10)
        self.assertTrue(result.valid)
        self.assertEqual(result.point_xyz_m, (2.0, 2.0, 3.0))

    def test_parent_to_child_inverse_translation(self):
        result = transform_point(self.record(), (2, 2, 3),
            source_frame="base_link", target_frame="camera_optical", now_s=10)
        self.assertEqual(result.point_xyz_m, (1.0, 2.0, 3.0))

    def test_90_degree_rotation(self):
        record = self.record(
            rotation_matrix=((0.0, -1.0, 0.0), (1.0, 0.0, 0.0), (0.0, 0.0, 1.0)),
            translation_xyz_m=(0.0, 0.0, 0.0),
        )
        result = transform_point(record, (1, 0, 0),
            source_frame="camera_optical", target_frame="base_link", now_s=10)
        self.assertEqual(result.point_xyz_m, (0.0, 1.0, 0.0))

    def test_unapproved_record_rejected(self):
        self.assertIn("CALIBRATION_NOT_APPROVED",
                      validate_calibration(self.record(approved=False), now_s=10))

    def test_expired_record_rejected(self):
        self.assertIn("CALIBRATION_EXPIRED_OR_NOT_YET_VALID",
                      validate_calibration(self.record(valid_until_s=5), now_s=10))

    def test_not_yet_valid_record_rejected(self):
        self.assertIn("CALIBRATION_EXPIRED_OR_NOT_YET_VALID",
                      validate_calibration(self.record(valid_from_s=20), now_s=10))

    def test_reflection_rejected(self):
        record = self.record(rotation_matrix=((-1.0, 0.0, 0.0),
                                               (0.0, 1.0, 0.0),
                                               (0.0, 0.0, 1.0)))
        self.assertIn("ROTATION_NOT_RIGHT_HANDED", validate_calibration(record, now_s=10))

    def test_nonorthogonal_rotation_rejected(self):
        record = self.record(rotation_matrix=((1.0, 0.2, 0.0),
                                               (0.0, 1.0, 0.0),
                                               (0.0, 0.0, 1.0)))
        self.assertIn("ROTATION_NOT_ORTHONORMAL", validate_calibration(record, now_s=10))

    def test_residual_exceeded_rejected(self):
        self.assertIn("CALIBRATION_RESIDUAL_EXCEEDED",
                      validate_calibration(self.record(residual_m=0.02), now_s=10))

    def test_missing_evidence_reference_rejected(self):
        self.assertIn("EVIDENCE_REFERENCE_MISSING",
                      validate_calibration(self.record(evidence_reference=""), now_s=10))

    def test_invalid_frame_pair_rejected(self):
        result = transform_point(self.record(), (0, 0, 0),
            source_frame="map", target_frame="base_link", now_s=10)
        self.assertIn("FRAME_PAIR_NOT_IN_CALIBRATION", result.reasons)

    def test_invalid_point_rejected(self):
        result = transform_point(self.record(), (float("nan"), 0, 0),
            source_frame="camera_optical", target_frame="base_link", now_s=10)
        self.assertIn("POINT_INVALID", result.reasons)

    def test_same_frame_request_rejected(self):
        result = transform_point(self.record(), (0, 0, 0),
            source_frame="base_link", target_frame="base_link", now_s=10)
        self.assertIn("INVALID_FRAME_REQUEST", result.reasons)

    def test_actuator_authority_not_present(self):
        result = transform_point(self.record(), (0, 0, 0),
            source_frame="camera_optical", target_frame="base_link", now_s=10)
        self.assertFalse(hasattr(result, "actuator_authority"))


if __name__ == "__main__":
    unittest.main()
