"""Contract tests for timestamped AI HOME vibration acquisition records."""
import math
import unittest

from pui89_home.vibration_record import analyze_vibration_record

NOW = "2027-01-01T12:00:00Z"


def record(**overrides):
    value = {
        "schema_version": "pui89.ai-home.vibration-window.v1",
        "sensor_id": "ACC-01", "mounting_location": "chassis-front",
        "zone_id": "living-room", "axis": "x", "measurement_mode": "ROBOT_SELF",
        "timestamp": NOW, "sample_rate_hz": 1024.0, "unit": "m/s^2",
        "sensor_state": "HEALTHY", "calibration_state": "CURRENT",
        "clipped": False, "evidence_ref": "synthetic://vibration/window-01",
        "samples": [math.sin(2 * math.pi * 32 * i / 1024) for i in range(1024)],
    }
    value.update(overrides)
    return value


def analyze(value=None, **overrides):
    args = {"now": NOW, "maximum_age_seconds": 5.0,
            "maximum_window_duration_seconds": 2.0}
    args.update(overrides)
    return analyze_vibration_record(value if value is not None else record(), **args)


class VibrationRecordTests(unittest.TestCase):
    def test_accepts_timestamped_robot_self_window(self):
        result = analyze()
        self.assertEqual(result["state"], "VIBRATION_RECORD_ACCEPTED_FOR_SOFTWARE_ANALYSIS")
        self.assertEqual(result["measurement_mode"], "ROBOT_SELF")
        self.assertEqual(result["sample_count"], 1024)
        self.assertEqual(result["unit"], "m/s^2")
        self.assertFalse(result["fault_diagnosis_authority"])
        self.assertFalse(result["actuation_authority"])

    def test_ambient_fixed_node_mode_is_preserved_separately(self):
        result = analyze(record(measurement_mode="AMBIENT_FIXED_NODE", mounting_location="fixed-node-A"))
        self.assertEqual(result["measurement_mode"], "AMBIENT_FIXED_NODE")
        self.assertIn("not_interchangeable", result["reasons"][0])

    def test_rejects_robot_and_ambient_mode_aliases(self):
        for mode in ("robot", "ambient", "MIXED", ""):
            self.assertEqual(analyze(record(measurement_mode=mode))["state"], "HOLD")

    def test_rejects_missing_or_extra_schema_fields(self):
        bad = record(); del bad["axis"]
        self.assertEqual(analyze(bad)["state"], "HOLD")
        self.assertEqual(analyze(record(extra="untrusted"))["state"], "HOLD")

    def test_rejects_naive_or_future_timestamps(self):
        self.assertEqual(analyze(record(timestamp="2027-01-01T12:00:00"))["state"], "HOLD")
        self.assertEqual(analyze(record(timestamp="2027-01-01T12:00:01Z"))["state"], "HOLD")

    def test_rejects_stale_timestamp(self):
        self.assertEqual(analyze(record(timestamp="2027-01-01T11:59:00Z"))["state"], "HOLD")

    def test_timezone_offsets_are_compared_as_instants(self):
        result = analyze(record(timestamp="2027-01-01T19:00:00+07:00"))
        self.assertEqual(result["state"], "VIBRATION_RECORD_ACCEPTED_FOR_SOFTWARE_ANALYSIS")

    def test_sensor_fault_calibration_fault_and_clipping_hold(self):
        for change in ({"sensor_state": "FAULT"}, {"calibration_state": "DUE"}, {"clipped": True}):
            self.assertEqual(analyze(record(**change))["state"], "HOLD")

    def test_rejects_invalid_axis_and_unit(self):
        for change in ({"axis": "xy"}, {"unit": "volts"}):
            self.assertEqual(analyze(record(**change))["state"], "HOLD")

    def test_rejects_invalid_sample_rate_and_non_power_of_two_count(self):
        self.assertEqual(analyze(record(sample_rate_hz=0))["state"], "HOLD")
        self.assertEqual(analyze(record(samples=[0.0] * 15))["state"], "HOLD")

    def test_rejects_nonfinite_or_boolean_samples(self):
        for samples in ([0.0] * 7 + [float("nan")], [0.0] * 7 + [True]):
            self.assertEqual(analyze(record(samples=samples))["state"], "HOLD")

    def test_rejects_sample_count_and_window_duration_over_limits(self):
        self.assertEqual(analyze(record(samples=[0.0] * 131072))["state"], "HOLD")
        self.assertEqual(analyze(record(sample_rate_hz=1.0, samples=[0.0] * 1024))["state"], "HOLD")

    def test_rejects_invalid_policy_limits(self):
        self.assertEqual(analyze(maximum_age_seconds=float("nan"))["state"], "HOLD")
        self.assertEqual(analyze(maximum_window_duration_seconds=0)["state"], "HOLD")
        self.assertEqual(analyze(maximum_sample_count=True)["state"], "HOLD")

    def test_invalid_sample_cap_holds_before_feature_extraction(self):
        result = analyze_vibration_record(record(), now=NOW, maximum_age_seconds=5,
                                          maximum_window_duration_seconds=2,
                                          maximum_sample_count=7)
        self.assertEqual(result["state"], "HOLD")


if __name__ == "__main__":
    unittest.main(verbosity=2)
