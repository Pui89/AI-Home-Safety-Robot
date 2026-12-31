"""Tests for AI HOME runtime delivery, navigation and battery contracts."""
import math
import unittest

from pui89_home.runtime_contracts import (
    BatteryLimits, BatteryTelemetry, DeliveryState, NavigationEvidence,
    NavigationGateState, RetryPolicy, evaluate_charge_gate,
    evaluate_delivery_attempt, evaluate_navigation_gate,
)


class DeliveryContractTests(unittest.TestCase):
    def test_offline_queue_does_not_consume_attempt(self):
        r = evaluate_delivery_attempt(0, transport_available=False, receipt_received=False)
        self.assertEqual(r.state, DeliveryState.QUEUED_OFFLINE)
        self.assertEqual(r.attempts_consumed, 0)
        self.assertFalse(r.delivery_confirmed)

    def test_receipt_confirms_delivery(self):
        r = evaluate_delivery_attempt(1, transport_available=True, receipt_received=True)
        self.assertEqual(r.state, DeliveryState.DELIVERED)
        self.assertTrue(r.delivery_confirmed)

    def test_missing_receipt_schedules_retry(self):
        r = evaluate_delivery_attempt(1, transport_available=True, receipt_received=False)
        self.assertEqual(r.state, DeliveryState.RETRY_WAIT)
        self.assertEqual(r.attempts_consumed, 2)
        self.assertEqual(r.retry_after_seconds, 10.0)

    def test_retry_limit_dead_letters(self):
        r = evaluate_delivery_attempt(4, transport_available=True, receipt_received=False,
                                      policy=RetryPolicy(max_attempts=5))
        self.assertEqual(r.state, DeliveryState.DEAD_LETTER)

    def test_permanent_failure_dead_letters(self):
        r = evaluate_delivery_attempt(1, transport_available=True, receipt_received=False,
                                      permanent_failure=True)
        self.assertEqual(r.state, DeliveryState.DEAD_LETTER)

    def test_backoff_is_bounded(self):
        p = RetryPolicy(max_attempts=8, base_delay_seconds=2, max_delay_seconds=10)
        self.assertEqual(p.delay_for_attempt(1), 2)
        self.assertEqual(p.delay_for_attempt(4), 10)
        self.assertEqual(p.delay_for_attempt(8), 10)
    def test_extreme_attempt_number_saturates_without_huge_exponent(self):
        p = RetryPolicy(max_attempts=8, base_delay_seconds=2, max_delay_seconds=10)
        self.assertEqual(p.delay_for_attempt(10**9), 10)

    def test_tiny_base_delay_with_large_valid_exponent_does_not_overflow(self):
        p = RetryPolicy(base_delay_seconds=1e-300, max_delay_seconds=1e300)
        actual = p.delay_for_attempt(1500)
        self.assertTrue(math.isfinite(actual))
        self.assertEqual(actual, math.ldexp(1e-300, 1499))

    def test_tiny_base_delay_saturates_at_maximum(self):
        p = RetryPolicy(base_delay_seconds=1e-300, max_delay_seconds=1e300)
        self.assertEqual(p.delay_for_attempt(2000), 1e300)

    def test_unrepresentably_large_retry_delays_fail_closed(self):
        huge = 10 ** 10000
        with self.assertRaisesRegex(ValueError, "retry_delays_must_be_positive_finite"):
            RetryPolicy(base_delay_seconds=huge, max_delay_seconds=huge)

    def test_invalid_retry_policy_object_rejected(self):
        with self.assertRaisesRegex(ValueError, "retry_policy_invalid"):
            evaluate_delivery_attempt(0, transport_available=False,
                receipt_received=False, policy=None)

    def test_invalid_attempt_rejected(self):
        with self.assertRaises(ValueError):
            evaluate_delivery_attempt(-1, transport_available=False, receipt_received=False)

    def test_receipt_without_transport_rejected(self):
        with self.assertRaises(ValueError):
            evaluate_delivery_attempt(1, transport_available=False, receipt_received=True)


