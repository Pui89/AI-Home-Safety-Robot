"""Synthetic-only tests for the AI HOME power telemetry guard."""
import unittest

from pui89_home.power_telemetry_guard import PowerLimits, PowerReadings, evaluate_power_telemetry


def synthetic_limits(**overrides):
    values = dict(
        min_pack_voltage_v=12.0, max_pack_voltage_v=16.8,
        max_charge_current_a=2.0, max_discharge_current_a=5.0,
        min_cell_voltage_v=3.0, max_cell_voltage_v=4.2,
        max_cell_imbalance_v=0.1, max_battery_temp_c=45.0,
        max_electronics_temp_c=70.0, evidence_status="SYNTHETIC_TEST_ONLY",
        evidence_ref="synthetic-test-vector-only",
    )
    values.update(overrides)
    return PowerLimits(**values)


def nominal_readings(**overrides):
    values = dict(
        pack_voltage_v=14.8, charge_current_a=0.0, discharge_current_a=1.0,
        cell_voltages_v=(3.7, 3.7, 3.7, 3.7), battery_temp_c=25.0,
        electronics_temp_c=35.0, bms_healthy=True, charger_connected=False,
        charge_interlock_ok=True, telemetry_fresh=True,
    )
    values.update(overrides)
    return PowerReadings(**values)


class PowerTelemetryGuardTests(unittest.TestCase):
    def test_nominal_synthetic_vector_is_simulation_only(self):
        result = evaluate_power_telemetry(nominal_readings(), synthetic_limits())
        self.assertEqual(result.state, "SIMULATION_ONLY")
        self.assertEqual(result.evidence_class, "SOFTWARE_SIMULATION_ONLY")
        self.assertFalse(result.power_enable_authority)
        self.assertFalse(result.charge_enable_authority)

    def test_missing_or_unapproved_limits_fail_closed(self):
        result = evaluate_power_telemetry(nominal_readings(), synthetic_limits(evidence_status="UNVERIFIED"))
        self.assertEqual(result.state, "HOLD")
        self.assertFalse(result.power_enable_authority)

    def test_invalid_limit_order_is_rejected(self):
        result = evaluate_power_telemetry(nominal_readings(), synthetic_limits(max_pack_voltage_v=10.0))
        self.assertEqual(result.state, "HOLD")

    def test_pack_voltage_faults_are_detected(self):
        for voltage, reason in ((11.0, "pack_undervoltage"), (17.0, "pack_overvoltage")):
            with self.subTest(voltage=voltage):
                result = evaluate_power_telemetry(nominal_readings(pack_voltage_v=voltage), synthetic_limits())
                self.assertEqual(result.state, "FAULT_HOLD")
                self.assertIn(reason, result.reasons)

    def test_charge_and_discharge_overcurrent_are_detected(self):
        charge = evaluate_power_telemetry(nominal_readings(charge_current_a=2.1, charger_connected=True), synthetic_limits())
        discharge = evaluate_power_telemetry(nominal_readings(discharge_current_a=5.1), synthetic_limits())
        self.assertIn("charge_overcurrent", charge.reasons)
        self.assertIn("discharge_overcurrent", discharge.reasons)

    def test_cell_limits_and_imbalance_are_detected(self):
        result = evaluate_power_telemetry(nominal_readings(cell_voltages_v=(3.7, 3.7, 2.9, 4.3)), synthetic_limits())
        self.assertIn("cell_undervoltage", result.reasons)
        self.assertIn("cell_overvoltage", result.reasons)
        self.assertIn("cell_imbalance_exceeded", result.reasons)

    def test_battery_and_electronics_overtemperature_are_detected(self):
        result = evaluate_power_telemetry(nominal_readings(battery_temp_c=46.0, electronics_temp_c=71.0), synthetic_limits())
        self.assertIn("battery_overtemperature", result.reasons)
        self.assertIn("electronics_overtemperature", result.reasons)

    def test_bms_stale_telemetry_and_charge_interlock_faults_are_detected(self):
        result = evaluate_power_telemetry(
            nominal_readings(bms_healthy=False, telemetry_fresh=False, charger_connected=True, charge_interlock_ok=False),
            synthetic_limits(),
        )
        self.assertIn("bms_unhealthy", result.reasons)
        self.assertIn("power_telemetry_stale", result.reasons)
        self.assertIn("charge_interlock_not_confirmed", result.reasons)

    def test_charge_current_without_connected_charger_is_rejected(self):
        result = evaluate_power_telemetry(nominal_readings(charge_current_a=0.2, charger_connected=False), synthetic_limits())
        self.assertEqual(result.state, "FAULT_HOLD")
        self.assertIn("charging_current_without_charger_connection", result.reasons)

    def test_conflicting_charge_and_discharge_current_is_rejected(self):
        result = evaluate_power_telemetry(nominal_readings(charge_current_a=0.2, discharge_current_a=0.3, charger_connected=True), synthetic_limits())
        self.assertIn("charge_and_discharge_current_conflict", result.reasons)

    def test_non_finite_and_boolean_telemetry_are_rejected(self):
        for readings in (
            nominal_readings(pack_voltage_v=float("nan")),
            nominal_readings(charge_current_a=True),
            nominal_readings(cell_voltages_v=(3.7, 3.7, 3.7, float("inf"))),
        ):
            with self.subTest(readings=readings):
                result = evaluate_power_telemetry(readings, synthetic_limits())
                self.assertEqual(result.state, "HOLD")

    def test_non_boolean_power_flags_fail_closed(self):
        for readings in (
            nominal_readings(charger_connected=1),
            nominal_readings(bms_healthy="yes"),
            nominal_readings(telemetry_fresh=None),
        ):
            with self.subTest(readings=readings):
                result = evaluate_power_telemetry(readings, synthetic_limits())
                self.assertEqual(result.state, "HOLD")

    def test_finite_cell_voltages_with_overflowing_imbalance_hold(self):
        result = evaluate_power_telemetry(nominal_readings(cell_voltages_v=(-1.7e308, 1.7e308)), synthetic_limits())
        self.assertEqual(result.state, "HOLD")
        self.assertIn("cell_imbalance_out_of_numeric_range", result.reasons)
    def test_even_approved_limit_pass_never_authorises_hardware(self):
        limits = synthetic_limits(evidence_status="APPROVED", evidence_ref="controlled-datasheet-and-review-record")
        result = evaluate_power_telemetry(nominal_readings(), limits)
        self.assertEqual(result.state, "WITHIN_LIMITS_NOT_SAFETY_CERTIFIED")
        self.assertFalse(result.power_enable_authority)
        self.assertFalse(result.charge_enable_authority)


if __name__ == "__main__":
    unittest.main(verbosity=2)
