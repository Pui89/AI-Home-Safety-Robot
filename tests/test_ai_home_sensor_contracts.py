import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from pui89_home.sensor_contracts import (
    ObservationDisposition, SensorEventValidator, SensorObservation,
)


class SensorEventValidatorTests(unittest.TestCase):
    def make(self, **kwargs):
        return SensorEventValidator({"front_depth", "range_ring"}, {"base_link", "map"}, **kwargs)

    def obs(self, **changes):
        values = dict(source_id="front_depth", sequence=1, timestamp_s=10.0,
                      frame_id="base_link", x_m=0.2, y_m=0.0, z_m=0.4,
                      confidence=0.9, valid=True)
        values.update(changes)
        return SensorObservation(**values)

    def test_accepts_valid_observation_and_has_no_actuator_authority(self):
        result = self.make().validate(self.obs(), now_s=10.1)
        self.assertEqual(result.disposition, ObservationDisposition.ACCEPT)
        self.assertTrue(result.accepted)
        self.assertFalse(result.actuator_authority)

    def test_unknown_source_holds(self):
        r = self.make().validate(self.obs(source_id="uncommissioned"), now_s=10.1)
        self.assertEqual(r.reason, "UNKNOWN_SOURCE")

    def test_unknown_frame_holds(self):
        r = self.make().validate(self.obs(frame_id="camera_guess"), now_s=10.1)
        self.assertEqual(r.reason, "UNKNOWN_COORDINATE_FRAME")

    def test_stale_observation_holds(self):
        r = self.make(max_age_s=0.2).validate(self.obs(), now_s=11.0)
        self.assertEqual(r.reason, "STALE_OBSERVATION")

    def test_future_timestamp_outside_tolerance_holds(self):
        r = self.make().validate(self.obs(timestamp_s=10.2), now_s=10.0)
        self.assertEqual(r.reason, "FUTURE_TIMESTAMP")

    def test_duplicate_sequence_rejected(self):
        v = self.make()
        self.assertTrue(v.validate(self.obs(), now_s=10.1).accepted)
        r = v.validate(self.obs(timestamp_s=10.2), now_s=10.2)
        self.assertEqual(r.reason, "REPLAYED_OR_OUT_OF_ORDER_SEQUENCE")

    def test_lower_sequence_rejected(self):
        v = self.make()
        v.validate(self.obs(sequence=5), now_s=10.1)
        r = v.validate(self.obs(sequence=4, timestamp_s=10.2), now_s=10.2)
        self.assertEqual(r.reason, "REPLAYED_OR_OUT_OF_ORDER_SEQUENCE")

    def test_timestamp_regression_rejected(self):
        v = self.make()
        v.validate(self.obs(sequence=1, timestamp_s=10.1), now_s=10.1)
        r = v.validate(self.obs(sequence=2, timestamp_s=10.0), now_s=10.2)
        self.assertEqual(r.reason, "OUT_OF_ORDER_TIMESTAMP")

    def test_nan_coordinate_rejected(self):
        r = self.make().validate(self.obs(x_m=float("nan")), now_s=10.1)
        self.assertEqual(r.reason, "INVALID_COORDINATE")

    def test_boolean_coordinate_rejected(self):
        r = self.make().validate(self.obs(x_m=True), now_s=10.1)
        self.assertEqual(r.reason, "INVALID_COORDINATE")

    def test_coordinate_out_of_bounds_rejected(self):
        r = self.make(coordinate_limit_m=5).validate(self.obs(x_m=6), now_s=10.1)
        self.assertEqual(r.reason, "COORDINATE_OUT_OF_BOUNDS")

    def test_invalid_confidence_rejected(self):
        r = self.make().validate(self.obs(confidence=1.1), now_s=10.1)
        self.assertEqual(r.reason, "INVALID_CONFIDENCE")

    def test_source_invalid_flag_holds(self):
        r = self.make().validate(self.obs(valid=False), now_s=10.1)
        self.assertEqual(r.reason, "SOURCE_REPORTED_INVALID")

    def test_invalid_reference_clock_holds(self):
        r = self.make().validate(self.obs(), now_s=float("nan"))
        self.assertEqual(r.reason, "INVALID_REFERENCE_TIME")

    def test_failed_event_does_not_advance_sequence(self):
        v = self.make()
        v.validate(self.obs(sequence=1), now_s=10.1)
        v.validate(self.obs(sequence=2, timestamp_s=1), now_s=10.2)
        r = v.validate(self.obs(sequence=2, timestamp_s=10.2), now_s=10.2)
        self.assertTrue(r.accepted)

    def test_reset_source_requires_known_source(self):
        v = self.make()
        v.validate(self.obs(), now_s=10.1)
        v.reset_source("front_depth")
        self.assertEqual(v.snapshot(), {})
        with self.assertRaises(ValueError):
            v.reset_source("unknown")

    def test_constructor_rejects_empty_allowlists(self):
        with self.assertRaises(ValueError):
            SensorEventValidator(set(), {"map"})
        with self.assertRaises(ValueError):
            SensorEventValidator({"sensor"}, set())


if __name__ == "__main__":
    unittest.main()
