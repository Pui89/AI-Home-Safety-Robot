"""Mission orchestration proposals for AI HOME.

This module is deliberately actuator-free. It selects mission intents only; a
separately qualified safety controller must authorize any physical motion.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from math import isfinite
from typing import Iterable, Optional


class MissionMode(str, Enum):
    IDLE = "IDLE"
    PATROL = "PATROL"
    ZONE_WATCH = "ZONE_WATCH"
    RETURN_TO_DOCK = "RETURN_TO_DOCK"
    SAFE_HOLD = "SAFE_HOLD"
    COMPLETE = "COMPLETE"


class MissionEvent(str, Enum):
    START_PATROL = "START_PATROL"
    START_ZONE_WATCH = "START_ZONE_WATCH"
    INTERRUPT = "INTERRUPT"
    RESUME = "RESUME"
    RETURN_TO_DOCK = "RETURN_TO_DOCK"
    CANCEL = "CANCEL"
    SAFETY_FAULT = "SAFETY_FAULT"
    CLEAR_SAFETY_FAULT = "CLEAR_SAFETY_FAULT"
    WAYPOINT_REACHED = "WAYPOINT_REACHED"
    DOCKED = "DOCKED"


@dataclass(frozen=True)
class MissionCommand:
    event: MissionEvent
    zone_id: Optional[str] = None
    timestamp_s: float = 0.0


@dataclass
class MissionSnapshot:
    mode: MissionMode
    active_zone_id: Optional[str]
    next_waypoint_id: Optional[str]
    completed_waypoints: tuple[str, ...]
    interrupted_mode: Optional[MissionMode]
    reason: str
    actuator_authority: bool = False


@dataclass
class MissionOrchestrator:
    """Deterministic mission state machine; no direct motor/charger authority."""

    allowed_zones: set[str]
    patrol_waypoints: dict[str, tuple[str, ...]]
    mode: MissionMode = MissionMode.IDLE
    active_zone_id: Optional[str] = None
    completed_waypoints: list[str] = field(default_factory=list)
    interrupted_mode: Optional[MissionMode] = None
    reason: str = "INITIALIZED"
    _waypoint_index: int = 0
    _safety_latched: bool = False

    def __post_init__(self) -> None:
        if not self.allowed_zones or any(not isinstance(z, str) or not z.strip() for z in self.allowed_zones):
            raise ValueError("allowed_zones must contain non-empty zone IDs")
        for zone, points in self.patrol_waypoints.items():
            if zone not in self.allowed_zones:
                raise ValueError("waypoint plan references an unknown zone")
            if len(set(points)) != len(points) or any(not isinstance(p, str) or not p.strip() for p in points):
                raise ValueError("waypoint IDs must be unique non-empty strings")

    def _plan(self) -> tuple[str, ...]:
        if self.active_zone_id is None:
            return ()
        return self.patrol_waypoints.get(self.active_zone_id, ())

    def _next(self) -> Optional[str]:
        plan = self._plan()
        return plan[self._waypoint_index] if self._waypoint_index < len(plan) else None

    def handle(self, command: MissionCommand, *, safety_healthy: bool) -> MissionSnapshot:
        if not isinstance(command, MissionCommand) or not isinstance(command.event, MissionEvent):
            raise ValueError("invalid mission command")
        if isinstance(command.timestamp_s, bool) or not isinstance(command.timestamp_s, (int, float)) or not isfinite(command.timestamp_s) or command.timestamp_s < 0:
            raise ValueError("timestamp_s must be a finite non-negative number")
        event = command.event

        # Faults are always accepted and latched. Recovery requires explicit
        # clear plus healthy diagnostics; no command can bypass this latch.
        if event == MissionEvent.SAFETY_FAULT or not safety_healthy:
            if self.mode not in (MissionMode.SAFE_HOLD, MissionMode.IDLE):
                self.interrupted_mode = self.mode
            self._safety_latched = True
            self.mode = MissionMode.SAFE_HOLD
            self.reason = "SAFETY_FAULT_LATCHED"
            return self.snapshot()

        if self._safety_latched:
            if event == MissionEvent.CLEAR_SAFETY_FAULT and safety_healthy:
                self._safety_latched = False
                self.mode = MissionMode.IDLE
                self.active_zone_id = None
                self._waypoint_index = 0
                self.completed_waypoints.clear()
                self.interrupted_mode = None
                self.reason = "FAULT_CLEARED_REQUIRES_NEW_MISSION"
            else:
                self.reason = "SAFETY_LATCH_REQUIRES_CLEAR"
            return self.snapshot()

        if event in (MissionEvent.START_PATROL, MissionEvent.START_ZONE_WATCH):
            zone = command.zone_id
            if zone not in self.allowed_zones:
                self.reason = "REJECTED_UNKNOWN_ZONE"
                return self.snapshot()
            if self.mode not in (MissionMode.IDLE, MissionMode.COMPLETE):
                self.reason = "REJECTED_MISSION_ALREADY_ACTIVE"
                return self.snapshot()
            self.active_zone_id = zone
            self._waypoint_index = 0
            self.completed_waypoints.clear()
            self.mode = MissionMode.PATROL if event == MissionEvent.START_PATROL else MissionMode.ZONE_WATCH
            self.reason = "MISSION_STARTED"
        elif event == MissionEvent.INTERRUPT:
            if self.mode in (MissionMode.PATROL, MissionMode.ZONE_WATCH):
                self.interrupted_mode = self.mode
                self.mode = MissionMode.IDLE
                self.reason = "MISSION_INTERRUPTED"
            else:
                self.reason = "NO_INTERRUPTIBLE_MISSION"
        elif event == MissionEvent.RESUME:
            if self.mode == MissionMode.IDLE and self.interrupted_mode in (MissionMode.PATROL, MissionMode.ZONE_WATCH):
                self.mode = self.interrupted_mode
                self.interrupted_mode = None
                self.reason = "MISSION_RESUMED"
            else:
                self.reason = "NO_RESUMABLE_MISSION"
        elif event == MissionEvent.RETURN_TO_DOCK:
            self.mode = MissionMode.RETURN_TO_DOCK
            self.reason = "DOCKING_REQUESTED"
        elif event == MissionEvent.DOCKED:
            if self.mode == MissionMode.RETURN_TO_DOCK:
                self.mode = MissionMode.COMPLETE
                self.reason = "DOCK_CONTACT_REPORTED"
            else:
                self.reason = "UNEXPECTED_DOCKED_EVENT"
        elif event == MissionEvent.WAYPOINT_REACHED:
            expected = self._next()
            if self.mode not in (MissionMode.PATROL, MissionMode.ZONE_WATCH) or expected is None:
                self.reason = "UNEXPECTED_WAYPOINT_EVENT"
            elif command.zone_id is not None and command.zone_id != expected:
                self.reason = "REJECTED_OUT_OF_ORDER_WAYPOINT"
            else:
                self.completed_waypoints.append(expected)
                self._waypoint_index += 1
                if self._next() is None:
                    self.mode = MissionMode.COMPLETE
                    self.reason = "MISSION_WAYPOINTS_COMPLETE"
                else:
                    self.reason = "WAYPOINT_ACCEPTED"
        elif event == MissionEvent.CANCEL:
            self.mode = MissionMode.IDLE
            self.active_zone_id = None
            self._waypoint_index = 0
            self.completed_waypoints.clear()
            self.interrupted_mode = None
            self.reason = "MISSION_CANCELLED"
        else:
            self.reason = "EVENT_NOT_APPLICABLE"
        return self.snapshot()

    def snapshot(self) -> MissionSnapshot:
        return MissionSnapshot(
            mode=self.mode,
            active_zone_id=self.active_zone_id,
            next_waypoint_id=self._next(),
            completed_waypoints=tuple(self.completed_waypoints),
            interrupted_mode=self.interrupted_mode,
            reason=self.reason,
            actuator_authority=False,
        )
