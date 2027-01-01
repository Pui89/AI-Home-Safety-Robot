"""Adversarial boundary tests for AI HOME observation contracts.

These tests exercise malformed metadata and numeric edge cases only. They do
not authenticate sensors, validate calibration, or establish physical safety.
"""
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from pui89_home.observation import SensorObservation, assess_observation


NOW = datetime(2027, 1, 1, 0, 0, tzinfo=timezone.utc)


def observation(**overrides):
    values = dict(
        sample_id="sample-001",
        sensor_id="sensor-001",
        source_ref="fixture",
        unit="degC",
        observed_at="2027-01-01T00:00:00+00:00",
        received_at="2027-01-01T00:00:00+00:00",
        value=25.0,
        uncertainty=0.2,
        sensor_healthy=True,
        calibration_valid=True,
        provenance_verified=True,
    )
    values.update(overrides)
    return SensorObservation(**values)


class AdversarialObservationBoundaryTests(unittest.TestCase):
    def assess(self, obs=None, **kwargs):
        return assess_observation(
            observation() if obs is None else obs,
            now=kwargs.get("now", NOW),
            max_age_seconds=kwargs.get("max_age_seconds", 2.0),
        )

    def test_extremely_large_integer_value_holds_without_overflow(self):
        result = self.assess(observation(value=10 ** 10000))
        self.assertEqual(result.status, "HOLD")
        self.assertIn("value_not_finite_numeric", result.reasons)

    def test_extremely_large_integer_uncertainty_holds_without_overflow(self):
        result = self.assess(observation(uncertainty=10 ** 10000))
        self.assertEqual(result.status, "HOLD")
        self.assertIn("uncertainty_invalid", result.reasons)

    def test_extremely_large_integer_max_age_holds_without_overflow(self):
        result = self.assess(max_age_seconds=10 ** 10000)
        self.assertEqual(result.status, "HOLD")
        self.assertIn("max_age_invalid", result.reasons)

    def test_boolean_max_age_is_not_accepted_as_number(self):
        result = self.assess(max_age_seconds=True)
        self.assertEqual(result.status, "HOLD")
        self.assertIn("max_age_invalid", result.reasons)

    def test_infinite_max_age_holds(self):
        result = self.assess(max_age_seconds=float("inf"))
        self.assertEqual(result.status, "HOLD")

    def test_string_value_holds(self):
        result = self.assess(observation(value="25"))
        self.assertIn("value_not_finite_numeric", result.reasons)

    def test_boolean_uncertainty_holds(self):
        result = self.assess(observation(uncertainty=True))
        self.assertIn("uncertainty_invalid", result.reasons)

    def test_non_string_identifiers_hold(self):
        result = self.assess(observation(sensor_id=123))
        self.assertIn("sensor_id_missing", result.reasons)

    def test_whitespace_only_source_reference_holds(self):
        result = self.assess(observation(source_ref="   "))
        self.assertIn("source_ref_missing", result.reasons)

    def test_non_string_timestamp_holds_without_exception(self):
        result = self.assess(observation(observed_at=123))
        self.assertIn("observed_at_missing", result.reasons)

    def test_non_string_received_timestamp_holds_without_exception(self):
        result = self.assess(observation(received_at=None))
        self.assertIn("received_at_missing", result.reasons)

    def test_naive_now_holds_without_exception(self):
        result = self.assess(now=datetime(2027, 1, 1))
        self.assertIn("now_timezone_missing", result.reasons)

    def test_wrong_record_type_holds_without_exception(self):
        result = self.assess(obs={"sensor_id": "sensor-001"})
        self.assertEqual(result.status, "HOLD")
        self.assertIn("invalid_observation_type", result.reasons)

    def test_false_declared_health_flag_holds(self):
        result = self.assess(observation(sensor_healthy=False))
        self.assertIn("sensor_healthy_not_verified", result.reasons)

    def test_false_declared_calibration_flag_holds(self):
        result = self.assess(observation(calibration_valid=False))
        self.assertIn("calibration_valid_not_verified", result.reasons)

    def test_false_declared_provenance_flag_holds(self):
        result = self.assess(observation(provenance_verified=False))
        self.assertIn("provenance_verified_not_verified", result.reasons)

    def test_valid_record_remains_review_only(self):
        result = self.assess()
        self.assertEqual(result.status, "ELIGIBLE_FOR_HUMAN_REVIEW")
        self.assertTrue(result.eligible_for_human_review)
        self.assertFalse(result.execution_authority)


if __name__ == "__main__":
    unittest.main()
