"""Software-only kinematics, path-advisory, charging and recovery contracts.

No function in this module sends commands to motors, chargers or hardware.
"""
from __future__ import annotations

import math
from datetime import datetime

_DENIED = {
    "motor_command_authority": False,
    "charge_enable_authority": False,
    "physical_recovery_authority": False,
}


def _finite_number(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        return math.isfinite(float(value))
    except (OverflowError, TypeError, ValueError):
        return False


def compute_differential_drive_kinematics(*, linear_velocity_m_s,
                                           angular_velocity_rad_s,
                                           wheel_radius_m, track_width_m,
                                           max_wheel_speed_rad_s):
    """Return wheel-speed calculations for simulation/review, never motor commands."""
    values = (linear_velocity_m_s, angular_velocity_rad_s, wheel_radius_m,
              track_width_m, max_wheel_speed_rad_s)
    if not all(_finite_number(v) for v in values):
        return {"state": "HOLD", "reasons": ["kinematic_input_nonfinite_or_invalid"], **_DENIED}
    if wheel_radius_m <= 0 or track_width_m <= 0 or max_wheel_speed_rad_s <= 0:
        return {"state": "HOLD", "reasons": ["drive_geometry_or_limit_not_positive"], **_DENIED}
    left = (linear_velocity_m_s - angular_velocity_rad_s * track_width_m / 2.0) / wheel_radius_m
    right = (linear_velocity_m_s + angular_velocity_rad_s * track_width_m / 2.0) / wheel_radius_m
    if not _finite_number(left) or not _finite_number(right):
        return {"state": "HOLD", "reasons": ["calculated_wheel_speed_out_of_numeric_range"], **_DENIED}
    if max(abs(left), abs(right)) > max_wheel_speed_rad_s:
        return {"state": "HOLD", "reasons": ["calculated_wheel_speed_exceeds_supplied_limit"], **_DENIED}
    return {
        "state": "KINEMATICS_VALID_FOR_SIMULATION_ONLY",
        "left_wheel_rad_s": round(left, 9),
        "right_wheel_rad_s": round(right, 9),
        "reasons": ["ideal_differential_drive_model_only_no_motor_or_load_validation"],
        **_DENIED,
    }


def select_obstacle_avoidance_candidate(*, candidates, required_clearance_mm,
                                        pose_confidence, minimum_pose_confidence,
                                        map_fresh, evidence_ref):
    """Select a conservative path candidate from caller-supplied clearances only."""
    if (not _finite_number(required_clearance_mm) or required_clearance_mm < 0
            or not _finite_number(pose_confidence)
            or not _finite_number(minimum_pose_confidence)
            or not 0 <= pose_confidence <= 1
            or not 0 <= minimum_pose_confidence <= 1
            or not isinstance(map_fresh, bool)
            or not isinstance(evidence_ref, str) or not evidence_ref.strip()
            or not isinstance(candidates, list) or not candidates):
        return {"state": "HOLD", "reasons": ["path_planning_input_invalid_or_missing"], **_DENIED}
    if not map_fresh or pose_confidence < minimum_pose_confidence:
        return {"state": "HOLD", "reasons": ["map_stale_or_pose_confidence_below_supplied_limit"], **_DENIED}
    eligible = []
    for item in candidates:
        if not isinstance(item, dict) or set(item) != {"path_id", "segment_clearances_mm", "collision_free", "evidence_ref"}:
            return {"state": "HOLD", "reasons": ["candidate_path_schema_invalid"], **_DENIED}
        if (not isinstance(item["path_id"], str) or not item["path_id"].strip()
                or not isinstance(item["evidence_ref"], str) or not item["evidence_ref"].strip()
                or not isinstance(item["collision_free"], bool)
                or not isinstance(item["segment_clearances_mm"], list)
                or not item["segment_clearances_mm"]):
            return {"state": "HOLD", "reasons": ["candidate_path_identity_or_clearance_missing"], **_DENIED}
        clearances = item["segment_clearances_mm"]
        if not all(_finite_number(v) and v >= 0 for v in clearances):
            return {"state": "HOLD", "reasons": ["candidate_clearance_invalid"], **_DENIED}
        minimum = min(clearances)
        if item["collision_free"] and minimum >= required_clearance_mm:
            eligible.append((minimum, item["path_id"], item["evidence_ref"]))
    if not eligible:
        return {"state": "HOLD", "reasons": ["no_candidate_meets_supplied_clearance_limit"], **_DENIED}
    # Deterministic: highest minimum clearance first, then lexicographic path ID.
    eligible.sort(key=lambda x: (-x[0], x[1]))
    margin, path_id, path_evidence = eligible[0]
    return {
        "state": "ADVISORY_PATH_CANDIDATE_NOT_MOTION_AUTHORIZED",
        "path_id": path_id,
        "minimum_segment_clearance_mm": margin,
        "evidence_ref": evidence_ref,
        "path_evidence_ref": path_evidence,
        "reasons": ["caller_supplied_map_and_clearances_only_no_sensor_or_motion_validation"],
        **_DENIED,
    }


def evaluate_charge_start_preconditions(*, local_request, dock_contact_reported,
                                        bms_ready_reported, thermal_ok_reported,
                                        charge_inhibit_clear_reported, evidence_ref):
    """Check supplied prerequisites; never initiates or authorises charging."""
    values = (local_request, dock_contact_reported, bms_ready_reported,
              thermal_ok_reported, charge_inhibit_clear_reported)
    if any(not isinstance(v, bool) for v in values):
        return {"state": "HOLD", "reasons": ["charge_precondition_unknown_or_invalid"], **_DENIED}
    if not isinstance(evidence_ref, str) or not evidence_ref.strip():
        return {"state": "HOLD", "reasons": ["charge_evidence_missing"], **_DENIED}
    if not all(values):
        return {"state": "CHARGE_START_DENIED",
                "reasons": ["one_or_more_supplied_charge_preconditions_not_met"], **_DENIED}
    return {"state": "CHARGE_PRECONDITIONS_REPORTED_READY_FOR_HARDWARE_REVIEW",
            "reasons": ["supplied_boolean_states_are_not_bms_or_charger_verification"],
            "evidence_ref": evidence_ref, **_DENIED}


def _aware_timestamp(value):
    if not isinstance(value, str) or not value.strip():
        return False
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return False
    return parsed.tzinfo is not None and parsed.utcoffset() is not None


def validate_mechanical_inspection_record(record):
    """Validate a human-entered inspection record; do not diagnose structure."""
    if not isinstance(record, dict) or set(record) != {"asset_id", "inspector_id", "observed_at", "findings"}:
        return {"state": "HOLD", "reasons": ["inspection_record_schema_invalid"],
                "structural_integrity_verified": False}
    if any(not isinstance(record[k], str) or not record[k].strip()
           for k in ("asset_id", "inspector_id")) or not _aware_timestamp(record["observed_at"]):
        return {"state": "HOLD", "reasons": ["inspection_identity_or_timestamp_invalid"],
                "structural_integrity_verified": False}
    findings = record["findings"]
    if not isinstance(findings, list) or not findings:
        return {"state": "HOLD", "reasons": ["inspection_findings_missing"],
                "structural_integrity_verified": False}
    statuses = []
    for finding in findings:
        if not isinstance(finding, dict) or set(finding) != {"item_id", "status", "evidence_ref"}:
            return {"state": "HOLD", "reasons": ["inspection_finding_schema_invalid"],
                    "structural_integrity_verified": False}
        if (not isinstance(finding["item_id"], str) or not finding["item_id"].strip()
                or not isinstance(finding["status"], str)
                or finding["status"] not in {"PASS", "DEFECT", "UNKNOWN"}
                or not isinstance(finding["evidence_ref"], str) or not finding["evidence_ref"].strip()):
            return {"state": "HOLD", "reasons": ["inspection_finding_value_or_evidence_invalid"],
                    "structural_integrity_verified": False}
        statuses.append(finding["status"])
    if len({f["item_id"] for f in findings}) != len(findings):
        return {"state": "HOLD", "reasons": ["duplicate_inspection_item_id"],
                "structural_integrity_verified": False}
    state = ("MECHANICAL_DEFECT_REPORTED" if "DEFECT" in statuses else
             "INSPECTION_RECORDED_WITH_UNKNOWN_FINDINGS" if "UNKNOWN" in statuses else
             "INSPECTION_RECORDED_NOT_STRUCTURAL_CERTIFICATION")
    return {"state": state, "finding_count": len(findings),
            "defect_count": statuses.count("DEFECT"), "unknown_count": statuses.count("UNKNOWN"),
            "reasons": ["human_recorded_checklist_only_no_structural_diagnosis_or_interval_approval"],
            "structural_integrity_verified": False}


def evaluate_manual_recovery_policy(*, local_operator_present, drive_isolation_feedback_ok,
                                    brake_safe_for_manual_recovery, load_secured,
                                    area_clear, evidence_ref):
    """Assess recovery prerequisites without releasing brakes or enabling movement."""
    values = (local_operator_present, drive_isolation_feedback_ok,
              brake_safe_for_manual_recovery, load_secured, area_clear)
    if any(not isinstance(v, bool) for v in values):
        return {"state": "HOLD", "reasons": ["manual_recovery_state_unknown_or_invalid"],
                "physical_recovery_authority": False}
    if not isinstance(evidence_ref, str) or not evidence_ref.strip():
        return {"state": "HOLD", "reasons": ["manual_recovery_evidence_missing"],
                "physical_recovery_authority": False}
    if not all(values):
        return {"state": "MANUAL_RECOVERY_DENIED",
                "reasons": ["operator_isolation_brake_load_or_area_precondition_not_met"],
                "physical_recovery_authority": False}
    return {"state": "MANUAL_RECOVERY_REVIEW_READY_NOT_TRANSPORT_AUTHORIZED",
            "reasons": ["supplied_status_only_no_physical_isolation_or_brake_proof"],
            "physical_recovery_authority": False, "evidence_ref": evidence_ref}
