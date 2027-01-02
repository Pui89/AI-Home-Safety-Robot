import unittest

from pui89_home.persistent_event_assessment import evaluate_persistent_deviation


NOW = "2026-12-31T12:10:00Z"


def sample(minute, value=31.0, **overrides):
    item = {
        "timestamp": f"2026-12-31T12:{minute:02d}:00Z",
        "metric": "temperature",
        "unit": "degC",
        "zone_id": "living-room",
        "value": value,
        "quality": 0.95,
        "sensor_id": "TEMP-01",
        "sensor_state": "HEALTHY",
        "calibration_state": "CURRENT",
        "evidence_ref": f"synthetic://temperature/{minute}",
    }
    item.update(overrides)
    return item


def evaluate(observations, **overrides):
    args = {
        "metric": "temperature",
        "unit": "degC",
        "zone_id": "living-room",
        "direction": "above",
        "threshold": 30.0,
        "minimum_consecutive": 3,
        "minimum_duration_seconds": 120,
        "maximum_gap_seconds": 90,
        "maximum_age_seconds": 300,
        "minimum_quality": 0.8,
        "now": NOW,
    }
    args.update(overrides)
    return evaluate_persistent_deviation(observations, **args)


class PersistentEventAssessmentTests(unittest.TestCase):
    def test_persistent_run_becomes_informational_candidate_only(self):
        result = evaluate([sample(5), sample(6), sample(7)])
        self.assertEqual(result["state"], "PERSISTENT_DEVIATION_CANDIDATE")
        self.assertEqual(result["consecutive_count"], 3)
        self.assertEqual(result["evidence_refs"], [
            "synthetic://temperature/5", "synthetic://temperature/6",
            "synthetic://temperature/7"])
        self.assertFalse(result["diagnostic_authority"])
        self.assertFalse(result["certified_alarm_authority"])
        self.assertFalse(result["actuation_authority"])

    def test_insufficient_consecutive_samples_remain_pending(self):
        result = evaluate([sample(7), sample(8)])
        self.assertEqual(result["state"], "PENDING_CONFIRMATION")

    def test_insufficient_persistence_duration_remains_pending(self):
        result = evaluate([sample(8), sample(9), sample(10)], minimum_duration_seconds=180)
        self.assertEqual(result["state"], "PENDING_CONFIRMATION")
        self.assertEqual(result["duration_seconds"], 120)

    def test_latest_return_inside_threshold_clears_old_excursion(self):
        result = evaluate([sample(5), sample(6), sample(8), sample(9, 29.0)])
        self.assertEqual(result["state"], "WITHIN_CONFIGURED_THRESHOLD_NOT_SAFETY")

    def test_below_direction_uses_lower_threshold(self):
        result = evaluate(
            [sample(5, 10), sample(6, 9), sample(7, 8)],
            direction="below", threshold=12.0)
        self.assertEqual(result["state"], "PERSISTENT_DEVIATION_CANDIDATE")

    def test_stale_latest_observation_holds(self):
        result = evaluate([sample(1), sample(2), sample(3)], now="2026-12-31T12:10:00Z",
                          maximum_age_seconds=60)
        self.assertEqual(result["state"], "HOLD")
        self.assertIn("latest_observation_stale_or_future", result["reasons"])

    def test_future_timestamp_holds(self):
        result = evaluate([sample(8), sample(9), sample(11)], now="2026-12-31T12:10:00Z")
        self.assertEqual(result["state"], "HOLD")

    def test_duplicate_or_reversed_timestamps_hold(self):
        self.assertEqual(evaluate([sample(8), sample(8), sample(9)])["state"], "HOLD")
        self.assertEqual(evaluate([sample(9), sample(8), sample(10)])["state"], "HOLD")

    def test_excessive_gap_inside_latest_run_holds(self):
        result = evaluate([sample(5), sample(6), sample(9)])
        self.assertEqual(result["state"], "HOLD")
        self.assertIn("latest_deviation_run_contains_excessive_gap", result["reasons"])

    def test_low_quality_unhealthy_or_uncalibrated_input_holds(self):
        self.assertEqual(evaluate([sample(5), sample(6), sample(7, quality=0.2)])["state"], "HOLD")
        self.assertEqual(evaluate([sample(5), sample(6), sample(7, sensor_state="FAULT")])["state"], "HOLD")
        self.assertEqual(evaluate([sample(5), sample(6), sample(7, calibration_state="DUE")])["state"], "HOLD")

    def test_scope_or_evidence_mismatch_holds(self):
        self.assertEqual(evaluate([sample(5), sample(6), sample(7, zone_id="bedroom")])["state"], "HOLD")
        self.assertEqual(evaluate([sample(5), sample(6), sample(7, evidence_ref=" ")])["state"], "HOLD")

    def test_schema_extra_fields_are_rejected(self):
        self.assertEqual(evaluate([sample(5), sample(6), sample(7, raw_frame="forbidden")])["state"], "HOLD")

    def test_invalid_configuration_holds(self):
        self.assertEqual(evaluate([sample(5)], direction="sideways")["state"], "HOLD")
        self.assertEqual(evaluate([sample(5)], minimum_consecutive=1)["state"], "HOLD")
        self.assertEqual(evaluate([sample(5)], threshold=float("nan"))["state"], "HOLD")
        self.assertEqual(evaluate([sample(5)], maximum_gap_seconds=0)["state"], "HOLD")

    def test_boolean_and_extremely_large_integer_values_hold(self):
        self.assertEqual(evaluate([sample(5), sample(6), sample(7, value=True)])["state"], "HOLD")
        self.assertEqual(evaluate([sample(5), sample(6), sample(7, value=10 ** 10000)])["state"], "HOLD")

    def test_missing_input_and_naive_clock_hold(self):
        self.assertEqual(evaluate([])["state"], "HOLD")
        self.assertEqual(evaluate([sample(5)], now="2026-12-31T12:10:00")["state"], "HOLD")


if __name__ == "__main__":
    unittest.main()