class NavigationContractTests(unittest.TestCase):
    def good(self):
        return NavigationEvidence(True, True, True, True, True, True, True, True)

    def test_all_preconditions_only_ready_for_human_enable(self):
        r = evaluate_navigation_gate(self.good())
        self.assertEqual(r.state, NavigationGateState.READY_FOR_HUMAN_ENABLE)
        self.assertFalse(r.motor_command_authorized)

    def test_each_failed_precondition_forces_safe_hold(self):
        fields = (
            "sensor_data_fresh", "localization_valid", "obstacle_path_clear",
            "e_stop_released", "independent_motor_disable_released",
            "battery_within_operating_limits", "communications_healthy",
            "operator_enable_present",
        )
        for field in fields:
            with self.subTest(field=field):
                values = self.good().__dict__.copy()
                values[field] = False
                r = evaluate_navigation_gate(NavigationEvidence(**values))
                self.assertEqual(r.state, NavigationGateState.SAFE_HOLD)
                self.assertFalse(r.motor_command_authorized)

    def test_non_boolean_evidence_fails_closed(self):
        values = self.good().__dict__.copy()
        values["e_stop_released"] = 1
        r = evaluate_navigation_gate(NavigationEvidence(**values))
        self.assertEqual(r.state, NavigationGateState.SAFE_HOLD)

    def test_invalid_object_fails_closed(self):
        self.assertEqual(evaluate_navigation_gate(None).state, NavigationGateState.SAFE_HOLD)


class BatteryContractTests(unittest.TestCase):
    def limits(self):
        return BatteryLimits(10, 15, 0, 45, 5, 5, 95)

    def good(self):
        return BatteryTelemetry(12, 25, 2, 60, 1, "NORMAL", False, True, True)

    def test_good_telemetry_only_passes_software_preconditions(self):
        r = evaluate_charge_gate(self.good(), limits=self.limits())
        self.assertTrue(r.ready_for_independent_interlock)
        self.assertFalse(r.charge_enable_authorized)

    def test_stale_telemetry_holds(self):
        x = self.good().__dict__.copy()
        x["observed_age_seconds"] = 11
        self.assertFalse(evaluate_charge_gate(BatteryTelemetry(**x), limits=self.limits()).ready_for_independent_interlock)

    def test_bms_fault_holds(self):
        x = self.good().__dict__.copy()
        x["bms_fault"] = True
        self.assertFalse(evaluate_charge_gate(BatteryTelemetry(**x), limits=self.limits()).ready_for_independent_interlock)

    def test_unknown_bms_state_holds(self):
        x = self.good().__dict__.copy()
        x["bms_state"] = "UNKNOWN"
        self.assertFalse(evaluate_charge_gate(BatteryTelemetry(**x), limits=self.limits()).ready_for_independent_interlock)

    def test_voltage_temperature_current_and_soc_limits(self):
        changes = (
            ("voltage_v", 16), ("temperature_c", 50),
            ("charge_current_a", 6), ("state_of_charge_pct", 99),
        )
        for key, value in changes:
            with self.subTest(key=key):
                x = self.good().__dict__.copy()
                x[key] = value
                self.assertFalse(evaluate_charge_gate(BatteryTelemetry(**x), limits=self.limits()).ready_for_independent_interlock)

    def test_missing_dock_or_interlock_holds(self):
        for key in ("dock_present", "charger_interlock_ok"):
            with self.subTest(key=key):
                x = self.good().__dict__.copy()
                x[key] = False
                self.assertFalse(evaluate_charge_gate(BatteryTelemetry(**x), limits=self.limits()).ready_for_independent_interlock)

    def test_unrepresentably_large_battery_values_fail_closed(self):
        huge = 10 ** 10000
        limits = BatteryLimits(10, 20, 0, 50, 5)
        telemetry = BatteryTelemetry(huge, 25, 1, 50, 1, "NORMAL", False, True, True)
        result = evaluate_charge_gate(telemetry, limits=limits)
        self.assertFalse(result.ready_for_independent_interlock)
        self.assertIn("battery_numeric_evidence_invalid", result.reasons)

    def test_invalid_limits_rejected(self):
        with self.assertRaises(ValueError):
            BatteryLimits(15, 10, 0, 45, 5)


if __name__ == "__main__":
    unittest.main()
