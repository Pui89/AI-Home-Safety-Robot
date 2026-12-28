import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from pui89_home.sensor_gateway import (
    CanonicalSensorEvent, DeviceHealth, SensorGateway, SensorSourceConfig,
)
from pui89_home.sensor_contracts import ObservationDisposition


class SensorGatewayTests(unittest.TestCase):
    def make(self):
        cfg = {"front_depth": SensorSourceConfig(
            "front_depth", "base_link", "monotonic-A", True,
        )}
        return SensorGateway(cfg, max_receive_latency_s=0.5)

    def event(self, **changes):
        values = dict(
            source_id="front_depth", sequence=1, source_timestamp_s=10.0,
            receive_timestamp_s=10.1, frame_id="base_link",
            clock_domain="monotonic-A", calibration_id="cal-v1",
            calibration_valid=True, firmware_version="fw-1",
            provenance_ref="sha256:abc", x_m=0.2, y_m=0.0, z_m=0.4,
            confidence=0.9, valid=True, synchronized=True,
        )
        values.update(changes)
        return CanonicalSensorEvent(**values)

    def test_valid_event_is_accepted_without_actuator_authority(self):
        result = self.make().ingest(self.event())
        self.assertEqual(result.disposition, ObservationDisposition.ACCEPT)
        self.assertEqual(result.device_health, DeviceHealth.HEALTHY)
        self.assertFalse(result.actuator_authority)

    def test_unknown_source_holds(self):
        result = self.make().ingest(self.event(source_id="unknown"))
        self.assertEqual(result.reason, "UNCOMMISSIONED_SOURCE")

    def test_clock_domain_mismatch_holds(self):
        result = self.make().ingest(self.event(clock_domain="wall-clock"))
        self.assertEqual(result.reason, "CLOCK_DOMAIN_MISMATCH")

    def test_frame_mismatch_holds(self):
        result = self.make().ingest(self.event(frame_id="camera_optical"))
        self.assertEqual(result.reason, "FRAME_MISMATCH")

    def test_unsynchronized_event_holds(self):
        result = self.make().ingest(self.event(synchronized=False))
        self.assertEqual(result.reason, "CLOCK_NOT_SYNCHRONIZED")

    def test_missing_calibration_holds(self):
        result = self.make().ingest(self.event(calibration_id=None))
        self.assertEqual(result.reason, "CALIBRATION_UNAVAILABLE_OR_INVALID")

    def test_invalid_calibration_holds(self):
        result = self.make().ingest(self.event(calibration_valid=False))
        self.assertEqual(result.reason, "CALIBRATION_UNAVAILABLE_OR_INVALID")

    def test_missing_firmware_version_holds(self):
        result = self.make().ingest(self.event(firmware_version=""))
        self.assertEqual(result.reason, "FIRMWARE_VERSION_MISSING")

    def test_missing_provenance_holds(self):
        result = self.make().ingest(self.event(provenance_ref=""))
        self.assertEqual(result.reason, "PROVENANCE_REFERENCE_MISSING")

    def test_receive_latency_limit_holds(self):
        result = self.make().ingest(self.event(receive_timestamp_s=11.0))
        self.assertEqual(result.reason, "RECEIVE_LATENCY_EXCEEDED")

    def test_future_source_timestamp_holds(self):
        result = self.make().ingest(self.event(source_timestamp_s=10.2))
        self.assertEqual(result.reason, "SOURCE_CLOCK_AHEAD_OF_RECEIVE_CLOCK")

    def test_duplicate_sequence_holds(self):
        gateway = self.make()
        self.assertTrue(gateway.ingest(self.event()).accepted)
        result = gateway.ingest(self.event(receive_timestamp_s=10.2))
        self.assertEqual(result.reason, "REPLAYED_OR_OUT_OF_ORDER_SEQUENCE")

    def test_driver_fault_holds(self):
        result = self.make().report_health("front_depth", DeviceHealth.FAULT)
        self.assertEqual(result.disposition, ObservationDisposition.HOLD)
        self.assertEqual(result.device_health, DeviceHealth.FAULT)

    def test_unknown_driver_health_source_holds(self):
        result = self.make().report_health("unknown", DeviceHealth.HEALTHY)
        self.assertEqual(result.reason, "UNCOMMISSIONED_SOURCE")

    def test_fault_is_latched_until_explicit_healthy_report(self):
        gateway = self.make()
        gateway.report_health("front_depth", DeviceHealth.FAULT)
        held = gateway.ingest(self.event())
        self.assertEqual(held.reason, "DRIVER_HEALTH_NOT_RECOVERED")
        recovered = gateway.report_health("front_depth", DeviceHealth.HEALTHY)
        self.assertEqual(recovered.disposition, ObservationDisposition.ACCEPT)
        self.assertTrue(gateway.ingest(self.event()).accepted)

    def test_invalid_health_type_degrades_source(self):
        result = self.make().report_health("front_depth", "HEALTHY")
        self.assertEqual(result.reason, "INVALID_HEALTH_STATE")
        self.assertEqual(result.device_health, DeviceHealth.DEGRADED)

    def test_health_snapshot_is_a_copy(self):
        gateway = self.make()
        snapshot = gateway.health_snapshot()
        snapshot["front_depth"] = DeviceHealth.HEALTHY
        self.assertEqual(gateway.health_snapshot()["front_depth"], DeviceHealth.UNKNOWN)


if __name__ == "__main__":
    unittest.main()
