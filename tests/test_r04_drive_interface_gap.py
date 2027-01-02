import json
import math
import unittest
from pathlib import Path

from tools.drive_interface_contract import classify_gap


class DriveInterfaceGapAuditTests(unittest.TestCase):
    def test_architecture_a_preserves_four_wheels_with_two_drive_and_two_casters(self):
        root = Path(__file__).resolve().parents[1]
        report = json.loads((root / "cad/r04_reproduction/reports/PUI89_AI_HOME_R04_GEOMETRY_REPORT.json").read_text(encoding="utf-8"))
        self.assertEqual(report["drive_architecture"], "A_DEVELOPMENT_CANDIDATE")
        self.assertEqual(report["wheel_count"], 4)
        self.assertEqual(report["powered_fixed_wheel_count"], 2)
        self.assertEqual(report["passive_caster_wheel_count"], 2)
        self.assertEqual(report["drive_motor_reference_count"], 2)
        self.assertEqual(report["passive_caster_mount_reference_count"], 2)

    def test_wheelbase_and_track_follow_declared_axes(self):
        root = Path(__file__).resolve().parents[1]
        report = json.loads((root / "cad/r04_reproduction/reports/PUI89_AI_HOME_R04_GEOMETRY_REPORT.json").read_text(encoding="utf-8"))
        self.assertEqual(report["wheelbase_mm"], 200)
        self.assertEqual(report["track_mm"], 240)

    def test_open_gap_is_not_connected(self):
        self.assertEqual(classify_gap(25.831, 0.0), "OPEN_GAP_NOT_CONNECTED")

    def test_geometric_contact_is_not_proof_of_joint(self):
        self.assertEqual(
            classify_gap(0.0, 0.0),
            "GEOMETRIC_CONTACT_ONLY_NOT_PROOF_OF_JOINT",
        )

    def test_volumetric_intersection_fails(self):
        self.assertEqual(classify_gap(0.0, 0.5), "INTERSECTION_FAIL")

    def test_invalid_nonfinite_measurement_rejected(self):
        with self.assertRaises(ValueError):
            classify_gap(math.nan, 0.0)

    def test_negative_measurement_rejected(self):
        with self.assertRaises(ValueError):
            classify_gap(-0.1, 0.0)


if __name__ == "__main__":
    unittest.main()
