import unittest
from pui89_engineering_calcs import floor_robot_count, traction_force_n, wheel_torque_nm, braking_distance_m, estimated_runtime_h
class TestAIHomeCalculators(unittest.TestCase):
    def test_floor_allocation(self):
        self.assertEqual(floor_robot_count(151), 2)
        self.assertEqual(floor_robot_count(150), 1)
    def test_traction_and_torque_positive(self):
        self.assertGreater(traction_force_n(6, 5), 0)
        self.assertGreater(wheel_torque_nm(6, 0.05, 2), 0)
    def test_braking(self):
        self.assertAlmostEqual(braking_distance_m(1, 0.5), 1.0)
    def test_runtime(self):
        self.assertAlmostEqual(estimated_runtime_h(100, 0.8, 0.9, 36), 2.0)
    def test_invalid_zero_deceleration(self):
        with self.assertRaises(ValueError): braking_distance_m(1, 0)
if __name__ == "__main__": unittest.main()
