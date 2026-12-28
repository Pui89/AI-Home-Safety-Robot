import sys
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from pui89_home.diagnostics import (
    DiagnosticSample, HealthState, ResourceHealthMonitor, ResourceLimits,
)


class ResourceHealthMonitorTests(unittest.TestCase):
    def make(self):
        return ResourceHealthMonitor({"compute": ResourceLimits(90, 90, 90, 85, 1.0)})

    def sample(self, **changes):
        data = dict(source_id="compute", timestamp_s=10.0, cpu_percent=40.0,
                    memory_percent=50.0, gpu_memory_percent=40.0,
                    temperature_c=50.0, heartbeat_ok=True, critical_fault=False)
        data.update(changes)
        return DiagnosticSample(**data)

    def test_healthy_sample(self):
        result = self.make().evaluate(self.sample(), now_s=10.2)
        self.assertEqual(result.state, HealthState.HEALTHY)
        self.assertFalse(result.actuator_authority)

    def test_stale_sample_degrades(self):
        self.assertEqual(self.make().evaluate(self.sample(timestamp_s=1), now_s=10).state,
                         HealthState.DEGRADED)

    def test_future_sample_degrades(self):
        self.assertEqual(self.make().evaluate(self.sample(timestamp_s=11), now_s=10).state,
                         HealthState.DEGRADED)

    def test_missing_heartbeat_degrades(self):
        result = self.make().evaluate(self.sample(heartbeat_ok=False), now_s=10.2)
        self.assertIn("HEARTBEAT_MISSING", result.reasons)

    def test_cpu_limit_degrades(self):
        result = self.make().evaluate(self.sample(cpu_percent=95), now_s=10.2)
        self.assertIn("CPU_LIMIT_EXCEEDED", result.reasons)

    def test_memory_limit_degrades(self):
        result = self.make().evaluate(self.sample(memory_percent=95), now_s=10.2)
        self.assertIn("MEMORY_LIMIT_EXCEEDED", result.reasons)

    def test_gpu_missing_degrades_when_required(self):
        result = self.make().evaluate(self.sample(gpu_memory_percent=None), now_s=10.2)
        self.assertIn("GPU_MEMORY_METRIC_MISSING_OR_INVALID", result.reasons)

    def test_percentage_metric_above_physical_range_degrades(self):
        result = self.make().evaluate(self.sample(cpu_percent=101), now_s=10.2)
        self.assertIn("CPU_METRIC_OUT_OF_RANGE", result.reasons)

    def test_temperature_limit_degrades(self):
        result = self.make().evaluate(self.sample(temperature_c=90), now_s=10.2)
        self.assertIn("TEMPERATURE_LIMIT_EXCEEDED", result.reasons)

    def test_critical_fault_latches(self):
        monitor = self.make()
        result = monitor.evaluate(self.sample(critical_fault=True), now_s=10.2)
        self.assertEqual(result.state, HealthState.FAULT_LATCHED)
        self.assertEqual(monitor.evaluate(self.sample(), now_s=10.2).state, HealthState.FAULT_LATCHED)

    def test_recovery_requires_explicit_inspection(self):
        monitor = self.make()
        monitor.evaluate(self.sample(critical_fault=True), now_s=10.2)
        denied = monitor.acknowledge_recovery("compute", explicit_inspection_passed=False)
        self.assertEqual(denied.state, HealthState.FAULT_LATCHED)
        allowed = monitor.acknowledge_recovery("compute", explicit_inspection_passed=True)
        self.assertEqual(allowed.state, HealthState.UNKNOWN)

    def test_unknown_source_degrades(self):
        result = self.make().evaluate(self.sample(source_id="unknown"), now_s=10.2)
        self.assertIn("UNCOMMISSIONED_DIAGNOSTIC_SOURCE", result.reasons)

    def test_snapshot_is_copy(self):
        monitor = self.make()
        snapshot = monitor.snapshot()
        snapshot["compute"] = HealthState.HEALTHY
        self.assertEqual(monitor.snapshot()["compute"], HealthState.UNKNOWN)


if __name__ == "__main__":
    unittest.main()
