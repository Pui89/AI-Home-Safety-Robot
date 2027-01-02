import unittest

from pui89_home.environmental_snapshot import build_environmental_snapshot


NOW = "2026-12-31T12:00:00Z"


def reading(kind, value, unit, *, minute=59, zone="living-room", sensor=None):
    return {
        "zone_id": zone,
        "observation": {
            "sensor_id": sensor or f"S-{kind}",
            "kind": kind,
            "value": value,
            "unit": unit,
            "observed_at": f"2026-12-31T11:{minute:02d}:00Z",
            "quality": "GOOD",
            "calibration_state": "CURRENT",
            "evidence_ref": f"synthetic://{kind}/{minute}",
        },
    }


def build(readings, **overrides):
    args = {
        "readings": readings,
        "zone_id": "living-room",
        "now": NOW,
        "maximum_age_seconds": 300,
        "maximum_time_skew_seconds": 60,
        "required_kinds": ["temperature_c", "relative_humidity_pct"],
        "condensation_risk_margin_limit_c": 2.0,
    }
    args.update(overrides)
    return build_environmental_snapshot(**args)


class EnvironmentalSnapshotTests(unittest.TestCase):
    def test_builds_time_aligned_temperature_humidity_snapshot(self):
        result = build([
            reading("temperature_c", 20, "degC", minute=58),
            reading("relative_humidity_pct", 95, "%RH", minute=59),
        ])
        self.assertEqual(result["state"], "ENVIRONMENTAL_SNAPSHOT_READY_FOR_SOFTWARE_ANALYSIS")
        self.assertEqual(result["sample_count"], 2)
        self.assertEqual(result["time_span_seconds"], 60)
        self.assertEqual(result["condensation_assessment"]["state"], "CONDENSATION_RISK_CANDIDATE")
        self.assertFalse(result["sensor_hardware_verified"])
        self.assertFalse(result["diagnostic_authority"])
        self.assertFalse(result["certified_alarm_authority"])
        self.assertFalse(result["actuation_authority"])

    def test_missing_required_channel_holds(self):
        result = build([reading("temperature_c", 20, "degC")])
        self.assertEqual(result["state"], "HOLD")
        self.assertEqual(result["missing_required_kinds"], ["relative_humidity_pct"])

    def test_optional_channels_are_reported_as_missing_not_fabricated(self):
        result = build([
            reading("temperature_c", 20, "degC"),
            reading("relative_humidity_pct", 50, "%RH"),
        ])
        self.assertIn("water_presence", result["missing_optional_kinds"])
        self.assertNotIn("water_presence", result["readings"])

    def test_rejects_duplicate_sensor_kind(self):
        result = build([
            reading("temperature_c", 20, "degC", sensor="TEMP-A"),
            reading("temperature_c", 21, "degC", sensor="TEMP-B"),
            reading("relative_humidity_pct", 50, "%RH"),
        ])
        self.assertEqual(result["state"], "HOLD")
        self.assertIn("duplicate_kind:temperature_c", result["reasons"])

    def test_rejects_cross_zone_observation(self):
        result = build([
            reading("temperature_c", 20, "degC"),
            reading("relative_humidity_pct", 50, "%RH", zone="bedroom"),
        ])
        self.assertEqual(result["state"], "HOLD")

    def test_rejects_stale_reading(self):
        stale = build([
            reading("temperature_c", 20, "degC", minute=20),
            reading("relative_humidity_pct", 50, "%RH", minute=59),
        ], maximum_age_seconds=300)
        self.assertEqual(stale["state"], "HOLD")
        self.assertIn("reading_0_stale", stale["reasons"])

    def test_rejects_time_skew_between_channels(self):
        result = build([
            reading("temperature_c", 20, "degC", minute=55),
            reading("relative_humidity_pct", 50, "%RH", minute=59),
        ], maximum_time_skew_seconds=60)
        self.assertEqual(result["state"], "HOLD")
        self.assertIn("environmental_readings_outside_time_alignment_window", result["reasons"])

    def test_rejects_future_or_timezone_naive_timestamp(self):
        future = reading("temperature_c", 20, "degC")
        future["observation"]["observed_at"] = "2026-12-31T12:01:00Z"
        result = build([future, reading("relative_humidity_pct", 50, "%RH")])
        self.assertEqual(result["state"], "HOLD")
        naive = reading("temperature_c", 20, "degC")
        naive["observation"]["observed_at"] = "2026-12-31T11:59:00"
        result = build([naive, reading("relative_humidity_pct", 50, "%RH")])
        self.assertEqual(result["state"], "HOLD")

    def test_rejects_invalid_sensor_contract(self):
        bad = reading("temperature_c", 20, "degC")
        bad["observation"]["calibration_state"] = "DUE"
        result = build([bad, reading("relative_humidity_pct", 50, "%RH")])
        self.assertEqual(result["state"], "HOLD")

    def test_requires_nonempty_unique_supported_required_kinds(self):
        readings = [
            reading("temperature_c", 20, "degC"),
            reading("relative_humidity_pct", 50, "%RH"),
        ]
        for required in ([], ["unknown"], ["temperature_c", "temperature_c"]):
            self.assertEqual(build(readings, required_kinds=required)["state"], "HOLD")

    def test_rejects_invalid_clock_and_limits(self):
        readings = [
            reading("temperature_c", 20, "degC"),
            reading("relative_humidity_pct", 50, "%RH"),
        ]
        self.assertEqual(build(readings, now="2026-12-31T12:00:00")["state"], "HOLD")
        self.assertEqual(build(readings, maximum_age_seconds=-1)["state"], "HOLD")
        self.assertEqual(build(readings, maximum_time_skew_seconds=float("nan"))["state"], "HOLD")

    def test_condensation_is_not_evaluated_without_caller_limit(self):
        result = build([
            reading("temperature_c", 20, "degC"),
            reading("relative_humidity_pct", 50, "%RH"),
        ], condensation_risk_margin_limit_c=None)
        self.assertEqual(result["condensation_assessment"]["state"], "NOT_EVALUATED")

    def test_rejects_unknown_envelope_fields_and_raw_media(self):
        bad = reading("temperature_c", 20, "degC")
        bad["raw_frame"] = "must-not-enter"
        result = build([bad, reading("relative_humidity_pct", 50, "%RH")])
        self.assertEqual(result["state"], "HOLD")


    def test_rejects_unhashable_sensor_kind_without_exception(self):
        for invalid_kind in ([], {}, 1, None):
            bad = reading("temperature_c", 20, "degC")
            bad["observation"]["kind"] = invalid_kind
            result = build([bad, reading("relative_humidity_pct", 50, "%RH")])
            self.assertEqual(result["state"], "HOLD")

    def test_reports_oldest_reading_age_not_latest_age(self):
        result = build([
            reading("temperature_c", 20, "degC", minute=58),
            reading("relative_humidity_pct", 50, "%RH", minute=59),
        ])
        self.assertEqual(result["oldest_reading_age_seconds"], 120)
        self.assertNotIn("latest_age_seconds", result)

    def test_rejects_extreme_numeric_configuration(self):
        readings = [
            reading("temperature_c", 20, "degC"),
            reading("relative_humidity_pct", 50, "%RH"),
        ]
        self.assertEqual(build(readings, maximum_age_seconds=10 ** 10000)["state"], "HOLD")


if __name__ == "__main__":
    unittest.main()
