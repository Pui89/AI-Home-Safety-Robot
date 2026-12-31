import unittest

from pui89_home.environmental_runtime_bridge import assess_snapshot_for_local_runtime
from pui89_home.environmental_snapshot import build_environmental_snapshot


NOW = "2026-12-31T12:00:00Z"


def reading(kind, value, unit, *, minute=59):
    return {
        "zone_id": "living-room",
        "observation": {
            "sensor_id": f"S-{kind}",
            "kind": kind,
            "value": value,
            "unit": unit,
            "observed_at": f"2026-12-31T11:{minute:02d}:00Z",
            "quality": "GOOD",
            "calibration_state": "CURRENT",
            "evidence_ref": f"synthetic://{kind}/{minute}",
        },
    }


def ready_snapshot():
    return build_environmental_snapshot(
        [
            reading("temperature_c", 22.5, "degC"),
            reading("relative_humidity_pct", 55.0, "%RH"),
        ],
        zone_id="living-room",
        now=NOW,
        maximum_age_seconds=300,
        maximum_time_skew_seconds=30,
        required_kinds=["temperature_c", "relative_humidity_pct"],
    )


def assess(snapshot=None, **overrides):
    args = {
        "snapshot": snapshot if snapshot is not None else ready_snapshot(),
        "quality_scores": {"temperature_c": 0.95, "relative_humidity_pct": 0.9},
        "sensor_states": {"temperature_c": "HEALTHY", "relative_humidity_pct": "HEALTHY"},
        "now": NOW,
        "maximum_age_seconds": 300,
        "minimum_quality": 0.5,
        "independence_groups": {"temperature_c": "thermal-a", "relative_humidity_pct": "humidity-a"},
    }
    args.update(overrides)
    return assess_snapshot_for_local_runtime(**args)


class EnvironmentalRuntimeBridgeTests(unittest.TestCase):
    def test_converts_accepted_snapshot_to_valid_runtime_observations(self):
        result = assess()
        self.assertEqual(result["state"], "LOCAL_RUNTIME_OBSERVATIONS_VALID")
        self.assertEqual(result["observation_count"], 2)
        self.assertEqual([o.metric for o in result["observations"]],
                         ["relative_humidity_pct", "temperature_c"])
        self.assertEqual(result["observations"][1].quality, 0.95)
        self.assertEqual(result["observations"][1].sensor_state, "HEALTHY")
        self.assertEqual(result["observations"][1].calibration_state, "CURRENT")
        self.assertFalse(result["sensor_hardware_verified"])
        self.assertFalse(result["diagnostic_authority"])
        self.assertFalse(result["certified_alarm_authority"])
        self.assertFalse(result["actuation_authority"])

    def test_categorical_good_is_not_silently_mapped_to_numeric_quality(self):
        result = assess(quality_scores={})
        self.assertEqual(result["state"], "HOLD")
        self.assertIn("explicit_quality_scores_missing_or_scope_mismatch", result["reasons"])

    def test_sensor_health_must_be_explicit_and_healthy(self):
        self.assertEqual(assess(sensor_states={})["state"], "HOLD")
        result = assess(sensor_states={"temperature_c": "FAULT", "relative_humidity_pct": "HEALTHY"})
        self.assertEqual(result["state"], "HOLD")
        self.assertIn("one_or_more_sensor_health_states_not_healthy", result["reasons"])

    def test_quality_score_scope_must_match_exactly(self):
        result = assess(quality_scores={"temperature_c": 0.9, "extra": 0.8})
        self.assertEqual(result["state"], "HOLD")

    def test_low_explicit_quality_holds_all_runtime_readiness(self):
        result = assess(quality_scores={"temperature_c": 0.2, "relative_humidity_pct": 0.9})
        self.assertEqual(result["state"], "HOLD")
        self.assertIn("quality_below_minimum", result["assessments"][1]["reasons"])

    def test_stale_snapshot_channel_holds(self):
        result = assess(now="2026-12-31T12:10:00Z", maximum_age_seconds=30)
        self.assertEqual(result["state"], "HOLD")
        self.assertIn("observation_stale", result["assessments"][0]["reasons"])

    def test_unready_snapshot_holds_without_conversion(self):
        result = assess(snapshot={"state": "HOLD"})
        self.assertEqual(result["state"], "HOLD")
        self.assertEqual(result["observations"], [])

    def test_hardware_verification_claim_is_rejected(self):
        snapshot = ready_snapshot()
        snapshot["sensor_hardware_verified"] = True
        result = assess(snapshot=snapshot)
        self.assertEqual(result["state"], "HOLD")

    def test_invalid_quality_score_and_limits_hold(self):
        self.assertEqual(assess(quality_scores={"temperature_c": True, "relative_humidity_pct": 0.9})["state"], "HOLD")
        self.assertEqual(assess(minimum_quality=2.0)["state"], "HOLD")
        self.assertEqual(assess(maximum_age_seconds=-1)["state"], "HOLD")

    def test_invalid_independence_group_mapping_holds(self):
        result = assess(independence_groups={"unknown": "group"})
        self.assertEqual(result["state"], "HOLD")


if __name__ == "__main__":
    unittest.main()
