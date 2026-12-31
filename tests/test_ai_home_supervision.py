"""Synthetic regression tests for AI HOME supervision reference logic."""
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from pui89_home.observation import SensorObservation
from pui89_home.supervision import (
    assess_calibration_status, assess_environmental_change, assess_heartbeat,
    assess_sensor_agreement, assess_startup_self_check,
)

NOW = datetime(2027, 1, 1, tzinfo=timezone.utc)


def reading(sensor_id, value, **overrides):
    fields = dict(
        sample_id=f"sample-{sensor_id}", sensor_id=sensor_id,
        source_ref="synthetic-test-fixture", unit="degC",
        observed_at="2027-01-01T00:00:00+00:00",
        received_at="2027-01-01T00:00:00+00:00",
        value=value, uncertainty=0.1, sensor_healthy=True,
        calibration_valid=True, provenance_verified=True,
    )
    fields.update(overrides)
    return SensorObservation(**fields)


class SensorAgreementTests(unittest.TestCase):
    def assess(self, readings, tolerance=0.5):
        return assess_sensor_agreement(readings, now=NOW, max_age_seconds=2,
                                       maximum_absolute_difference=tolerance)

    def test_matching_readings_are_reviewable_not_truth(self):
        result = self.assess([reading("a", 20.0), reading("b", 20.2)])
        self.assertEqual(result.status, "SENSOR_AGREEMENT_FOR_HUMAN_REVIEW")
        self.assertFalse(result.execution_authority)

    def test_disagreement_is_explicit(self):
        result = self.assess([reading("a", 20.0), reading("b", 22.0)])
        self.assertEqual(result.status, "SENSOR_DISAGREEMENT_REVIEW_REQUIRED")
        self.assertAlmostEqual(result.measured_value, 2.0)

    def test_single_reading_holds(self):
        self.assertEqual(self.assess([reading("a", 20)]).status, "HOLD")

    def test_mixed_units_hold(self):
        self.assertEqual(self.assess([reading("a", 20),
                                     reading("b", 68, unit="degF")]).status, "HOLD")

    def test_stale_reading_holds(self):
        result = self.assess([reading("a", 20), reading(
            "b", 20, observed_at="2026-12-31T23:00:00+00:00",
            received_at="2026-12-31T23:00:00+00:00")])
        self.assertEqual(result.status, "HOLD")

    def test_uncalibrated_reading_holds(self):
        self.assertEqual(self.assess([reading("a", 20),
                                      reading("b", 20, calibration_valid=False)]).status, "HOLD")

    def test_invalid_tolerance_holds(self):
        result = assess_sensor_agreement([reading("a", 20), reading("b", 20)],
                                         now=NOW, max_age_seconds=2,
                                         maximum_absolute_difference=float("nan"))
        self.assertEqual(result.status, "HOLD")

    def test_missing_tolerance_holds_without_exception(self):
        result = assess_sensor_agreement([reading("a", 20), reading("b", 20)],
                                         now=NOW, max_age_seconds=2,
                                         maximum_absolute_difference=None)
        self.assertEqual(result.status, "HOLD")

    def test_non_string_unit_holds_without_exception(self):
        result = self.assess([reading("a", 20, unit=[]), reading("b", 20)])
        self.assertEqual(result.status, "HOLD")

    def test_duplicate_sensor_identity_holds(self):
        result = self.assess([reading("same", 20), reading("same", 20)])
        self.assertEqual(result.status, "HOLD")
        self.assertIn("independent_sensor_ids_required", result.reasons)

    def test_invalid_observation_type_holds_without_exception(self):
        result = self.assess([reading("a", 20), None])
        self.assertEqual(result.status, "HOLD")

    def test_finite_extreme_readings_with_overflowing_spread_hold(self):
        result = self.assess([reading("a", -1.7e308), reading("b", 1.7e308)])
        self.assertEqual(result.status, "HOLD")
        self.assertIn("reading_spread_invalid", result.reasons)


class CalibrationStatusTests(unittest.TestCase):
    def test_calibration_current(self):
        result = assess_calibration_status(
            last_calibrated_at="2026-12-01T00:00:00+00:00",
            calibration_due_at="2027-02-01T00:00:00+00:00", now=NOW)
        self.assertEqual(result.status, "CALIBRATION_CURRENT_FOR_REVIEW")

    def test_calibration_due(self):
        result = assess_calibration_status(
            last_calibrated_at="2026-11-01T00:00:00+00:00",
            calibration_due_at="2026-12-01T00:00:00+00:00", now=NOW)
        self.assertEqual(result.status, "CALIBRATION_DUE")

    def test_missing_timezone_holds(self):
        result = assess_calibration_status(
            last_calibrated_at="2026-12-01T00:00:00",
            calibration_due_at="2027-02-01T00:00:00+00:00", now=NOW)
        self.assertEqual(result.status, "HOLD")

    def test_due_before_last_calibration_holds(self):
        result = assess_calibration_status(
            last_calibrated_at="2026-12-01T00:00:00+00:00",
            calibration_due_at="2026-11-01T00:00:00+00:00", now=NOW)
        self.assertEqual(result.status, "HOLD")


