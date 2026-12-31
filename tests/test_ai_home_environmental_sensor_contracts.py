import unittest

from pui89_home.environmental_sensor_contracts import (
    assess_internal_condensation_risk,
    evaluate_microphone_privacy_policy,
    validate_environmental_observation,
)


def observation(kind, value, unit):
    return {
        "sensor_id": "S-TEST-01", "kind": kind, "value": value, "unit": unit,
        "observed_at": "2026-12-31T12:00:00Z", "quality": "GOOD",
        "calibration_state": "CURRENT", "evidence_ref": "test://evidence/1",
    }


class EnvironmentalObservationContractTests(unittest.TestCase):
    def test_accepts_temperature_contract_not_sensor_verification(self):
        r = validate_environmental_observation(observation("temperature_c", 23.5, "degC"), "temperature_c")
        self.assertEqual(r["state"], "OBSERVATION_ACCEPTED_FOR_SOFTWARE_ANALYSIS")
        self.assertFalse(r["sensor_hardware_verified"])
        self.assertFalse(r["alarm_authority"])

    def test_accepts_relative_humidity_contract(self):
        self.assertEqual(validate_environmental_observation(
            observation("relative_humidity_pct", 55, "%RH"), "relative_humidity_pct"
        )["state"], "OBSERVATION_ACCEPTED_FOR_SOFTWARE_ANALYSIS")

    def test_accepts_ambient_light_contract(self):
        self.assertEqual(validate_environmental_observation(
            observation("ambient_light_lux", 300, "lux"), "ambient_light_lux"
        )["state"], "OBSERVATION_ACCEPTED_FOR_SOFTWARE_ANALYSIS")

    def test_accepts_sound_level_without_audio_recording_claim(self):
        self.assertEqual(validate_environmental_observation(
            observation("sound_level_dba", 42, "dBA"), "sound_level_dba"
        )["state"], "OBSERVATION_ACCEPTED_FOR_SOFTWARE_ANALYSIS")

    def test_air_quality_is_only_proxy(self):
        self.assertEqual(validate_environmental_observation(
            observation("air_quality_proxy_index", 75, "index"), "air_quality_proxy_index"
        )["state"], "AIR_QUALITY_PROXY_ACCEPTED_NOT_GAS_SAFETY")

    def test_water_presence_boolean(self):
        self.assertEqual(validate_environmental_observation(
            observation("water_presence", True, "boolean"), "water_presence"
        )["state"], "WATER_PRESENCE_REPORTED")

    def test_internal_water_presence_boolean(self):
        self.assertEqual(validate_environmental_observation(
            observation("internal_water_presence", False, "boolean"), "internal_water_presence"
        )["state"], "NO_WATER_PRESENCE_REPORTED")

    def test_rejects_unknown_kind(self):
        self.assertEqual(validate_environmental_observation({}, "toxic_gas")["state"], "HOLD")

    def test_rejects_schema_extras(self):
        o = observation("temperature_c", 20, "degC"); o["raw_audio"] = "forbidden"
        self.assertEqual(validate_environmental_observation(o, "temperature_c")["state"], "HOLD")

    def test_rejects_kind_mismatch(self):
        self.assertEqual(validate_environmental_observation(
            observation("temperature_c", 20, "degC"), "relative_humidity_pct"
        )["state"], "HOLD")

    def test_rejects_missing_identity(self):
        o = observation("temperature_c", 20, "degC"); o["sensor_id"] = " "
        self.assertEqual(validate_environmental_observation(o, "temperature_c")["state"], "HOLD")

    def test_rejects_timezone_naive_timestamp(self):
        o = observation("temperature_c", 20, "degC"); o["observed_at"] = "2026-12-31T12:00:00"
        self.assertEqual(validate_environmental_observation(o, "temperature_c")["state"], "HOLD")

    def test_rejects_bad_quality(self):
        o = observation("temperature_c", 20, "degC"); o["quality"] = "UNKNOWN"
        self.assertEqual(validate_environmental_observation(o, "temperature_c")["state"], "HOLD")

    def test_rejects_stale_calibration_state(self):
        o = observation("temperature_c", 20, "degC"); o["calibration_state"] = "DUE"
        self.assertEqual(validate_environmental_observation(o, "temperature_c")["state"], "HOLD")

    def test_rejects_nonfinite_measurement(self):
        o = observation("temperature_c", float("nan"), "degC")
        self.assertEqual(validate_environmental_observation(o, "temperature_c")["state"], "HOLD")

    def test_rejects_boolean_as_numeric(self):
        o = observation("temperature_c", True, "degC")
        self.assertEqual(validate_environmental_observation(o, "temperature_c")["state"], "HOLD")

    def test_rejects_unit_mismatch(self):
        o = observation("temperature_c", 20, "F")
        self.assertEqual(validate_environmental_observation(o, "temperature_c")["state"], "HOLD")

    def test_rejects_out_of_range_measurement(self):
        o = observation("relative_humidity_pct", 101, "%RH")
        self.assertEqual(validate_environmental_observation(o, "relative_humidity_pct")["state"], "HOLD")

    def test_rejects_non_boolean_water_presence(self):
        o = observation("water_presence", 1, "boolean")
        self.assertEqual(validate_environmental_observation(o, "water_presence")["state"], "HOLD")

    def test_extremely_large_integer_measurement_fails_closed(self):
        o = observation("temperature_c", 10 ** 10000, "degC")
        self.assertEqual(validate_environmental_observation(o, "temperature_c")["state"], "HOLD")

    def test_condensation_candidate_from_supplied_values(self):
        r = assess_internal_condensation_risk(20, 95, risk_margin_limit_c=2, evidence_ref="test://dew")
        self.assertEqual(r["state"], "CONDENSATION_RISK_CANDIDATE")
        self.assertFalse(r["sensor_hardware_verified"])

    def test_condensation_margin_above_limit(self):
        r = assess_internal_condensation_risk(25, 40, risk_margin_limit_c=2, evidence_ref="test://dew")
        self.assertEqual(r["state"], "CONDENSATION_MARGIN_ABOVE_CONFIGURED_LIMIT")

    def test_condensation_rejects_invalid_inputs(self):
        self.assertEqual(assess_internal_condensation_risk(float("nan"), 50,
            risk_margin_limit_c=2, evidence_ref="x")["state"], "HOLD")

    def test_condensation_requires_evidence(self):
        self.assertEqual(assess_internal_condensation_risk(20, 50,
            risk_margin_limit_c=2, evidence_ref=" ")["state"], "HOLD")

    def test_condensation_extremely_large_integer_inputs_fail_closed(self):
        for field in ("temperature_c", "relative_humidity_pct", "risk_margin_limit_c"):
            with self.subTest(field=field):
                values = {"temperature_c": 20, "relative_humidity_pct": 50,
                          "risk_margin_limit_c": 2}
                values[field] = 10 ** 10000
                result = assess_internal_condensation_risk(
                    values["temperature_c"], values["relative_humidity_pct"],
                    risk_margin_limit_c=values["risk_margin_limit_c"],
                    evidence_ref="test://dew")
                self.assertEqual(result["state"], "HOLD")

    def test_microphone_policy_fails_closed_when_disabled(self):
        r = evaluate_microphone_privacy_policy(local_manual_enable=False,
            physical_mute_released=True, independent_hardware_inhibit_tested=True,
            evidence_ref="test://privacy")
        self.assertEqual(r["state"], "AUDIO_CAPTURE_DENIED")
        self.assertFalse(r["audio_capture_authority"])

    def test_microphone_policy_never_grants_capture_authority(self):
        r = evaluate_microphone_privacy_policy(local_manual_enable=True,
            physical_mute_released=True, independent_hardware_inhibit_tested=True,
            evidence_ref="test://privacy")
        self.assertEqual(r["state"], "POLICY_READY_FOR_INDEPENDENT_HARDWARE_REVIEW")
        self.assertFalse(r["audio_capture_authority"])
        self.assertFalse(r["hardware_privacy_verified"])

    def test_microphone_policy_rejects_unknown_state(self):
        r = evaluate_microphone_privacy_policy(local_manual_enable=None,
            physical_mute_released=True, independent_hardware_inhibit_tested=True,
            evidence_ref="test://privacy")
        self.assertEqual(r["state"], "HOLD")

    def test_microphone_policy_requires_evidence(self):
        r = evaluate_microphone_privacy_policy(local_manual_enable=True,
            physical_mute_released=True, independent_hardware_inhibit_tested=True,
            evidence_ref=" ")
        self.assertEqual(r["state"], "HOLD")


if __name__ == "__main__":
    unittest.main()
