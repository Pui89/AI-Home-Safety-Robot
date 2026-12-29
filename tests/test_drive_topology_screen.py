import unittest
from tools.drive_topology_screen import DriveCase, screen, topology_sweep

class TestDriveTopologyScreen(unittest.TestCase):
    def test_four_drive_halves_per_motor_requirement(self):
        a = screen(DriveCase(driven_wheels=2), 3760, 0.00536, 50)
        b = screen(DriveCase(driven_wheels=4), 3760, 0.00536, 50)
        self.assertAlmostEqual(a["required_per_motor_nm"] / 2,
                               b["required_per_motor_nm"], places=10)

    def test_ratio_speed_is_inverse(self):
        a = screen(DriveCase(), 3760, 0.00536, 50)
        b = screen(DriveCase(), 3760, 0.00536, 100)
        self.assertAlmostEqual(a["nominal_speed_mps"] / 2,
                               b["nominal_speed_mps"], places=10)

    def test_50_to_1_two_drive_is_not_accepted_with_zero_margin(self):
        r = screen(DriveCase(), 3760, 0.00536, 50)
        self.assertLess(r["torque_margin_ratio"], 1.01)
        self.assertFalse(r["meets_torque_screen"] is False and r["torque_margin_ratio"] >= 1)

    def test_four_drive_50_to_1_has_more_screening_margin(self):
        a = screen(DriveCase(driven_wheels=2), 3760, 0.00536, 50)
        b = screen(DriveCase(driven_wheels=4), 3760, 0.00536, 50)
        self.assertGreater(b["torque_margin_ratio"], a["torque_margin_ratio"])

    def test_reject_invalid_topology(self):
        with self.assertRaises(ValueError):
            screen(DriveCase(driven_wheels=3), 3760, 0.00536, 50)

    def test_sweep_has_fourteen_cases(self):
        self.assertEqual(len(topology_sweep()), 14)

if __name__ == "__main__":
    unittest.main(verbosity=2)
