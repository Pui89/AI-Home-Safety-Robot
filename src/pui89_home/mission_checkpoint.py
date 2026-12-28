"""Versioned, fail-closed mission checkpointing for AI HOME.

Checkpoint integrity is for accidental corruption detection, not authentication.
A restored mission is ALWAYS placed in SAFE_HOLD and never auto-resumed.
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from math import isfinite
from typing import Any

from .mission import MissionCommand, MissionEvent, MissionMode, MissionOrchestrator


SCHEMA_VERSION = 1
MAX_CHECKPOINT_BYTES = 16_384


@dataclass(frozen=True)
class RestoreResult:
    restored: bool
    reason: str
    actuator_authority: bool = False


def _canonical(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")


def _plan_digest(mission: MissionOrchestrator) -> str:
    plan = {
        "allowed_zones": sorted(mission.allowed_zones),
        "patrol_waypoints": {z: list(mission.patrol_waypoints[z]) for z in sorted(mission.patrol_waypoints)},
    }
    return hashlib.sha256(_canonical(plan)).hexdigest()


def _reject_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def create_checkpoint(mission: MissionOrchestrator, *, saved_at_s: float) -> str:
    if isinstance(saved_at_s, bool) or not isinstance(saved_at_s, (int, float)) or not isfinite(saved_at_s) or saved_at_s < 0:
        raise ValueError("saved_at_s must be finite and non-negative")
    state = {
        "mode": mission.mode.value,
        "active_zone_id": mission.active_zone_id,
        "completed_waypoints": list(mission.completed_waypoints),
        "interrupted_mode": mission.interrupted_mode.value if mission.interrupted_mode else None,
        "reason": mission.reason,
    }
    body = {
        "schema_version": SCHEMA_VERSION,
        "saved_at_s": float(saved_at_s),
        "plan_sha256": _plan_digest(mission),
        "state": state,
    }
    envelope = dict(body)
    envelope["sha256"] = hashlib.sha256(_canonical(body)).hexdigest()
    encoded = _canonical(envelope).decode("utf-8")
    if len(encoded.encode("utf-8")) > MAX_CHECKPOINT_BYTES:
        raise ValueError("checkpoint exceeds size limit")
    return encoded


def restore_checkpoint(
    mission: MissionOrchestrator,
    checkpoint: str,
    *,
    now_s: float,
    max_age_s: float = 86_400.0,
    future_tolerance_s: float = 0.05,
) -> RestoreResult:
    def fail(reason: str) -> RestoreResult:
        # Corrupt, stale or incompatible state always latches the mission.
        mission.handle(
            MissionCommand(MissionEvent.SAFETY_FAULT, timestamp_s=max(0.0, float(now_s)) if isinstance(now_s, (int, float)) and not isinstance(now_s, bool) and isfinite(now_s) else 0.0),
            safety_healthy=False,
        )
        mission.reason = reason
        return RestoreResult(False, reason, False)

    if isinstance(now_s, bool) or not isinstance(now_s, (int, float)) or not isfinite(now_s) or now_s < 0:
        return fail("INVALID_REFERENCE_TIME")
    if isinstance(max_age_s, bool) or not isinstance(max_age_s, (int, float)) or not isfinite(max_age_s) or max_age_s <= 0:
        return fail("INVALID_MAX_AGE")
    if isinstance(future_tolerance_s, bool) or not isinstance(future_tolerance_s, (int, float)) or not isfinite(future_tolerance_s) or future_tolerance_s < 0:
        return fail("INVALID_FUTURE_TOLERANCE")
    if not isinstance(checkpoint, str):
        return fail("INVALID_CHECKPOINT_SIZE_OR_TYPE")
    try:
        checkpoint_size = len(checkpoint.encode("utf-8"))
    except UnicodeEncodeError:
        return fail("INVALID_CHECKPOINT_ENCODING")
    if checkpoint_size > MAX_CHECKPOINT_BYTES:
        return fail("INVALID_CHECKPOINT_SIZE_OR_TYPE")
    try:
        envelope = json.loads(checkpoint, object_pairs_hook=_reject_duplicate_keys)
    except (ValueError, TypeError, json.JSONDecodeError):
        return fail("INVALID_CHECKPOINT_JSON")
    if not isinstance(envelope, dict) or set(envelope) != {"schema_version", "saved_at_s", "plan_sha256", "state", "sha256"}:
        return fail("INVALID_CHECKPOINT_SCHEMA")
    body = {k: envelope[k] for k in ("schema_version", "saved_at_s", "plan_sha256", "state")}
    if type(envelope["schema_version"]) is not int:
        return fail("INVALID_SCHEMA_VERSION_TYPE")
    if envelope["schema_version"] != SCHEMA_VERSION:
        return fail("UNSUPPORTED_SCHEMA_VERSION")
    if not isinstance(envelope["sha256"], str) or hashlib.sha256(_canonical(body)).hexdigest() != envelope["sha256"]:
        return fail("CHECKPOINT_INTEGRITY_FAILURE")
    saved_at = envelope["saved_at_s"]
    if isinstance(saved_at, bool) or not isinstance(saved_at, (int, float)) or not isfinite(saved_at) or saved_at < 0:
        return fail("INVALID_CHECKPOINT_TIME")
    age = now_s - saved_at
    if age > max_age_s:
        return fail("STALE_CHECKPOINT")
    if age < -future_tolerance_s:
        return fail("FUTURE_CHECKPOINT")
    if envelope["plan_sha256"] != _plan_digest(mission):
        return fail("MISSION_PLAN_MISMATCH")
    state = envelope["state"]
    required = {"mode", "active_zone_id", "completed_waypoints", "interrupted_mode", "reason"}
    if not isinstance(state, dict) or set(state) != required:
        return fail("INVALID_MISSION_STATE")
    try:
        previous_mode = MissionMode(state["mode"])
        interrupted = MissionMode(state["interrupted_mode"]) if state["interrupted_mode"] is not None else None
    except (ValueError, TypeError):
        return fail("INVALID_MISSION_MODE")
    zone = state["active_zone_id"]
    if zone is not None and (not isinstance(zone, str) or zone not in mission.allowed_zones):
        return fail("INVALID_ACTIVE_ZONE")
    completed = state["completed_waypoints"]
    if not isinstance(completed, list) or any(not isinstance(x, str) for x in completed):
        return fail("INVALID_COMPLETED_WAYPOINTS")
    plan = mission.patrol_waypoints.get(zone, ()) if zone is not None else ()
    if completed != list(plan[:len(completed)]):
        return fail("MISSION_PROGRESS_MISMATCH")
    if len(completed) > len(plan):
        return fail("MISSION_PROGRESS_OUT_OF_RANGE")
    if not isinstance(state["reason"], str):
        return fail("INVALID_MISSION_REASON")

    mission.active_zone_id = zone
    mission.completed_waypoints = list(completed)
    mission._waypoint_index = len(completed)
    mission.interrupted_mode = previous_mode if previous_mode in (MissionMode.PATROL, MissionMode.ZONE_WATCH, MissionMode.RETURN_TO_DOCK) else interrupted
    mission.mode = MissionMode.SAFE_HOLD
    mission._safety_latched = True
    mission.reason = "RESTART_RECOVERY_REQUIRES_EXPLICIT_CLEAR_AND_NEW_MISSION"
    return RestoreResult(True, "RESTORED_IN_SAFE_HOLD_NO_AUTO_RESUME", False)
