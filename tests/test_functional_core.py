"""Dependency-free tests for the AI HOME functional core."""
import tempfile
import unittest
from pathlib import Path
from pui89_home.functional_core import (
    CameraStatus, FunctionalStatus, Observation, append_event_record,
    build_human_alert, evaluate_camera_privacy, evaluate_observations,
    validate_observation,
)
from pui89_home.event_rules import evaluate_contact_event

NOW = "2026-12-31T12:00:00+00:00"
UNITS = {"water_leak":"boolean","smoke_alarm":"boolean","co_alarm":"boolean",
         "gas_alarm":"boolean","presence":"boolean","motion":"boolean",
         "temperature_c":"°C","relative_humidity_pct":"%RH","vibration_rms":"m/s²",
         "battery_voltage_v":"V","battery_temperature_c":"°C"}

def obs(signal="water_leak", value=True, *, sensor="s1", oid="o1", zone="kitchen",
        unit=None, source="simulation", model="sim-v1", manufacturer="sim",
        calibrated=True, observed=NOW, received=NOW, health="healthy"):
    return Observation(oid,sensor,signal,value,unit or UNITS[signal],observed,received,
                       zone,source,model,manufacturer,health,calibrated)

class FunctionalCoreTests(unittest.TestCase):
    def test_contact_malformed_types_fail_closed(self):
        for contact in ([], 1, "false"):
            with self.subTest(contact=contact):
                r = evaluate_contact_event(contact_closed=contact, source_type="simulation",
                    sensor_id="c1", calibrated=True)
                self.assertEqual(r.status, "INSUFFICIENT_EVIDENCE")
        for source in ([], {}):
            with self.subTest(source=source):
                r = evaluate_contact_event(contact_closed=True, source_type=source,
                    sensor_id="c1", calibrated=True)
                self.assertEqual(r.status, "INSUFFICIENT_EVIDENCE")

    def test_physical_contact_requires_literal_true_calibration_and_text_provenance(self):
        for calibrated, manufacturer, model in ((1, "Maker", "M1"), (True, [], "M1"), (True, "Maker", {})):
            with self.subTest(calibrated=calibrated, manufacturer=manufacturer, model=model):
                r = evaluate_contact_event(contact_closed=True, source_type="physical",
                    sensor_id="c1", calibrated=calibrated, manufacturer=manufacturer, model=model)
                self.assertEqual(r.status, "INSUFFICIENT_EVIDENCE")
    def test_valid_simulated_observation(self):
        self.assertEqual(validate_observation(obs(), now=NOW), (True,"valid"))
    def test_valid_physical_requires_provenance_and_calibration(self):
        self.assertTrue(validate_observation(obs(source="physical",model="M1",manufacturer="Maker"),now=NOW)[0])
    def test_physical_missing_manufacturer_rejected(self):
        self.assertEqual(validate_observation(obs(source="physical",manufacturer=""),now=NOW)[1],"physical_sensor_provenance_missing")
    def test_physical_uncalibrated_rejected(self):
        self.assertEqual(validate_observation(obs(source="physical",calibrated=False),now=NOW)[1],"physical_sensor_not_calibrated")
    def test_wrong_unit_rejected(self):
        self.assertEqual(validate_observation(obs(unit="F"),now=NOW)[1],"unit_mismatch")
    def test_nan_rejected(self):
        self.assertEqual(validate_observation(obs("temperature_c",float("nan")),now=NOW)[1],"numeric_value_not_finite")
    def test_infinity_rejected(self):
        self.assertEqual(validate_observation(obs("temperature_c",float("inf")),now=NOW)[1],"numeric_value_not_finite")
    def test_unrepresentably_large_numeric_values_fail_closed(self):
        huge = 10 ** 10000
        self.assertEqual(validate_observation(obs("temperature_c", huge), now=NOW)[1], "numeric_value_not_finite")
        self.assertEqual(validate_observation(obs(), now=NOW, max_age_seconds=huge)[1], "observation_validation_policy_invalid")
        with self.assertRaisesRegex(ValueError, "invalid_threshold"):
            evaluate_observations([obs("temperature_c", 20)], now=NOW, configured_thresholds={"temperature_c": huge})
    def test_humidity_out_of_range_rejected(self):
        self.assertEqual(validate_observation(obs("relative_humidity_pct",101),now=NOW)[1],"humidity_out_of_range")
    def test_boolean_signal_rejects_integer(self):
        self.assertEqual(validate_observation(obs("water_leak",1),now=NOW)[1],"boolean_signal_requires_boolean")
    def test_timezone_required(self):
        self.assertEqual(validate_observation(obs(observed="2026-12-31T12:00:00"),now=NOW)[1],"timestamp_timezone_required")
    def test_stale_rejected(self):
        t="2026-12-31T11:50:00+00:00"
        self.assertEqual(validate_observation(obs(observed=t,received=t),now=NOW)[1],"observation_stale")
    def test_future_rejected(self):
        t="2026-12-31T12:01:00+00:00"
        self.assertEqual(validate_observation(obs(observed=t,received=t),now=NOW)[1],"observation_from_future")
    def test_receive_time_cannot_be_far_in_future(self):
        future_received="2026-12-31T12:01:00+00:00"
        self.assertEqual(validate_observation(obs(observed=NOW,received=future_received),now=NOW)[1],
                         "receive_time_from_future")
    def test_unhealthy_rejected(self):
        self.assertEqual(validate_observation(obs(health="disconnected"),now=NOW)[1],"sensor_not_healthy")
    def test_water_event_requires_human_review(self):
        r=evaluate_observations([obs()],now=NOW)
        self.assertEqual(r.status,FunctionalStatus.REVIEW_REQUIRED)
        self.assertTrue(r.findings[0].human_review_required)
        self.assertFalse(r.findings[0].execution_authorized)
    def test_smoke_signal_is_advisory_not_certification(self):
        r=evaluate_observations([obs("smoke_alarm",True)],now=NOW)
        self.assertEqual(r.findings[0].severity,"URGENT_ADVISORY")
        self.assertIn("certified alarm"," ".join(r.limitations))
    def test_numeric_threshold_only_when_configured(self):
        x=obs("temperature_c",31)
        self.assertEqual(len(evaluate_observations([x],now=NOW).findings),0)
        self.assertEqual(len(evaluate_observations([x],now=NOW,configured_thresholds={"temperature_c":30}).findings),1)
    def test_no_configured_event_is_not_safe_claim(self):
        r=evaluate_observations([obs("temperature_c",22)],now=NOW)
        self.assertEqual(r.status,FunctionalStatus.OBSERVED_NO_CONFIGURED_EVENT)
        self.assertIn("not a safe-state"," ".join(r.limitations))
    def test_empty_inputs_insufficient(self):
        self.assertEqual(evaluate_observations([],now=NOW).status,FunctionalStatus.INSUFFICIENT_EVIDENCE)
    def test_invalid_observation_makes_evidence_insufficient(self):
        self.assertEqual(evaluate_observations([obs("temperature_c",float("nan"))],now=NOW).status,FunctionalStatus.INSUFFICIENT_EVIDENCE)
    def test_two_independent_sensors_corroborate(self):
        r=evaluate_observations([obs(sensor="a",oid="a"),obs(sensor="b",oid="b")],now=NOW)
        self.assertTrue(r.findings[0].corroborated)
    def test_same_sensor_does_not_corroborate_itself(self):
        r=evaluate_observations([obs(sensor="a",oid="a"),obs(sensor="a",oid="b")],now=NOW)
        self.assertFalse(r.findings[0].corroborated)
    def test_different_zones_not_fused(self):
        r=evaluate_observations([obs(sensor="a",oid="a"),obs(sensor="b",oid="b",zone="bathroom")],now=NOW)
        self.assertEqual(len(r.findings),2)
    def test_unknown_threshold_rejected(self):
        with self.assertRaises(ValueError):
            evaluate_observations([],now=NOW,configured_thresholds={"smoke_alarm":1})
    def test_camera_closed_fails_closed(self):
        r=evaluate_camera_privacy(owner_permission=True,manual_shutter_open=False,hardware_capture_inhibit_released=False,state_sensor_healthy=True)
        self.assertEqual(r["camera_status"],CameraStatus.DISABLED.value)
    def test_camera_unknown_fails_closed(self):
        r=evaluate_camera_privacy(owner_permission=True,manual_shutter_open=None,hardware_capture_inhibit_released=True,state_sensor_healthy=True)
        self.assertFalse(r["camera_enabled"])
    def test_camera_requires_hardware_inhibit_release(self):
        r=evaluate_camera_privacy(owner_permission=True,manual_shutter_open=True,hardware_capture_inhibit_released=False,state_sensor_healthy=True)
        self.assertFalse(r["camera_enabled"])
    def test_camera_needs_owner_permission(self):
        r=evaluate_camera_privacy(owner_permission=False,manual_shutter_open=True,hardware_capture_inhibit_released=True,state_sensor_healthy=True)
        self.assertFalse(r["camera_enabled"])
    def test_camera_and_microphone_are_separate(self):
        r=evaluate_camera_privacy(owner_permission=False,manual_shutter_open=False,hardware_capture_inhibit_released=False,state_sensor_healthy=True,microphone_enabled=True)
        self.assertTrue(r["microphone_enabled"])
        self.assertTrue(r["microphone_is_separate_control"])

    def test_microphone_control_requires_actual_boolean(self):
        for invalid in (1, "true", "false", [], object()):
            with self.subTest(invalid_type=type(invalid).__name__):
                r=evaluate_camera_privacy(owner_permission=False,manual_shutter_open=False,
                    hardware_capture_inhibit_released=False,state_sensor_healthy=True,
                    microphone_enabled=invalid)
                self.assertFalse(r["microphone_enabled"])
                self.assertIn("microphone_control_state_invalid", r["reasons"])

    def test_camera_truthy_non_boolean_does_not_enable_capture(self):
        r=evaluate_camera_privacy(owner_permission=1,manual_shutter_open=True,
            hardware_capture_inhibit_released=True,state_sensor_healthy=True)
        self.assertFalse(r["camera_enabled"])
        self.assertIn("owner_permission_absent_or_invalid", r["reasons"])
    def test_software_cannot_actuate_shutter(self):
        r=evaluate_camera_privacy(owner_permission=True,manual_shutter_open=True,hardware_capture_inhibit_released=True,state_sensor_healthy=True)
        self.assertFalse(r["remote_or_software_shutter_actuation_allowed"])
    def test_bilingual_alert_is_not_sent(self):
        finding=evaluate_observations([obs()],now=NOW).findings[0]
        alert=build_human_alert(finding,observed_at=NOW)
        self.assertIn("โปรดตรวจสอบ",alert["message_th"])
        self.assertEqual(alert["delivery_status"],"NOT_SENT_NO_NOTIFICATION_TRANSPORT_CONFIGURED")
    def test_event_log_hash_chain(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"events.jsonl"
            a=append_event_record(p,{"event":"water","zone":"kitchen"})
            b=append_event_record(p,{"event":"reviewed","zone":"kitchen"})
            self.assertEqual(b["previous_hash"],a["record_hash"])
            self.assertEqual(len(p.read_text().splitlines()),2)
    def test_event_log_rejects_raw_media_fields(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):
                append_event_record(Path(d)/"events.jsonl",{"image":"raw"})

    def test_event_log_rejects_nested_identity_and_location_before_write(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "events.jsonl"
            for key in ("email", "location", "resident_id", "coordinates"):
                with self.subTest(key=key), self.assertRaises(ValueError):
                    append_event_record(path, {"event_id": "e", "metadata": {key: "private"}})
            self.assertFalse(path.exists())
    def test_event_log_rejects_nan(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):
                append_event_record(Path(d)/"events.jsonl",{"value":float("nan")})

if __name__ == "__main__":
    unittest.main()
