"""Canonical sensor gateway with fail-closed metadata and health checks.

Software integration scaffold only. It does not authenticate devices, synchronize
hardware clocks, calibrate sensors, fuse modalities, or authorize actuators.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from math import isfinite
from typing import Mapping, Optional

from .sensor_contracts import (
    ObservationDisposition, SensorEventValidator, SensorObservation,
)


class DeviceHealth(str, Enum):
    UNKNOWN = "UNKNOWN"
    HEALTHY = "HEALTHY"
    DEGRADED = "DEGRADED"
    DISCONNECTED = "DISCONNECTED"
    FAULT = "FAULT"


@dataclass(frozen=True)
class SensorSourceConfig:
    source_id: str
    frame_id: str
    clock_domain: str
    require_calibration: bool = True


@dataclass(frozen=True)
class CanonicalSensorEvent:
    source_id: str
    sequence: int
    source_timestamp_s: float
    receive_timestamp_s: float
    frame_id: str
    clock_domain: str
    calibration_id: Optional[str]
    calibration_valid: bool
    firmware_version: str
    provenance_ref: str
    x_m: float
    y_m: float
    z_m: float
    confidence: float
    valid: bool = True
    synchronized: bool = True


@dataclass(frozen=True)
class GatewayResult:
    disposition: ObservationDisposition
    reason: str
    source_id: Optional[str] = None
    accepted_sequence: Optional[int] = None
    receive_latency_s: Optional[float] = None
    device_health: DeviceHealth = DeviceHealth.UNKNOWN
    actuator_authority: bool = False

    @property
    def accepted(self) -> bool:
        return self.disposition is ObservationDisposition.ACCEPT


class SensorGateway:
    """Validate device metadata, freshness and source ordering before consumers."""

    def __init__(
        self,
        sources: Mapping[str, SensorSourceConfig],
        *,
        max_age_s: float = 0.5,
        future_tolerance_s: float = 0.05,
        max_receive_latency_s: float = 0.5,
        coordinate_limit_m: float = 100.0,
    ) -> None:
        if not sources:
            raise ValueError("at least one commissioned source is required")
        for key, config in sources.items():
            if not isinstance(config, SensorSourceConfig):
                raise ValueError("source configuration has invalid type")
            if (not isinstance(key, str) or not key.strip()
                    or not isinstance(config.source_id, str)
                    or key != config.source_id):
                raise ValueError("source map key must match a non-empty source_id")
            if (not isinstance(config.frame_id, str) or not config.frame_id.strip()
                    or not isinstance(config.clock_domain, str)
                    or not config.clock_domain.strip()):
                raise ValueError("frame_id and clock_domain are required")
            if type(config.require_calibration) is not bool:
                raise ValueError("require_calibration must be boolean")
        if (isinstance(max_receive_latency_s, bool)
                or not isinstance(max_receive_latency_s, (int, float))
                or not isfinite(max_receive_latency_s)
                or max_receive_latency_s <= 0):
            raise ValueError("max_receive_latency_s must be finite and positive")
        self.sources = dict(sources)
        self.max_receive_latency_s = float(max_receive_latency_s)
        self._validator = SensorEventValidator(
            set(sources), {c.frame_id for c in sources.values()},
            max_age_s=max_age_s,
            future_tolerance_s=future_tolerance_s,
            coordinate_limit_m=coordinate_limit_m,
        )
        self._health = {source_id: DeviceHealth.UNKNOWN for source_id in sources}

    @staticmethod
    def _finite(value: object) -> bool:
        return (not isinstance(value, bool) and isinstance(value, (int, float))
                and isfinite(value))

    def ingest(self, event: CanonicalSensorEvent) -> GatewayResult:
        def hold(reason: str, source: Optional[str] = None,
                 latency: Optional[float] = None) -> GatewayResult:
            if source in self._health:
                self._health[source] = DeviceHealth.DEGRADED
            return GatewayResult(
                ObservationDisposition.HOLD, reason, source,
                receive_latency_s=latency,
                device_health=self._health.get(source, DeviceHealth.UNKNOWN),
            )

        if not isinstance(event, CanonicalSensorEvent):
            return hold("INVALID_EVENT_TYPE")
        source = event.source_id if isinstance(event.source_id, str) else None
        if source not in self.sources:
            return hold("UNCOMMISSIONED_SOURCE", source)
        config = self.sources[source]
        # A driver-reported FAULT/DISCONNECTED state is latched. Valid-looking
        # samples cannot clear it; an explicit HEALTHY report is required.
        if self._health[source] in (DeviceHealth.FAULT, DeviceHealth.DISCONNECTED):
            return hold("DRIVER_HEALTH_NOT_RECOVERED", source)

        if not self._finite(event.receive_timestamp_s) or event.receive_timestamp_s < 0:
            return hold("INVALID_RECEIVE_TIMESTAMP", source)
        if not self._finite(event.source_timestamp_s):
            return hold("INVALID_SOURCE_TIMESTAMP", source)
        latency = event.receive_timestamp_s - event.source_timestamp_s
        if latency < -0.05:
            return hold("SOURCE_CLOCK_AHEAD_OF_RECEIVE_CLOCK", source, latency)
        if latency > self.max_receive_latency_s:
            return hold("RECEIVE_LATENCY_EXCEEDED", source, latency)
        if event.clock_domain != config.clock_domain:
            return hold("CLOCK_DOMAIN_MISMATCH", source, latency)
        if event.frame_id != config.frame_id:
            return hold("FRAME_MISMATCH", source, latency)
        if type(event.synchronized) is not bool or not event.synchronized:
            return hold("CLOCK_NOT_SYNCHRONIZED", source, latency)
        if config.require_calibration and (
            not isinstance(event.calibration_id, str)
            or not event.calibration_id.strip()
            or type(event.calibration_valid) is not bool
            or not event.calibration_valid
        ):
            return hold("CALIBRATION_UNAVAILABLE_OR_INVALID", source, latency)
        if not config.require_calibration and type(event.calibration_valid) is not bool:
            return hold("INVALID_CALIBRATION_STATUS", source, latency)
        if not isinstance(event.firmware_version, str) or not event.firmware_version.strip():
            return hold("FIRMWARE_VERSION_MISSING", source, latency)
        if not isinstance(event.provenance_ref, str) or not event.provenance_ref.strip():
            return hold("PROVENANCE_REFERENCE_MISSING", source, latency)

        observation = SensorObservation(
            source_id=source, sequence=event.sequence,
            timestamp_s=event.source_timestamp_s, frame_id=event.frame_id,
            x_m=event.x_m, y_m=event.y_m, z_m=event.z_m,
            confidence=event.confidence, valid=event.valid,
        )
        result = self._validator.validate(
            observation, now_s=event.receive_timestamp_s,
        )
        if result.disposition is ObservationDisposition.HOLD:
            return hold(result.reason, source, latency)

        self._health[source] = DeviceHealth.HEALTHY
        return GatewayResult(
            ObservationDisposition.ACCEPT, "GATEWAY_CONTRACT_VALIDATED",
            source, result.accepted_sequence, latency, DeviceHealth.HEALTHY, False,
        )

    def report_health(self, source_id: str, health: DeviceHealth) -> GatewayResult:
        """Accept explicit driver health; disconnected/fault states fail closed."""
        if not isinstance(source_id, str) or source_id not in self._health:
            return GatewayResult(
                ObservationDisposition.HOLD, "UNCOMMISSIONED_SOURCE",
                source_id if isinstance(source_id, str) else None,
            )
        if not isinstance(health, DeviceHealth):
            self._health[source_id] = DeviceHealth.DEGRADED
            return GatewayResult(
                ObservationDisposition.HOLD, "INVALID_HEALTH_STATE", source_id,
                device_health=DeviceHealth.DEGRADED,
            )
        self._health[source_id] = health
        disposition = (ObservationDisposition.ACCEPT
                       if health is DeviceHealth.HEALTHY
                       else ObservationDisposition.HOLD)
        return GatewayResult(
            disposition, "HEALTH_REPORTED" if disposition is ObservationDisposition.ACCEPT
            else "SOURCE_NOT_HEALTHY", source_id, device_health=health,
        )

    def health_snapshot(self) -> dict[str, DeviceHealth]:
        return dict(self._health)
