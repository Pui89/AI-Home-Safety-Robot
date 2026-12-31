import math
import unittest

from tools.drive_interface_contract import classify_gap


class DriveInterfaceGapAuditTests(unittest.TestCase):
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
