import unittest
from datetime import datetime, timezone, timedelta

from pui89_home.observation import SensorObservation, assess_observation


NOW = datetime(2026, 12, 31, 12, 0, tzinfo=timezone.utc)


def valid_observation(**overrides):
    values = {
        "sample_id": "SAMPLE-001", "sensor_id": "SENSOR-001",
        "source_ref": "evidence://sensor/001", "unit": "degC",
        "observed_at": "2026-12-31T11:59:00Z",
        "received_at": "2026-12-31T11:59:01Z", "value": 22.5,
        "uncertainty": 0.2, "sensor_healthy": True,
        "calibration_valid": True, "provenance_verified": True,
    }
    values.update(overrides)
    return SensorObservation(**values)


class ObservationContractTests(unittest.TestCase):
    def test_valid_observation_is_human_review_only(self):
        r = assess_observation(valid_observation(), now=NOW, max_age_seconds=120)
        self.assertEqual(r.status, "ELIGIBLE_FOR_HUMAN_REVIEW")
        self.assertTrue(r.eligible_for_human_review)
        self.assertFalse(r.execution_authority)

    def test_stale_observation_holds(self):
        o = valid_observation(observed_at="2026-12-31T11:00:00Z")
        self.assertEqual(assess_observation(o, now=NOW, max_age_seconds=30).status, "HOLD")

    def test_future_observation_holds(self):
        o = valid_observation(observed_at="2026-12-31T12:01:00Z")
        self.assertEqual(assess_observation(o, now=NOW, max_age_seconds=120).status, "HOLD")

    def test_received_before_observed_holds(self):
        o = valid_observation(received_at="2026-12-31T11:58:00Z")
        self.assertEqual(assess_observation(o, now=NOW, max_age_seconds=120).status, "HOLD")

    def test_unverified_provenance_holds(self):
        o = valid_observation(provenance_verified=False)
        self.assertEqual(assess_observation(o, now=NOW, max_age_seconds=120).status, "HOLD")

    def test_uncalibrated_sensor_holds(self):
        o = valid_observation(calibration_valid=False)
        self.assertEqual(assess_observation(o, now=NOW, max_age_seconds=120).status, "HOLD")

    def test_unhealthy_sensor_holds(self):
        o = valid_observation(sensor_healthy=False)
        self.assertEqual(assess_observation(o, now=NOW, max_age_seconds=120).status, "HOLD")

    def test_boolean_measurement_is_not_numeric(self):
        o = valid_observation(value=True)
        self.assertEqual(assess_observation(o, now=NOW, max_age_seconds=120).status, "HOLD")

    def test_negative_uncertainty_holds(self):
        o = valid_observation(uncertainty=-0.1)
        self.assertEqual(assess_observation(o, now=NOW, max_age_seconds=120).status, "HOLD")

    def test_naive_now_holds(self):
        self.assertEqual(assess_observation(valid_observation(),
            now=datetime(2026, 12, 31, 12, 0), max_age_seconds=120).status, "HOLD")

    def test_negative_age_limit_holds(self):
        self.assertEqual(assess_observation(valid_observation(), now=NOW,
            max_age_seconds=-1).status, "HOLD")

    def test_extremely_large_integer_measurements_fail_closed(self):
        for field in ("value", "uncertainty"):
            with self.subTest(field=field):
                o = valid_observation(**{field: 10 ** 10000})
                self.assertEqual(assess_observation(o, now=NOW, max_age_seconds=120).status, "HOLD")

    def test_extremely_large_integer_age_limit_fails_closed(self):
        self.assertEqual(assess_observation(valid_observation(), now=NOW,
            max_age_seconds=10 ** 10000).status, "HOLD")

    def test_non_observation_input_holds(self):
        self.assertEqual(assess_observation({}, now=NOW, max_age_seconds=120).status, "HOLD")


if __name__ == "__main__":
    unittest.main()
