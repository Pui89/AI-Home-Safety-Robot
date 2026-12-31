"""Synthetic regression tests for the MFR-071 timestamp sync reference."""
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from pui89_home.observation import SensorObservation
from pui89_home.time_sync import assess_timestamp_synchronisation


NOW = datetime(2027, 1, 1, 0, 0, 1, tzinfo=timezone.utc)


def observation(sensor_id: str, observed_at: str, **overrides):
    fields = dict(
        sample_id=f"sample-{sensor_id}",
        sensor_id=sensor_id,
        source_ref="synthetic-time-sync-fixture",
        unit="degC",
        observed_at=observed_at,
        received_at=NOW.isoformat(),
        value=20.0,
        uncertainty=0.1,
        sensor_healthy=True,
        calibration_valid=True,
        provenance_verified=True,
    )
    fields.update(overrides)
    return SensorObservation(**fields)


class TimestampSynchronisationTests(unittest.TestCase):
    def assess(self, observations, **overrides):
        options = dict(
            now=NOW,
            max_age_seconds=5,
            maximum_skew_seconds=0.25,
        )
        options.update(overrides)
        return assess_timestamp_synchronisation(observations, **options)

    def test_within_limit_is_review_only_not_clock_accuracy_proof(self):
        result = self.assess([
            observation("sensor-a", "2027-01-01T00:00:00+00:00"),
            observation("sensor-b", "2027-01-01T00:00:00.200000+00:00"),
        ])
        self.assertEqual(
            result.status, "TIMESTAMPS_WITHIN_CONFIGURED_SKEW_FOR_REVIEW"
        )
        self.assertAlmostEqual(result.measured_skew_seconds, 0.2)
        self.assertFalse(result.execution_authority)
        self.assertIn("hardware_clock_accuracy_not_verified", result.reasons[0])

    def test_skew_above_limit_requests_review(self):
        result = self.assess([
            observation("sensor-a", "2027-01-01T00:00:00+00:00"),
            observation("sensor-b", "2027-01-01T00:00:00.500000+00:00"),
        ])
        self.assertEqual(result.status, "CLOCK_SKEW_REVIEW_REQUIRED")
        self.assertAlmostEqual(result.measured_skew_seconds, 0.5)

    def test_exact_limit_is_within_configured_skew(self):
        result = self.assess([
            observation("sensor-a", "2027-01-01T00:00:00+00:00"),
            observation("sensor-b", "2027-01-01T00:00:00.250000+00:00"),
        ])
        self.assertEqual(
            result.status, "TIMESTAMPS_WITHIN_CONFIGURED_SKEW_FOR_REVIEW"
        )

    def test_single_observation_holds(self):
        result = self.assess([observation("sensor-a", "2027-01-01T00:00:00+00:00")])
        self.assertEqual(result.status, "HOLD")

    def test_duplicate_sensor_identity_holds(self):
        result = self.assess([
            observation("sensor-a", "2027-01-01T00:00:00+00:00"),
            observation("sensor-a", "2027-01-01T00:00:00.100000+00:00"),
        ])
        self.assertEqual(result.status, "HOLD")
        self.assertIn("independent_sensor_ids_required", result.reasons)

    def test_case_or_whitespace_variant_of_sensor_identity_holds(self):
        for duplicate in (" SENSOR-A ", "SENSOR-A"):
            with self.subTest(duplicate=duplicate):
                result = self.assess([
                    observation("sensor-a", "2027-01-01T00:00:00+00:00"),
                    observation(duplicate, "2027-01-01T00:00:00.100000+00:00"),
                ])
                self.assertEqual(result.status, "HOLD")
                self.assertIn("independent_sensor_ids_required", result.reasons)

    def test_stale_or_future_observation_holds(self):
        stale = observation(
            "sensor-a", "2026-12-31T23:00:00+00:00",
            received_at="2026-12-31T23:00:00+00:00",
        )
        current = observation("sensor-b", "2027-01-01T00:00:00+00:00")
        self.assertEqual(self.assess([stale, current]).status, "HOLD")
        future = observation(
            "sensor-a", "2027-01-01T00:00:02+00:00",
            received_at="2027-01-01T00:00:02+00:00",
        )
        self.assertEqual(self.assess([future, current]).status, "HOLD")

    def test_unhealthy_or_unproven_observation_holds(self):
        bad = observation(
            "sensor-a", "2027-01-01T00:00:00+00:00",
            sensor_healthy=False,
        )
        good = observation("sensor-b", "2027-01-01T00:00:00+00:00")
        self.assertEqual(self.assess([bad, good]).status, "HOLD")

    def test_invalid_thresholds_hold(self):
        readings = [
            observation("sensor-a", "2027-01-01T00:00:00+00:00"),
            observation("sensor-b", "2027-01-01T00:00:00+00:00"),
        ]
        for value in (True, -1, float("nan"), float("inf"), 10**1000, None):
            with self.subTest(value=value):
                self.assertEqual(
                    self.assess(readings, maximum_skew_seconds=value).status,
                    "HOLD",
                )

    def test_naive_now_holds(self):
        result = self.assess(
            [observation("sensor-a", "2027-01-01T00:00:00+00:00"),
             observation("sensor-b", "2027-01-01T00:00:00+00:00")],
            now=datetime(2027, 1, 1),
        )
        self.assertEqual(result.status, "HOLD")


if __name__ == "__main__":
    unittest.main()
