"""Deterministic resource/heartbeat diagnostics with latched critical faults.

Consumes explicit samples from future platform adapters; it does not collect OS,
battery, motor or sensor telemetry and is not a safety-rated watchdog.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from math import isfinite
from typing import Mapping, Optional


class HealthState(str, Enum):
    UNKNOWN = "UNKNOWN"
    HEALTHY = "HEALTHY"
    DEGRADED = "DEGRADED"
    FAULT_LATCHED = "FAULT_LATCHED"


@dataclass(frozen=True)
class ResourceLimits:
    cpu_percent_max: float
    memory_percent_max: float
    gpu_memory_percent_max: Optional[float]
    temperature_c_max: float
    sample_max_age_s: float


@dataclass(frozen=True)
class DiagnosticSample:
    source_id: str
    timestamp_s: float
    cpu_percent: float
    memory_percent: float
    gpu_memory_percent: Optional[float]
    temperature_c: float
    heartbeat_ok: bool
    critical_fault: bool = False


@dataclass(frozen=True)
class DiagnosticResult:
    source_id: str
    state: HealthState
    reasons: tuple[str, ...]
    sample_age_s: Optional[float]
    actuator_authority: bool = False


class ResourceHealthMonitor:
    """Evaluate explicit telemetry against approved limits; critical faults latch."""

    def __init__(self, limits: Mapping[str, ResourceLimits]) -> None:
        if not isinstance(limits, Mapping) or not limits:
            raise ValueError("limits must be a non-empty source mapping")
        self._limits: dict[str, ResourceLimits] = {}
        self._state: dict[str, HealthState] = {}
        for source, limit in limits.items():
            if not isinstance(source, str) or not source.strip() or not isinstance(limit, ResourceLimits):
                raise ValueError("invalid source or resource limit record")
            for name, value in (
                ("cpu_percent_max", limit.cpu_percent_max),
                ("memory_percent_max", limit.memory_percent_max),
                ("temperature_c_max", limit.temperature_c_max),
                ("sample_max_age_s", limit.sample_max_age_s),
            ):
                if isinstance(value, bool) or not isinstance(value, (int, float)) or not isfinite(value):
                    raise ValueError(f"{name} must be finite")
            if not 0 < limit.cpu_percent_max <= 100 or not 0 < limit.memory_percent_max <= 100:
                raise ValueError("CPU and memory limits must be within (0, 100]")
            if limit.sample_max_age_s <= 0:
                raise ValueError("sample_max_age_s must be positive")
            if limit.gpu_memory_percent_max is not None and (
                isinstance(limit.gpu_memory_percent_max, bool)
                or not isinstance(limit.gpu_memory_percent_max, (int, float))
                or not isfinite(limit.gpu_memory_percent_max)
                or not 0 < limit.gpu_memory_percent_max <= 100
            ):
                raise ValueError("GPU memory limit must be within (0, 100]")
            self._limits[source] = limit
            self._state[source] = HealthState.UNKNOWN

    @staticmethod
    def _number(value: object) -> bool:
        return (not isinstance(value, bool) and isinstance(value, (int, float))
                and isfinite(value))

    def evaluate(self, sample: DiagnosticSample, *, now_s: float) -> DiagnosticResult:
        if not self._number(now_s) or now_s < 0:
            raise ValueError("now_s must be finite and non-negative")
        if not isinstance(sample, DiagnosticSample):
            return DiagnosticResult("unknown", HealthState.DEGRADED, ("INVALID_SAMPLE_TYPE",), None)
        source = sample.source_id if isinstance(sample.source_id, str) else "unknown"
        if source not in self._limits:
            return DiagnosticResult(source, HealthState.DEGRADED, ("UNCOMMISSIONED_DIAGNOSTIC_SOURCE",), None)
        if self._state[source] is HealthState.FAULT_LATCHED:
            return DiagnosticResult(source, HealthState.FAULT_LATCHED, ("CRITICAL_FAULT_LATCHED",), None)
        limits = self._limits[source]
        if not self._number(sample.timestamp_s) or sample.timestamp_s < 0:
            self._state[source] = HealthState.DEGRADED
            return DiagnosticResult(source, self._state[source], ("INVALID_SAMPLE_TIMESTAMP",), None)
        age = now_s - sample.timestamp_s
        if age < 0 or age > limits.sample_max_age_s:
            self._state[source] = HealthState.DEGRADED
            return DiagnosticResult(source, self._state[source], ("SAMPLE_FUTURE_OR_STALE",), age)
        if type(sample.heartbeat_ok) is not bool or type(sample.critical_fault) is not bool:
            self._state[source] = HealthState.DEGRADED
            return DiagnosticResult(source, self._state[source], ("INVALID_HEALTH_FLAGS",), age)
        if sample.critical_fault:
            self._state[source] = HealthState.FAULT_LATCHED
            return DiagnosticResult(source, self._state[source], ("CRITICAL_FAULT",), age)
        reasons: list[str] = []
        if not sample.heartbeat_ok:
            reasons.append("HEARTBEAT_MISSING")
        for field, value, maximum in (
            ("CPU", sample.cpu_percent, limits.cpu_percent_max),
            ("MEMORY", sample.memory_percent, limits.memory_percent_max),
            ("TEMPERATURE", sample.temperature_c, limits.temperature_c_max),
        ):
            if not self._number(value):
                reasons.append(f"{field}_METRIC_INVALID")
            elif value > maximum:
                reasons.append(f"{field}_LIMIT_EXCEEDED")
        if self._number(sample.cpu_percent) and not 0 <= sample.cpu_percent <= 100:
            reasons.append("CPU_METRIC_OUT_OF_RANGE")
        if self._number(sample.memory_percent) and not 0 <= sample.memory_percent <= 100:
            reasons.append("MEMORY_METRIC_OUT_OF_RANGE")
        if limits.gpu_memory_percent_max is not None:
            if not self._number(sample.gpu_memory_percent):
                reasons.append("GPU_MEMORY_METRIC_MISSING_OR_INVALID")
            elif not 0 <= sample.gpu_memory_percent <= 100:
                reasons.append("GPU_MEMORY_METRIC_OUT_OF_RANGE")
            elif sample.gpu_memory_percent > limits.gpu_memory_percent_max:
                reasons.append("GPU_MEMORY_LIMIT_EXCEEDED")
        self._state[source] = HealthState.DEGRADED if reasons else HealthState.HEALTHY
        return DiagnosticResult(source, self._state[source], tuple(reasons), age)

    def acknowledge_recovery(self, source_id: str, *, explicit_inspection_passed: bool) -> DiagnosticResult:
        if not isinstance(source_id, str) or source_id not in self._state:
            return DiagnosticResult(source_id, HealthState.DEGRADED, ("UNKNOWN_SOURCE",), None)
        if type(explicit_inspection_passed) is not bool or not explicit_inspection_passed:
            return DiagnosticResult(source_id, self._state[source_id], ("RECOVERY_NOT_AUTHORISED",), None)
        self._state[source_id] = HealthState.UNKNOWN
        return DiagnosticResult(source_id, HealthState.UNKNOWN, ("INSPECTION_ACKNOWLEDGED_REQUIRES_FRESH_SAMPLE",), None)

    def snapshot(self) -> dict[str, HealthState]:
        return dict(self._state)
