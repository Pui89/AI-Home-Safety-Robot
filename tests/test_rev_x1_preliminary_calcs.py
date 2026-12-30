from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).parents[1]))

from engineering.calculators.rev_x1_preliminary_calcs import (
    RESULT_CLASS, mass_properties, drive_torque_required, braking_distance,
    rectangular_support_tip_threshold, four_wheel_support_reactions, traction_limit,
    electrical_current, battery_runtime_estimate, thermal_rise,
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
        self.assertAlmostEqual(result["ideal_horizontal_acceleration_threshold_m_s2"], 5.2302133, places=6)

    def test_four_wheel_support_reaction_totals_sum_to_weight(self):
        result = four_wheel_support_reactions(6, 200, 180, 0, 0)
        self.assertAlmostEqual(result["total_normal_reaction_N"], 6 * 9.80665, places=6)
        self.assertAlmostEqual(result["axle_normal_reactions_N"]["front_total_N"], 6 * 9.80665 / 2)
        self.assertAlmostEqual(result["axle_normal_reactions_N"]["rear_total_N"], 6 * 9.80665 / 2)
        self.assertAlmostEqual(result["side_normal_reactions_N"]["left_total_N"], 6 * 9.80665 / 2)
        self.assertAlmostEqual(result["side_normal_reactions_N"]["right_total_N"], 6 * 9.80665 / 2)

    def test_four_wheel_support_reactions_transfer_with_cog_offset(self):
        result = four_wheel_support_reactions(8, 200, 160, 50, 40)
        self.assertGreater(result["axle_normal_reactions_N"]["front_total_N"],
                           result["axle_normal_reactions_N"]["rear_total_N"])
        self.assertGreater(result["side_normal_reactions_N"]["left_total_N"],
                           result["side_normal_reactions_N"]["right_total_N"])
        self.assertEqual(result["individual_corner_reactions"],
                         "INDETERMINATE_WITHOUT_COMPLIANCE_MODEL_OR_MEASUREMENTS")
        self.assertNotIn("wheel_normal_loads_N", result)

    def test_four_wheel_rejects_cog_outside_support(self):
        with self.assertRaisesRegex(ValueError, "outside"):
            four_wheel_support_reactions(6, 200, 160, 101, 0)

    def test_four_wheel_support_boundary_has_zero_opposite_axle_reaction(self):
        result = four_wheel_support_reactions(6, 200, 160, 100, 0)
        weight = 6 * 9.80665
        self.assertAlmostEqual(result["axle_normal_reactions_N"]["front_total_N"], weight)
        self.assertAlmostEqual(result["axle_normal_reactions_N"]["rear_total_N"], 0.0)
        self.assertAlmostEqual(result["side_normal_reactions_N"]["left_total_N"], weight / 2)
        self.assertAlmostEqual(result["side_normal_reactions_N"]["right_total_N"], weight / 2)
        self.assertEqual(
            result["individual_corner_reactions"],
            "INDETERMINATE_WITHOUT_COMPLIANCE_MODEL_OR_MEASUREMENTS",
        )

    def test_traction_limit(self):
        result = traction_limit(0.5, 20)
        self.assertAlmostEqual(result["maximum_tractive_force_N"], 10.0)

    def test_electrical_current(self):
        self.assertAlmostEqual(electrical_current(24, 12, 0.8)["estimated_input_current_A"], 2.5)

    def test_battery_runtime(self):
        result = battery_runtime_estimate(100, 0.8, 20, 0.9)
        self.assertAlmostEqual(result["usable_energy_Wh"], 72.0)
        self.assertAlmostEqual(result["estimated_runtime_h"], 3.6)
        self.assertAlmostEqual(result["estimated_runtime_min"], 216.0)

    def test_thermal_rise(self):
        self.assertAlmostEqual(thermal_rise(5, 2)["estimated_temperature_rise_K"], 10.0)

    def test_braking_distance_zero_speed(self):
        self.assertEqual(braking_distance(0, 0.5, 0.2)["total_stopping_distance_m"], 0)

    def test_mass_properties_rejects_non_finite_mass(self):
        for invalid in (float("nan"), float("inf"), float("-inf"), True):
            with self.subTest(value=invalid), self.assertRaises(ValueError):
                mass_properties([{"mass_kg": invalid, "position_mm": [0, 0, 0]}])

    def test_rejects_invalid_inputs(self):
        with self.assertRaises(ValueError):
            mass_properties([])
        with self.assertRaisesRegex(ValueError, "overflowed"):
            mass_properties([
                {"mass_kg": 1e308, "position_mm": [1e308, 0, 0]},
                {"mass_kg": 1e308, "position_mm": [1e308, 0, 0]},
            ])
        with self.assertRaises(ValueError):
            drive_torque_required(6, 0, 0, 0.02, 0.04, 0)
        with self.assertRaises(ValueError):
            drive_torque_required(6, 0, 0, 0.02, 0.04, 2.5)
        with self.assertRaises(ValueError):
            four_wheel_support_reactions(6, 0, 180, 0, 0)
        with self.assertRaises(ValueError):
            electrical_current(24, 0)
        with self.assertRaises(ValueError):
            battery_runtime_estimate(100, 0, 20)
        with self.assertRaises(ValueError):
            thermal_rise(5, -1)

    def test_drive_torque_rejects_invalid_slope_and_efficiency(self):
        with self.assertRaises(ValueError):
            drive_torque_required(6, 90, 0, 0.02, 0.04, 2, 0.8)
        with self.assertRaises(ValueError):
            drive_torque_required(6, 0, 0, 0.02, 0.04, 2, 1.01)


if __name__ == "__main__":
    unittest.main()
