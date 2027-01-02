"""Fail-closed software contracts for safety feedback, cable routes, boot and EMC.

All inputs are supplied evidence/telemetry. This module cannot actuate hardware,
authenticate a hardware root of trust, inspect CAD geometry, or certify EMC.
"""
from __future__ import annotations

import math
import re


_DENIED = {
    "hardware_actuation_authority": False,
    "physical_verification": False,
}


def _finite_number(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        return math.isfinite(float(value))
    except (OverflowError, TypeError, ValueError):
        return False


def evaluate_estop_feedback(*, estop_channel_a_healthy, estop_channel_b_healthy,
                            estop_actuator_released, feedback_timestamp_valid,
                            feedback_evidence_ref):
    """Classify dual-channel E-stop feedback; never claims a physical E-stop exists."""
    values = (estop_channel_a_healthy, estop_channel_b_healthy,
              estop_actuator_released, feedback_timestamp_valid)
    if any(not isinstance(v, bool) for v in values):
        return {"state": "HOLD", "reasons": ["estop_feedback_unknown_or_invalid"], **_DENIED}
    if not isinstance(feedback_evidence_ref, str) or not feedback_evidence_ref.strip():
        return {"state": "HOLD", "reasons": ["estop_feedback_evidence_missing"], **_DENIED}
    if not estop_channel_a_healthy or not estop_channel_b_healthy:
        return {"state": "E_STOP_FEEDBACK_FAULT_LATCH_REQUIRED",
                "reasons": ["dual_channel_feedback_fault_or_disagreement"], **_DENIED}
    if not estop_actuator_released:
        return {"state": "E_STOP_ACTIVE",
                "reasons": ["estop_feedback_reports_actuated"], **_DENIED}
    if not feedback_timestamp_valid:
        return {"state": "HOLD", "reasons": ["estop_feedback_timestamp_invalid"], **_DENIED}
    return {"state": "E_STOP_FEEDBACK_CONSISTENT_FOR_REVIEW",
            "reasons": ["supplied_feedback_only_circuit_and_stop_performance_not_verified"],
            "evidence_ref": feedback_evidence_ref, **_DENIED}


def evaluate_motor_restart_interlock(*, estop_feedback_healthy,
                                     drive_inhibit_feedback_asserted,
                                     brake_feedback_safe, fault_latched,
                                     local_reset_edge, separate_start_edge,
                                     all_safety_inputs_valid, power_recovery_seen,
                                     evidence_ref):
    """Require a distinct local reset then distinct start; output is review-only."""
    values = (estop_feedback_healthy, drive_inhibit_feedback_asserted,
              brake_feedback_safe, fault_latched, local_reset_edge,
              separate_start_edge, all_safety_inputs_valid, power_recovery_seen)
    if any(not isinstance(v, bool) for v in values):
        return {"state": "HOLD", "reasons": ["restart_interlock_input_unknown_or_invalid"], **_DENIED}
    if not isinstance(evidence_ref, str) or not evidence_ref.strip():
        return {"state": "HOLD", "reasons": ["restart_interlock_evidence_missing"], **_DENIED}
    if not estop_feedback_healthy or not drive_inhibit_feedback_asserted or not brake_feedback_safe:
        return {"state": "RESTART_INHIBIT_FAULT_LATCHED",
                "reasons": ["estop_drive_inhibit_or_brake_feedback_not_safe"], **_DENIED}
    if power_recovery_seen:
        return {"state": "RESTART_LATCHED_AFTER_POWER_RECOVERY",
                "reasons": ["power_recovery_requires_new_local_reset_and_separate_start"], **_DENIED}
    if not all_safety_inputs_valid:
        return {"state": "RESTART_INHIBITED",
                "reasons": ["safety_inputs_not_valid"], **_DENIED}
    if fault_latched and not local_reset_edge:
        return {"state": "LOCAL_RESET_REQUIRED",
                "reasons": ["fault_latch_requires_deliberate_local_reset"], **_DENIED}
    if local_reset_edge and separate_start_edge:
        return {"state": "HOLD",
                "reasons": ["reset_and_start_must_be_separate_events"], **_DENIED}
    if fault_latched and local_reset_edge:
        return {"state": "RESET_ACCEPTANCE_REQUIRES_HARDWARE_REVIEW",
                "reasons": ["reset_does_not_start_or_enable_motion"], **_DENIED}
    if separate_start_edge:
        return {"state": "START_REQUEST_HELD_FOR_HARDWARE_REVIEW",
                "reasons": ["separate_start_observed_no_drive_authority"], **_DENIED}
    return {"state": "RESTART_INHIBITED",
            "reasons": ["no_authorized_hardware_reset_and_start_sequence"], **_DENIED}


def validate_cable_route_evidence(*, route_id, segments, min_bend_radius_mm,
                                  min_edge_clearance_mm, min_service_loop_mm,
                                  evidence_ref):
    """Validate declared harness-routing metrics; does not calculate CAD geometry."""
    if not isinstance(route_id, str) or not route_id.strip():
        return {"state": "HOLD", "reasons": ["route_identity_missing"], **_DENIED}
    if not isinstance(evidence_ref, str) or not evidence_ref.strip():
        return {"state": "HOLD", "reasons": ["route_evidence_missing"], **_DENIED}
    limits = (min_bend_radius_mm, min_edge_clearance_mm, min_service_loop_mm)
    if any(isinstance(v, bool) or not isinstance(v, (int, float))
           or not _finite_number(v) or v < 0 for v in limits):
        return {"state": "HOLD", "reasons": ["routing_acceptance_limits_invalid"], **_DENIED}
    if not isinstance(segments, list) or not segments:
        return {"state": "HOLD", "reasons": ["route_segments_missing"], **_DENIED}
    required = {"segment_id", "bend_radius_mm", "edge_clearance_mm",
                "strain_relief_at_start", "strain_relief_at_end",
                "abrasion_protection", "service_loop_mm"}
    seen, failures = set(), []
    for segment in segments:
        if not isinstance(segment, dict) or set(segment) != required:
            return {"state": "HOLD", "reasons": ["route_segment_schema_invalid"], **_DENIED}
        sid = segment["segment_id"]
        if not isinstance(sid, str) or not sid.strip():
            return {"state": "HOLD", "reasons": ["route_segment_id_missing_or_duplicate"], **_DENIED}
        canonical_sid = sid.strip().casefold()
        if canonical_sid in seen:
            return {"state": "HOLD", "reasons": ["route_segment_id_missing_or_duplicate"], **_DENIED}
        seen.add(canonical_sid)
        for key in ("bend_radius_mm", "edge_clearance_mm", "service_loop_mm"):
            value = segment[key]
            if isinstance(value, bool) or not isinstance(value, (int, float)) or not _finite_number(value) or value < 0:
                return {"state": "HOLD", "reasons": ["route_metric_invalid:" + sid + ":" + key], **_DENIED}
        for key in ("strain_relief_at_start", "strain_relief_at_end", "abrasion_protection"):
            if not isinstance(segment[key], bool):
                return {"state": "HOLD", "reasons": ["route_protection_state_unknown:" + sid], **_DENIED}
        if segment["bend_radius_mm"] < min_bend_radius_mm:
            failures.append(sid + ":bend_radius")
        if segment["edge_clearance_mm"] < min_edge_clearance_mm:
            failures.append(sid + ":edge_clearance")
        if segment["service_loop_mm"] < min_service_loop_mm:
            failures.append(sid + ":service_loop")
        if not segment["strain_relief_at_start"] or not segment["strain_relief_at_end"]:
            failures.append(sid + ":strain_relief")
        if not segment["abrasion_protection"]:
            failures.append(sid + ":abrasion_protection")
    return {
        "state": "ROUTE_EVIDENCE_REJECTED" if failures else "ROUTE_EVIDENCE_MEETS_DECLARED_LIMITS_FOR_REVIEW",
        "route_id": route_id, "segment_count": len(segments),
        "failed_checks": tuple(failures),
        "reasons": ["supplied_metrics_only_no_native_cad_geometry_or_physical_harness_inspection"],
        "evidence_ref": evidence_ref, **_DENIED,
    }


def evaluate_secure_boot_attestation(*, secure_boot_enabled, signature_chain_verified,
                                     measured_boot_verified, rollback_protection_enabled,
                                     hardware_root_of_trust_identified, boot_measurement_sha256,
                                     firmware_version, target_hardware_id, evidence_ref):
    """Gate supplied platform-attestation claims; no signature or hardware proof is performed."""
    flags = (secure_boot_enabled, signature_chain_verified, measured_boot_verified,
             rollback_protection_enabled, hardware_root_of_trust_identified)
    if any(not isinstance(v, bool) for v in flags):
        return {"state": "HOLD", "reasons": ["boot_attestation_state_unknown_or_invalid"], **_DENIED}
    strings = (boot_measurement_sha256, firmware_version, target_hardware_id, evidence_ref)
    if any(not isinstance(v, str) or not v.strip() for v in strings):
        return {"state": "HOLD", "reasons": ["boot_attestation_identity_or_evidence_missing"], **_DENIED}
    if not re.fullmatch(r"[0-9a-fA-F]{64}", boot_measurement_sha256):
        return {"state": "HOLD", "reasons": ["boot_measurement_digest_invalid"], **_DENIED}
    if not all(flags):
        return {"state": "BOOT_INTEGRITY_NOT_ESTABLISHED",
                "reasons": ["secure_boot_signature_measurement_rollback_or_root_of_trust_gate_missing"], **_DENIED}
    return {"state": "ATTESTATION_CLAIMS_READY_FOR_INDEPENDENT_PLATFORM_REVIEW",
            "firmware_version": firmware_version, "target_hardware_id": target_hardware_id,
            "boot_measurement_sha256": boot_measurement_sha256.lower(),
            "reasons": ["caller_supplied_attestation_claims_only_no_cryptographic_or_hardware_verification"],
            "cryptographic_signature_verified_by_this_module": False, **_DENIED}


def evaluate_emc_resilience_telemetry(*, baseline, observed, evidence_ref):
    """Detect supplied digital symptoms of interference/reset; not an EMC immunity test."""
    required = {"watchdog_reset_count", "controller_reset_count",
                "communication_crc_error_count", "sensor_dropout_count",
                "safety_input_disagreement_count"}
    if not isinstance(baseline, dict) or not isinstance(observed, dict) or set(baseline) != required or set(observed) != required:
        return {"state": "HOLD", "reasons": ["emc_telemetry_schema_invalid"], **_DENIED}
    if not isinstance(evidence_ref, str) or not evidence_ref.strip():
        return {"state": "HOLD", "reasons": ["emc_telemetry_evidence_missing"], **_DENIED}
    for label, record in (("baseline", baseline), ("observed", observed)):
        for key, value in record.items():
            if (isinstance(value, bool) or not isinstance(value, int)
                    or value < 0 or value > 9_223_372_036_854_775_807):
                return {"state": "HOLD", "reasons": [label + "_counter_invalid:" + key], **_DENIED}
    deltas = {key: observed[key] - baseline[key] for key in required}
    if any(value < 0 for value in deltas.values()):
        return {"state": "HOLD", "reasons": ["counter_reset_or_rollover_requires_new_baseline"], **_DENIED}
    anomalies = tuple(sorted(key for key, value in deltas.items() if value > 0))
    return {
        "state": "INTERFERENCE_SYMPTOMS_DETECTED" if anomalies else "NO_COUNTER_ANOMALY_IN_SUPPLIED_WINDOW",
        "counter_deltas": deltas, "anomalous_counters": anomalies,
        "reasons": ["telemetry_symptom_screen_only_no_emissions_or_immunity_or_safety_proof"],
        "evidence_ref": evidence_ref, **_DENIED,
    }
