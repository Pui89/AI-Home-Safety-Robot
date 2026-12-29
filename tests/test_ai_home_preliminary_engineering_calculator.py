import unittest

from tools.ai_home_preliminary_engineering_calculator import calculate


VALID = {
    "mass_kg": 6.0,
    "grade_percent": 5.0,
    "rolling_resistance_coefficient": 0.03,
    "loaded_wheel_radius_m": 0.04,
    "driven_wheels": 2,
    "drivetrain_efficiency": 0.75,
    "target_acceleration_mps2": 0.2,
    "test_speed_mps": 0.3,
    "total_stop_latency_s": 0.15,
    "braking_deceleration_mps2": 0.5,
    "torque_margin_factor": 1.5,
    "battery_nominal_voltage_v": 24.0,
    "battery_capacity_ah": 5.0,
    "battery_usable_fraction": 0.8,
    "average_system_power_w": 30.0,
}


class PreliminaryEngineeringCalculatorTests(unittest.TestCase):
    def test_calculates_drive_stop_and_energy_without_approval(self):
        result = calculate(VALID)
        self.assertEqual(result["status"], "PRELIMINARY_MODEL_ONLY")
        self.assertFalse(result["release_authorized"])
        self.assertGreater(result["drive"]["wheel_torque_each_nm_with_user_margin"], 0)
        self.assertAlmostEqual(result["stopping"]["total_idealized_stopping_distance_m"], 0.135)
        self.assertAlmostEqual(result["energy"]["usable_energy_wh_from_user_fraction"], 96.0)
        self.assertAlmostEqual(result["energy"]["idealized_runtime_h_at_user_average_power"], 3.2)

    def test_missing_input_is_rejected(self):
        data = dict(VALID)
        del data["loaded_wheel_radius_m"]
        with self.assertRaises(ValueError):
            calculate(data)

    def test_non_finite_input_is_rejected(self):
        data = dict(VALID, mass_kg=float("nan"))
        with self.assertRaises(ValueError):
            calculate(data)

    def test_invalid_driven_wheel_count_is_rejected(self):
        data = dict(VALID, driven_wheels=5)
        with self.assertRaises(ValueError):
            calculate(data)

    def test_efficiency_above_one_is_rejected(self):
        data = dict(VALID, drivetrain_efficiency=1.01)
        with self.assertRaises(ValueError):
            calculate(data)

    def test_no_hidden_defaults(self):
        with self.assertRaises(ValueError):
            calculate({})


if __name__ == "__main__":
    unittest.main()