class HeartbeatTests(unittest.TestCase):
    def test_fresh_heartbeat_is_not_watchdog_proof(self):
        result = assess_heartbeat(last_heartbeat_at="2027-01-01T00:00:00+00:00",
                                  now=NOW, maximum_age_seconds=1)
        self.assertEqual(result.status, "HEARTBEAT_FRESH_NOT_WATCHDOG_VERIFIED")
        self.assertFalse(result.execution_authority)

    def test_stale_heartbeat_requires_safe_hold(self):
        result = assess_heartbeat(last_heartbeat_at="2026-12-31T23:59:00+00:00",
                                  now=NOW, maximum_age_seconds=1)
        self.assertEqual(result.status, "SAFE_HOLD_REQUIRED")

    def test_future_heartbeat_holds(self):
        result = assess_heartbeat(last_heartbeat_at="2027-01-01T00:00:01+00:00",
                                  now=NOW, maximum_age_seconds=1)
        self.assertEqual(result.status, "HOLD")

    def test_missing_heartbeat_timeout_holds_without_exception(self):
        result = assess_heartbeat(last_heartbeat_at="2027-01-01T00:00:00+00:00",
                                  now=NOW, maximum_age_seconds=None)
        self.assertEqual(result.status, "HOLD")


class EnvironmentalChangeTests(unittest.TestCase):
    def test_change_threshold_requests_review(self):
        result = assess_environmental_change(baseline_value=20, current_value=22,
                                             threshold=2)
        self.assertEqual(result.status, "CHANGE_REVIEW_REQUIRED")

    def test_below_threshold_is_not_safety_clearance(self):
        result = assess_environmental_change(baseline_value=20, current_value=21,
                                             threshold=2)
        self.assertEqual(result.status, "NO_CONFIGURED_CHANGE_TRIGGER")
        self.assertFalse(result.execution_authority)

    def test_negative_baseline_is_supported(self):
        result = assess_environmental_change(baseline_value=-10, current_value=-7,
                                             threshold=2)
        self.assertEqual(result.status, "CHANGE_REVIEW_REQUIRED")

    def test_crossing_zero_uses_signed_values(self):
        result = assess_environmental_change(baseline_value=-10, current_value=10,
                                             threshold=5)
        self.assertEqual(result.status, "CHANGE_REVIEW_REQUIRED")
        self.assertEqual(result.measured_value, 20.0)

    def test_finite_extreme_values_with_overflowing_delta_hold(self):
        result = assess_environmental_change(baseline_value=-1.7e308,
                                             current_value=1.7e308, threshold=1)
        self.assertEqual(result.status, "HOLD")
        self.assertIn("environmental_difference_invalid", result.reasons)

    def test_nan_is_rejected(self):
        self.assertEqual(assess_environmental_change(
            baseline_value=20, current_value=float("nan"), threshold=1).status, "HOLD")

    def test_boolean_values_are_rejected(self):
        self.assertEqual(assess_environmental_change(
            baseline_value=True, current_value=20, threshold=1).status, "HOLD")


class StartupSelfCheckTests(unittest.TestCase):
    def complete_checks(self):
        from pui89_home.supervision import REQUIRED_SOFTWARE_STARTUP_CHECKS
        return {name: True for name in REQUIRED_SOFTWARE_STARTUP_CHECKS}

    def test_complete_required_checks_still_require_hardware_authority(self):
        result = assess_startup_self_check(self.complete_checks())
        self.assertEqual(result.status, "SOFTWARE_SELF_CHECK_COMPLETE_HARDWARE_AUTHORITY_REQUIRED")
        self.assertFalse(result.execution_authority)

    def test_missing_required_check_holds(self):
        checks = self.complete_checks()
        checks.pop("privacy_interface")
        result = assess_startup_self_check(checks)
        self.assertEqual(result.status, "HOLD")
        self.assertIn("self_check_missing:privacy_interface", result.reasons)

    def test_any_failed_check_holds(self):
        checks = self.complete_checks()
        checks["sensor_inventory"] = False
        self.assertEqual(assess_startup_self_check(checks).status, "HOLD")

    def test_empty_check_set_holds(self):
        self.assertEqual(assess_startup_self_check({}).status, "HOLD")

    def test_unknown_check_name_holds(self):
        checks = self.complete_checks()
        checks["unreviewed_override"] = True
        result = assess_startup_self_check(checks)
        self.assertEqual(result.status, "HOLD")
        self.assertIn("self_check_unknown:unreviewed_override", result.reasons)

    def test_unknown_failed_check_also_holds(self):
        checks = self.complete_checks()
        checks["unreviewed_override"] = False
        result = assess_startup_self_check(checks)
        self.assertEqual(result.status, "HOLD")
        self.assertIn("self_check_unknown:unreviewed_override", result.reasons)

    def test_non_string_extra_check_name_holds(self):
        checks = self.complete_checks()
        checks[7] = True
        result = assess_startup_self_check(checks)
        self.assertEqual(result.status, "HOLD")
        self.assertIn("self_check_name_invalid", result.reasons)


if __name__ == "__main__":
    unittest.main()
