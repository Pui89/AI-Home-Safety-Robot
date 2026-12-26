import unittest

from tools.ai_home_mobility_calculator import calculate


def illustrative_config():
    # Synthetic values used only to test the equations; not AI HOME specifications.
    return {
        "evidence": {
            "configuration_id": "SYNTHETIC-UNIT-TEST-ONLY",
            "source_refs": ["test-fixture-not-product-evidence"],
            "inputs_evidence_state": "MIXED_REVIEWED",
        },
        "robot_mass_kg": 5.0,
        "payload_mass_kg": 1.0,
        "geometry": {
            "wheel_radius_m": 0.05,
            "wheelbase_m": 0.30,
            "track_width_m": 0.25,
            "cg_offset_x_m": 0.0,
            "cg_offset_y_m": 0.0,
        },
        "drive": {
            "driven_wheels": 2,
            "gear_ratio": 20.0,
            "drivetrain_efficiency": 0.75,
        },
        "motion": {
            "target_speed_m_s": 0.2,
            "acceleration_m_s2": 0.1,
            "grade_deg": 0.0,
            "rolling_resistance_coefficient": 0.02,
            "stop_latency_s": 0.1,
            "braking_deceleration_m_s2": 0.5,
        },
        "power": {
            "battery_voltage_v": 12.0,
            "usable_energy_wh": 30.0,
            "average_system_power_w": 15.0,
        },
    }


class TestAIHomeMobilityCalculator(unittest.TestCase):
    def test_static_loads_sum_to_supported_weight(self):
        result = calculate(illustrative_config())
        reactions = result["static_wheel_reactions"]["corner_reaction_n"]
        self.assertAlmostEqual(sum(reactions.values()), result["static_wheel_reactions"]["weight_n"])
        self.assertTrue(all(value > 0 for value in reactions.values()))

    def test_symmetric_cg_gives_equal_static_corner_reactions(self):
        result = calculate(illustrative_config())
        values = list(result["static_wheel_reactions"]["corner_reaction_n"].values())
        self.assertTrue(all(abs(value - values[0]) < 1e-9 for value in values))

    def test_stopping_distance_uses_latency_and_deceleration(self):
        result = calculate(illustrative_config())
        expected = 0.2 * 0.1 + 0.2**2 / (2 * 0.5)
        self.assertAlmostEqual(result["stopping_estimate"]["distance_m"], expected)

    def test_runtime_is_energy_divided_by_average_power(self):
        result = calculate(illustrative_config())
        self.assertAlmostEqual(result["energy_estimate"]["runtime_h"], 2.0)

    def test_bool_is_not_accepted_as_numeric_mass(self):
        config = illustrative_config()
        config["robot_mass_kg"] = True
        with self.assertRaisesRegex(ValueError, "robot_mass_kg"):
            calculate(config)

    def test_cg_outside_support_polygon_is_rejected(self):
        config = illustrative_config()
        config["geometry"]["cg_offset_x_m"] = 0.2
        with self.assertRaisesRegex(ValueError, "support polygon"):
            calculate(config)

    def test_robot_mass_over_ceiling_is_rejected(self):
        config = illustrative_config()
        config["robot_mass_kg"] = 10.01
        with self.assertRaisesRegex(ValueError, "robot_mass_kg"):
            calculate(config)

    def test_missing_traceable_source_is_rejected(self):
        config = illustrative_config()
        config["evidence"]["source_refs"] = []
        with self.assertRaisesRegex(ValueError, "source_refs"):
            calculate(config)

    def test_malformed_evidence_state_is_rejected_cleanly(self):
        config = illustrative_config()
        config["evidence"]["inputs_evidence_state"] = []
        with self.assertRaisesRegex(ValueError, "inputs_evidence_state"):
            calculate(config)


if __name__ == "__main__":
    unittest.main()
