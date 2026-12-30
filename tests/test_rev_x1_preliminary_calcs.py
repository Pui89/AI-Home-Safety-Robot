from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).parents[1]))

from engineering.calculators.rev_x1_preliminary_calcs import (
    RESULT_CLASS,
    mass_properties,
    drive_torque_required,
    braking_distance,
    rectangular_support_tip_threshold,
)


class RevX1PreliminaryCalculationTests(unittest.TestCase):
    def assertAlmostEqualSequence(self, actual, expected, places=6):
        self.assertEqual(len(actual), len(expected))
        for actual_value, expected_value in zip(actual, expected):
            self.assertAlmostEqual(actual_value, expected_value, places=places)

    def test_mass_properties_weighted_cog_synthetic(self):
        result = mass_properties([
            {"mass_kg": 2, "position_mm": [0, 0, 100]},
            {"mass_kg": 1, "position_mm": [30, 0, 200]},
        ])
        self.assertEqual(result["status"], RESULT_CLASS)
        self.assertAlmostEqual(result["total_mass_kg"], 3.0, places=6)
        self.assertAlmostEqualSequence(result["cog_mm"], [10, 0, 400 / 3])

    def test_drive_torque_synthetic_fixture(self):
        result = drive_torque_required(6, 0, 0, 0.02, 0.04, 2, 0.8)
        self.assertAlmostEqual(result["required_tractive_force_N"], 1.176798, places=6)
        self.assertAlmostEqual(result["torque_per_driven_wheel_Nm"], 0.02941995, places=7)

    def test_braking_distance_includes_latency(self):
        result = braking_distance(1.0, 0.5, 0.2)
        self.assertAlmostEqual(result["latency_distance_m"], 0.2, places=6)
        self.assertAlmostEqual(result["braking_distance_m"], 1.0, places=6)
        self.assertAlmostEqual(result["total_stopping_distance_m"], 1.2, places=6)

    def test_support_polygon_static_margin(self):
        result = rectangular_support_tip_threshold(100, 120, 20, -30, 150)
        self.assertTrue(result["inside_support_polygon"])
        self.assertAlmostEqual(result["minimum_edge_margin_mm"], 80.0, places=6)
        self.assertAlmostEqual(
            result["ideal_horizontal_acceleration_threshold_m_s2"], 5.2302133, places=6
        )

    def test_rejects_invalid_inputs(self):
        with self.assertRaises(ValueError):
            mass_properties([])
        for invalid_wheels in (0, -1, 1.5, True, float("nan"), float("inf"), "two"):
            with self.subTest(driven_wheels=invalid_wheels):
                with self.assertRaises(ValueError):
                    drive_torque_required(6, 0, 0, 0.02, 0.04, invalid_wheels)

    def test_mass_properties_rejects_non_finite_mass(self):
        for invalid_mass in (float("nan"), float("inf"), float("-inf")):
            with self.subTest(mass=invalid_mass):
                with self.assertRaises(ValueError):
                    mass_properties([{"mass_kg": invalid_mass, "position_mm": [0, 0, 0]}])

    def test_drive_torque_rejects_invalid_slope_and_efficiency(self):
        with self.assertRaises(ValueError):
            drive_torque_required(6, 90, 0, 0.02, 0.04, 2, 0.8)
        with self.assertRaises(ValueError):
            drive_torque_required(6, 0, 0, 0.02, 0.04, 2, 1.01)


if __name__ == "__main__":
    unittest.main()
