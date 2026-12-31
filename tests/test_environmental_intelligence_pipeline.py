import unittest
from dataclasses import dataclass
from datetime import datetime, timedelta
from unittest.mock import patch

from pui89_home.environmental_intelligence_pipeline import evaluate_environmental_intelligence


@dataclass
class Observation:
    metric: str = "temperature_c"
    unit: str = "degC"
    zone_id: str = "room"
    timestamp: str = "2027-01-01T00:10:00Z"
    value: float = 23.0
    quality: float = .95
    provenance_ref: str = "synthetic://current"
    source_id: str = "TEMP-01"
    sensor_state: str = "HEALTHY"
    calibration_state: str = "CURRENT"


class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.snapshot = {"zone_id": "room"}
        self.runtime = {"state": "LOCAL_RUNTIME_OBSERVATIONS_VALID", "observations": [Observation()], "reasons": []}
        self.trend_cfg = {"temperature_c": {"minimum_samples": 3, "minimum_duration_seconds": 60,
            "maximum_gap_seconds": 60, "maximum_absolute_slope_per_hour": 2.0, "minimum_quality": .5}}
        self.trend_hist = {"temperature_c": [
            {"timestamp": "2027-01-01T00:08:00Z", "metric": "temperature_c", "unit": "degC", "zone_id": "room", "value": 21.0, "quality": .9, "evidence_ref": "h1"},
            {"timestamp": "2027-01-01T00:09:00Z", "metric": "temperature_c", "unit": "degC", "zone_id": "room", "value": 22.0, "quality": .9, "evidence_ref": "h2"}]}
        self.event_cfg = {"temperature_c": {"direction": "above", "threshold": 30.0,
            "minimum_consecutive": 3, "minimum_duration_seconds": 60, "maximum_gap_seconds": 60,
            "maximum_age_seconds": 300, "minimum_quality": .5}}
        self.event_hist = {"temperature_c": [
            {"timestamp": "2027-01-01T00:08:00Z", "metric": "temperature_c", "unit": "degC", "zone_id": "room", "value": 21.0, "quality": .9, "sensor_id": "TEMP-01", "sensor_state": "HEALTHY", "calibration_state": "CURRENT", "evidence_ref": "h1"},
            {"timestamp": "2027-01-01T00:09:00Z", "metric": "temperature_c", "unit": "degC", "zone_id": "room", "value": 22.0, "quality": .9, "sensor_id": "TEMP-01", "sensor_state": "HEALTHY", "calibration_state": "CURRENT", "evidence_ref": "h2"}]}
        self.kw = dict(quality_scores={"temperature_c": .95}, sensor_states={"temperature_c": "HEALTHY"},
            now="2027-01-01T00:10:00Z", maximum_age_seconds=300, minimum_quality=.5,
            trend_history=self.trend_hist, trend_limits=self.trend_cfg,
            event_history=self.event_hist, event_rules=self.event_cfg)

    def test_runs_runtime_then_trend_and_event_with_current_snapshot_appended(self):
        with patch("pui89_home.environmental_intelligence_pipeline.assess_snapshot_for_local_runtime", return_value=self.runtime), \
             patch("pui89_home.environmental_intelligence_pipeline.evaluate_environmental_trend", return_value={"state":"WITHIN_CONFIGURED_TREND_LIMIT"}) as trend, \
             patch("pui89_home.environmental_intelligence_pipeline.evaluate_persistent_deviation", return_value={"state":"PENDING_CONFIRMATION"}) as event:
            result = evaluate_environmental_intelligence(self.snapshot, **self.kw)
        self.assertEqual(result["state"], "ENVIRONMENTAL_INTELLIGENCE_EVALUATED")
        self.assertEqual(len(trend.call_args.args[0]), 3)
        self.assertEqual(len(event.call_args.args[0]), 3)
        self.assertEqual(trend.call_args.args[0][-1]["evidence_ref"], "synthetic://current")
        self.assertFalse(result["actuation_authority"])

    def test_runtime_hold_stops_downstream_analytics(self):
        held = {"state":"HOLD", "reasons":["sensor_fault"]}
        with patch("pui89_home.environmental_intelligence_pipeline.assess_snapshot_for_local_runtime", return_value=held), \
             patch("pui89_home.environmental_intelligence_pipeline.evaluate_environmental_trend") as trend:
            result = evaluate_environmental_intelligence(self.snapshot, **self.kw)
        self.assertEqual(result["state"], "HOLD")
        trend.assert_not_called()

    def test_rejects_history_after_or_equal_to_current_snapshot(self):
        self.kw["trend_history"]["temperature_c"][1]["timestamp"] = "2027-01-01T00:10:00+00:00"
        with patch("pui89_home.environmental_intelligence_pipeline.assess_snapshot_for_local_runtime", return_value=self.runtime), \
             patch("pui89_home.environmental_intelligence_pipeline.evaluate_environmental_trend") as trend:
            result = evaluate_environmental_intelligence(self.snapshot, **self.kw)
        self.assertEqual(result["trend_results"]["temperature_c"]["state"], "HOLD")
        trend.assert_not_called()

    def test_compares_timestamps_as_instants_across_offsets(self):
        self.kw["trend_history"]["temperature_c"][1]["timestamp"] = "2027-01-01T07:09:00+07:00"
        with patch("pui89_home.environmental_intelligence_pipeline.assess_snapshot_for_local_runtime", return_value=self.runtime), \
             patch("pui89_home.environmental_intelligence_pipeline.evaluate_environmental_trend", return_value={"state":"WITHIN_CONFIGURED_TREND_LIMIT"}) as trend, \
             patch("pui89_home.environmental_intelligence_pipeline.evaluate_persistent_deviation", return_value={"state":"PENDING_CONFIRMATION"}):
            result = evaluate_environmental_intelligence(self.snapshot, **self.kw)
        self.assertEqual(result["trend_results"]["temperature_c"]["state"], "WITHIN_CONFIGURED_TREND_LIMIT")
        self.assertEqual(len(trend.call_args.args[0]), 3)

    def test_rejects_unordered_history_before_both_analyses(self):
        self.kw["trend_history"]["temperature_c"].reverse()
        self.kw["event_history"]["temperature_c"].reverse()
        with patch("pui89_home.environmental_intelligence_pipeline.assess_snapshot_for_local_runtime", return_value=self.runtime), \\
             patch("pui89_home.environmental_intelligence_pipeline.evaluate_environmental_trend") as trend, \\
             patch("pui89_home.environmental_intelligence_pipeline.evaluate_persistent_deviation") as event:
            result = evaluate_environmental_intelligence(self.snapshot, **self.kw)
        self.assertEqual(result["trend_results"]["temperature_c"]["state"], "HOLD")
        self.assertEqual(result["event_results"]["temperature_c"]["state"], "HOLD")
        trend.assert_not_called()
        event.assert_not_called()

    def test_history_plus_current_is_bounded_to_10000_records(self):
        start = datetime.fromisoformat("2027-01-01T00:00:00+00:00")
        self.kw["trend_history"]["temperature_c"] = [
            {
                "timestamp": (start + timedelta(seconds=index)).isoformat().replace("+00:00", "Z"),
                "metric": "temperature_c", "unit": "degC", "zone_id": "room",
                "value": 20.0, "quality": .9, "evidence_ref": f"history-{index}",
            }
            for index in range(10000)
        ]
        with patch("pui89_home.environmental_intelligence_pipeline.assess_snapshot_for_local_runtime", return_value=self.runtime), \
             patch("pui89_home.environmental_intelligence_pipeline.evaluate_environmental_trend") as trend, \
             patch("pui89_home.environmental_intelligence_pipeline.evaluate_persistent_deviation", return_value={"state":"PENDING_CONFIRMATION"}):
            result = evaluate_environmental_intelligence(self.snapshot, **self.kw)
        self.assertEqual(result["trend_results"]["temperature_c"]["state"], "HOLD")
        trend.assert_not_called()

    def test_unrecognised_or_missing_analysis_state_fails_closed(self):
        for malformed in ({}, {"state": None}, {"state": "UNRECOGNISED"}):
            with self.subTest(malformed=malformed):
                with patch("pui89_home.environmental_intelligence_pipeline.assess_snapshot_for_local_runtime", return_value=self.runtime), \
                     patch("pui89_home.environmental_intelligence_pipeline.evaluate_environmental_trend", return_value=malformed), \
                     patch("pui89_home.environmental_intelligence_pipeline.evaluate_persistent_deviation", return_value={"state":"PENDING_CONFIRMATION"}):
                    result = evaluate_environmental_intelligence(self.snapshot, **self.kw)
                self.assertEqual(result["state"], "PARTIAL_HOLD_ANALYSIS_INCOMPLETE")

    def test_history_scope_mismatch_holds_only_that_analysis(self):
        self.kw["event_history"]["temperature_c"][0]["zone_id"] = "bedroom"
        with patch("pui89_home.environmental_intelligence_pipeline.assess_snapshot_for_local_runtime", return_value=self.runtime), \
             patch("pui89_home.environmental_intelligence_pipeline.evaluate_environmental_trend", return_value={"state":"WITHIN_CONFIGURED_TREND_LIMIT"}):
            result = evaluate_environmental_intelligence(self.snapshot, **self.kw)
        self.assertEqual(result["event_results"]["temperature_c"]["state"], "HOLD")
        self.assertEqual(result["state"], "PARTIAL_HOLD_ANALYSIS_INCOMPLETE")

    def test_requires_explicit_analysis_configuration(self):
        self.kw.update(trend_history={}, trend_limits={}, event_history={}, event_rules={})
        with patch("pui89_home.environmental_intelligence_pipeline.assess_snapshot_for_local_runtime", return_value=self.runtime):
            result = evaluate_environmental_intelligence(self.snapshot, **self.kw)
        self.assertEqual(result["state"], "HOLD")

    def test_requires_exact_history_and_configuration_scope_match(self):
        self.kw["trend_limits"] = {}
        with patch("pui89_home.environmental_intelligence_pipeline.assess_snapshot_for_local_runtime", return_value=self.runtime):
            result = evaluate_environmental_intelligence(self.snapshot, **self.kw)
        self.assertEqual(result["state"], "HOLD")

    def test_unconfigured_snapshot_channel_holds(self):
        self.kw["trend_limits"] = {"humidity": self.trend_cfg["temperature_c"]}
        self.kw["trend_history"] = {"humidity": self.trend_hist["temperature_c"]}
        with patch("pui89_home.environmental_intelligence_pipeline.assess_snapshot_for_local_runtime", return_value=self.runtime):
            result = evaluate_environmental_intelligence(self.snapshot, **self.kw)
        self.assertEqual(result["state"], "HOLD")


if __name__ == "__main__":
    unittest.main()
