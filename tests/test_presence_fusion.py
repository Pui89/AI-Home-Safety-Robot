import unittest

from pui89_perception.presence import (
    ConnectionState, Modality, PresenceState, SensorObservation, evaluate_presence,
)

NOW = "2026-12-22T12:00:10+07:00"


def observation(sensor_id, modality, **overrides):
    values = dict(
        sensor_id=sensor_id, zone_id="living-room", modality=modality,
        observed_at="2026-12-22T12:00:09+07:00",
        received_at="2026-12-22T12:00:09+07:00",
        connection_state=ConnectionState.CONNECTED,
        presence_signal=None, motion_signal=False,
    )
    values.update(overrides)
    return SensorObservation(**values)


class PresenceFusionTests(unittest.TestCase):
    def test_pir_motion_produces_presence_evidence(self):
        result = evaluate_presence([
            observation("pir-1", Modality.PIR, motion_signal=True),
            observation("radar-1", Modality.MMWAVE, presence_signal=False),
        ], now=NOW)
        self.assertEqual(result.state, PresenceState.PRESENT_EVIDENCE)
        self.assertEqual(result.evidence_sources, ("pir-1",))
        self.assertFalse(result.execution_authority)

    def test_verified_stationary_radar_presence_is_accepted(self):
        result = evaluate_presence([
            observation("radar-1", Modality.MMWAVE, presence_signal=True,
                        stationary_presence_capability_verified=True),
            observation("pir-1", Modality.PIR, motion_signal=False),
        ], now=NOW)
        self.assertEqual(result.state, PresenceState.PRESENT_EVIDENCE)

    def test_unverified_radar_presence_is_not_promoted(self):
        result = evaluate_presence([
            observation("radar-1", Modality.MMWAVE, presence_signal=True),
            observation("pir-1", Modality.PIR, motion_signal=False),
        ], now=NOW)
        self.assertEqual(result.state, PresenceState.SENSOR_DEGRADED)
        self.assertIn("radar_presence_unverified:radar-1", result.uncertainty)

    def test_quiet_sensors_without_coverage_are_uncertain(self):
        result = evaluate_presence([
            observation("radar-1", Modality.MMWAVE, presence_signal=False),
            observation("pir-1", Modality.PIR, motion_signal=False),
        ], now=NOW)
        self.assertEqual(result.state, PresenceState.UNCERTAIN)

    def test_quiet_sensors_with_verified_coverage_report_no_evidence_not_empty(self):
        result = evaluate_presence([
            observation("radar-1", Modality.MMWAVE, presence_signal=False),
            observation("pir-1", Modality.PIR, motion_signal=False),
        ], now=NOW, coverage_verified=True)
        self.assertEqual(result.state, PresenceState.NO_PRESENCE_EVIDENCE)
        self.assertIn("not proof", result.reason)

    def test_stale_sensor_never_becomes_no_presence(self):
        result = evaluate_presence([
            observation("radar-1", Modality.MMWAVE, presence_signal=False,
                        observed_at="2026-12-22T11:59:00+07:00"),
            observation("pir-1", Modality.PIR, motion_signal=False),
        ], now=NOW, coverage_verified=True)
        self.assertEqual(result.state, PresenceState.SENSOR_DEGRADED)
        self.assertIn("stale:radar-1", result.uncertainty)

    def test_all_sensors_offline(self):
        result = evaluate_presence([
            observation("radar-1", Modality.MMWAVE, connection_state=ConnectionState.DISCONNECTED),
            observation("pir-1", Modality.PIR, connection_state=ConnectionState.DISCONNECTED),
        ], now=NOW)
        self.assertEqual(result.state, PresenceState.SENSOR_OFFLINE)

    def test_partial_modality_is_uncertain(self):
        result = evaluate_presence([
            observation("pir-1", Modality.PIR, motion_signal=False),
        ], now=NOW)
        self.assertEqual(result.state, PresenceState.UNCERTAIN)

    def test_future_timestamp_is_degraded(self):
        result = evaluate_presence([
            observation("radar-1", Modality.MMWAVE, presence_signal=False,
                        observed_at="2026-12-22T12:01:00+07:00"),
            observation("pir-1", Modality.PIR, motion_signal=False),
        ], now=NOW)
        self.assertEqual(result.state, PresenceState.SENSOR_DEGRADED)

    def test_naive_timestamp_rejected(self):
        with self.assertRaises(ValueError):
            evaluate_presence([
                observation("pir-1", Modality.PIR, observed_at="2026-12-22T12:00:09")
            ], now=NOW)

    def test_duplicate_sensor_modality_rejected(self):
        item = observation("pir-1", Modality.PIR, motion_signal=False)
        with self.assertRaises(ValueError):
            evaluate_presence([item, item], now=NOW)

    def test_mixed_zones_rejected(self):
        with self.assertRaises(ValueError):
            evaluate_presence([
                observation("pir-1", Modality.PIR, motion_signal=False),
                observation("radar-1", Modality.MMWAVE, zone_id="kitchen"),
            ], now=NOW)

    def test_ambiguous_quiet_batch_is_uncertain(self):
        result = evaluate_presence([
            observation("radar-quiet", Modality.MMWAVE, presence_signal=False),
            observation("radar-unknown", Modality.MMWAVE),
            observation("pir-1", Modality.PIR, motion_signal=False),
        ], now=NOW, coverage_verified=True)
        self.assertEqual(result.state, PresenceState.UNCERTAIN)

    def test_integer_signal_is_rejected_as_invalid(self):
        result = evaluate_presence([
            observation("pir-1", Modality.PIR, motion_signal=1),
            observation("radar-1", Modality.MMWAVE, presence_signal=False),
        ], now=NOW)
        self.assertEqual(result.state, PresenceState.SENSOR_DEGRADED)
        self.assertIn("invalid_signal:pir-1", result.uncertainty)

    def test_no_observations_is_offline(self):
        result = evaluate_presence([], now=NOW)
        self.assertEqual(result.state, PresenceState.SENSOR_OFFLINE)

    def test_serialization_is_json_friendly(self):
        result = evaluate_presence([
            observation("pir-1", Modality.PIR, motion_signal=True)
        ], now=NOW)
        self.assertEqual(result.to_dict()["state"], "PRESENT_EVIDENCE")
        self.assertIs(result.to_dict()["execution_authority"], False)


if __name__ == "__main__":
    unittest.main()
