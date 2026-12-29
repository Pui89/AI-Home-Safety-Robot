import unittest

from pui89_engineering_calcs import (
    braking_distance_m,
    estimated_runtime_h,
    floor_robot_count,
    traction_force_n,
    wheel_torque_nm,
)


class TestAIHomeCalculators(unittest.TestCase):
    def test_floor_allocation(self):
        self.assertEqual(floor_robot_count(151), 2)
        self.assertEqual(floor_robot_count(150), 1)

    def test_floor_allocation_rejects_boolean(self):
        with self.assertRaises(ValueError):
            floor_robot_count(True)

    def test_traction_and_torque_positive(self):
        self.assertGreater(traction_force_n(6, 5), 0)
        self.assertGreater(wheel_torque_nm(6, 0.05, 2), 0)

    def test_traction_rejects_boolean_slope(self):
        with self.assertRaises(ValueError):
            traction_force_n(6, True)

    def test_torque_requires_integer_driven_wheels(self):
        with self.assertRaises(ValueError):
            wheel_torque_nm(6, 0.05, 2.5)

    def test_braking(self):
        self.assertAlmostEqual(braking_distance_m(1, 0.5), 1.0)

    def test_runtime(self):
        self.assertAlmostEqual(estimated_runtime_h(100, 0.8, 0.9, 36), 2.0)

    def test_invalid_zero_deceleration(self):
        with self.assertRaises(ValueError):
            braking_distance_m(1, 0)

    def test_invalid_boolean_energy_input(self):
        with self.assertRaises(ValueError):
            estimated_runtime_h(True, 0.8, 0.9, 36)


if __name__ == "__main__":
    unittest.main()
