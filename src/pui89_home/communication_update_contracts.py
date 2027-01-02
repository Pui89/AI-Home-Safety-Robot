"""Fail-closed communication, multi-unit and update-package preflight contracts.

No function sends network traffic, authenticates a device, installs firmware,
verifies a cryptographic signature, or executes rollback.
"""
from __future__ import annotations

from datetime import datetime
import hashlib
import math
import re

_DENIED = {
    "remote_transport_authority": False,
    "coordination_authority": False,
    "firmware_install_authority": False,
    "rollback_execution_authority": False,
}


def _aware_time(value):
    if not isinstance(value, str) or not value.strip():
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        return None
    return parsed


def _finite_number(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        return math.isfinite(float(value))
    except (OverflowError, TypeError, ValueError):
        return False


def build_remote_notification_intent(*, owner_opt_in, destination_authenticated,
                                     transport_encryption_verified, notification,
                                     evidence_ref):
    """Build a data-minimised notification proposal; never transmits it."""
    flags = (owner_opt_in, destination_authenticated, transport_encryption_verified)
    if any(not isinstance(flag, bool) for flag in flags):
        return {"state": "HOLD", "reasons": ["notification_security_or_consent_state_unknown"],
                "remote_transport_authority": False, "notification_delivery_verified": False}
    if not isinstance(evidence_ref, str) or not evidence_ref.strip():
        return {"state": "HOLD", "reasons": ["notification_evidence_missing"],
                "remote_transport_authority": False, "notification_delivery_verified": False}
    if not all(flags):
        return {"state": "NOTIFICATION_DENIED",
                "reasons": ["explicit_opt_in_authentication_and_encryption_are_required"],
                "remote_transport_authority": False, "notification_delivery_verified": False}
    required = {"event_id", "event_type", "severity", "summary", "evidence_refs"}
    if not isinstance(notification, dict) or set(notification) != required:
        return {"state": "HOLD", "reasons": ["notification_payload_schema_invalid"],
                "remote_transport_authority": False, "notification_delivery_verified": False}
    if any(not isinstance(notification[k], str) or not notification[k].strip()
           for k in ("event_id", "event_type", "severity", "summary")):
        return {"state": "HOLD", "reasons": ["notification_identity_or_summary_missing"],
                "remote_transport_authority": False, "notification_delivery_verified": False}
    if notification["severity"] not in {"INFO", "WARNING", "URGENT"}:
        return {"state": "HOLD", "reasons": ["notification_severity_invalid"],
                "remote_transport_authority": False, "notification_delivery_verified": False}
    if len(notification["summary"]) > 240:
        return {"state": "HOLD", "reasons": ["notification_summary_exceeds_240_characters"],
                "remote_transport_authority": False, "notification_delivery_verified": False}
    refs = notification["evidence_refs"]
    if (not isinstance(refs, list) or not refs
            or any(not isinstance(x, str) or not x.strip() for x in refs)
            or len(set(refs)) != len(refs)):
        return {"state": "HOLD", "reasons": ["notification_evidence_refs_invalid"],
                "remote_transport_authority": False, "notification_delivery_verified": False}
    return {
        "state": "NOTIFICATION_INTENT_READY_FOR_TRANSPORT_REVIEW",
        "event_id": notification["event_id"],
        "event_type": notification["event_type"],
        "severity": notification["severity"],
        "summary": notification["summary"],
        "evidence_refs": tuple(refs),
        "evidence_ref": evidence_ref,
        "reasons": ["data_minimised_intent_only_no_network_send_or_delivery_claim"],
        "remote_transport_authority": False,
        "notification_delivery_verified": False,
    }


def reconcile_multi_unit_events(*, events, unit_registry_verified, now,
                                max_age_seconds):
    """Deterministically merge supplied events; no discovery, transport or device identity."""
    if not isinstance(unit_registry_verified, bool) or unit_registry_verified is not True:
        return {"state": "HOLD", "reasons": ["unit_registry_not_verified"], **_DENIED}
    if not isinstance(now, datetime) or now.tzinfo is None or now.utcoffset() is None:
        return {"state": "HOLD", "reasons": ["coordination_clock_invalid"], **_DENIED}
    if (isinstance(max_age_seconds, bool) or not isinstance(max_age_seconds, (int, float))
            or not _finite_number(max_age_seconds) or max_age_seconds < 0):
        return {"state": "HOLD", "reasons": ["event_age_limit_invalid"], **_DENIED}
    if not isinstance(events, list) or not events:
        return {"state": "HOLD", "reasons": ["event_list_missing"], **_DENIED}
    required = {"unit_id", "event_id", "sequence", "observed_at",
                "event_type", "severity", "evidence_ref"}
    seen_ids, seen_sequences, normalised = set(), set(), []
    for event in events:
        if not isinstance(event, dict) or set(event) != required:
            return {"state": "HOLD", "reasons": ["multi_unit_event_schema_invalid"], **_DENIED}
        for key in ("unit_id", "event_id", "event_type", "severity", "evidence_ref"):
            if not isinstance(event[key], str) or not event[key].strip():
                return {"state": "HOLD", "reasons": ["multi_unit_event_identity_or_evidence_missing"], **_DENIED}
        if event["severity"] not in {"INFO", "WARNING", "URGENT"}:
            return {"state": "HOLD", "reasons": ["multi_unit_event_severity_invalid"], **_DENIED}
        seq = event["sequence"]
        if isinstance(seq, bool) or not isinstance(seq, int) or seq < 1:
            return {"state": "HOLD", "reasons": ["multi_unit_sequence_invalid"], **_DENIED}
        if seq > 9_223_372_036_854_775_807:
            return {"state": "HOLD", "reasons": ["multi_unit_sequence_out_of_range"], **_DENIED}
        timestamp = _aware_time(event["observed_at"])
        if timestamp is None or timestamp > now or (now - timestamp).total_seconds() > max_age_seconds:
            return {"state": "HOLD", "reasons": ["multi_unit_event_time_invalid_stale_or_future"], **_DENIED}
        # Canonicalise identity only for duplicate detection. Preserve the
        # caller's original identifiers in the review output, but do not let
        # case or surrounding whitespace disguise a repeated event/unit.
        event_id_key = event["event_id"].strip().casefold()
        unit_id_key = event["unit_id"].strip().casefold()
        if event_id_key in seen_ids or (unit_id_key, seq) in seen_sequences:
            return {"state": "HOLD", "reasons": ["duplicate_event_id_or_unit_sequence"], **_DENIED}
        seen_ids.add(event_id_key)
        seen_sequences.add((unit_id_key, seq))
        normalised.append((timestamp, event["unit_id"], seq, event))
    normalised.sort(key=lambda item: (item[0], item[1], item[2]))
    merged = tuple({
        "unit_id": event["unit_id"], "event_id": event["event_id"],
        "sequence": event["sequence"], "event_type": event["event_type"],
        "severity": event["severity"], "evidence_ref": event["evidence_ref"],
    } for _, _, _, event in normalised)
    return {
        "state": "MULTI_UNIT_EVENT_MERGE_READY_FOR_HUMAN_REVIEW",
        "events": merged,
        "reasons": ["deterministic_merge_of_supplied_events_only_no_network_or_device_authentication"],
        **_DENIED,
    }



def _version_tuple(value):
    """Parse bounded numeric version components without unbounded int conversion."""
    if not isinstance(value, str) or not re.fullmatch(r"\d+(?:\.\d+){1,3}", value):
        return None
    parts = value.split(".")
    if any(len(part) > 10 for part in parts):
        return None
    numbers = tuple(int(part) for part in parts)
    if any(part > 2_147_483_647 for part in numbers):
        return None
    return numbers + (0,) * (4 - len(numbers))


def verify_update_package_preflight(*, manifest, payload, current_version,
                                    target_hardware_id):
    """Check payload digest/version/target only; cryptographic signature remains unverified."""
    required = {"package_id", "version", "target_hardware_id", "payload_sha256",
                "rollback_version", "rollback_payload_sha256", "evidence_ref"}
    if not isinstance(manifest, dict) or set(manifest) != required:
        return {"state": "HOLD", "reasons": ["update_manifest_schema_invalid"], **_DENIED}
    if not isinstance(payload, bytes) or not payload:
        return {"state": "HOLD", "reasons": ["update_payload_missing_or_not_bytes"], **_DENIED}
    if any(not isinstance(manifest[k], str) or not manifest[k].strip()
           for k in ("package_id", "version", "target_hardware_id", "payload_sha256",
                     "rollback_version", "rollback_payload_sha256", "evidence_ref")):
        return {"state": "HOLD", "reasons": ["update_manifest_identity_or_evidence_missing"], **_DENIED}
    if not isinstance(current_version, str) or not current_version.strip():
        return {"state": "HOLD", "reasons": ["current_version_missing"], **_DENIED}
    if not isinstance(target_hardware_id, str) or not target_hardware_id.strip():
        return {"state": "HOLD", "reasons": ["target_hardware_id_missing"], **_DENIED}
    version_pattern = re.compile(r"[0-9]+(?:\.[0-9]+){1,3}")
    versions = (manifest["version"], current_version, manifest["rollback_version"])
    if any(not version_pattern.fullmatch(v) for v in versions):
        return {"state": "HOLD", "reasons": ["version_format_invalid"], **_DENIED}
    try:
        new_version = _version_tuple(manifest["version"])
        installed_version = _version_tuple(current_version)
        rollback_version = _version_tuple(manifest["rollback_version"])
    except (ValueError, OverflowError):
        return {"state": "HOLD", "reasons": ["version_component_out_of_numeric_range"], **_DENIED}
    if new_version is None or installed_version is None or rollback_version is None:
        return {"state": "HOLD", "reasons": ["version_component_out_of_numeric_range"], **_DENIED}
    digest = hashlib.sha256(payload).hexdigest()
    if not re.fullmatch(r"[0-9a-f]{64}", manifest["payload_sha256"]):
        return {"state": "HOLD", "reasons": ["payload_sha256_format_invalid"], **_DENIED}
    if digest != manifest["payload_sha256"].lower():
        return {"state": "HOLD", "reasons": ["payload_sha256_mismatch"], **_DENIED}
    if manifest["target_hardware_id"] != target_hardware_id:
        return {"state": "HOLD", "reasons": ["target_hardware_mismatch"], **_DENIED}
    if new_version <= installed_version:
        return {"state": "HOLD", "reasons": ["update_not_newer_than_current_version"], **_DENIED}
    if rollback_version != installed_version:
        return {"state": "HOLD", "reasons": ["rollback_version_not_current_version"], **_DENIED}
    if not re.fullmatch(r"[0-9a-f]{64}", manifest["rollback_payload_sha256"]):
        return {"state": "HOLD", "reasons": ["rollback_payload_sha256_format_invalid"], **_DENIED}
    return {
        "state": "UPDATE_PACKAGE_INTEGRITY_PREFLIGHT_ONLY",
        "payload_sha256": digest,
        "version": manifest["version"],
        "rollback_version": manifest["rollback_version"],
        "reasons": ["hash_version_target_checks_only_signature_secure_boot_install_and_rollback_not_verified"],
        "cryptographic_signature_verified": False,
        **_DENIED,
    }


def validate_rollback_plan(*, current_version, rollback_version,
                           last_known_good_version, rollback_payload_sha256,
                           recovery_evidence_ref, rollback_test_evidence_ref,
                           boot_slot_configuration_known):
    """Validate rollback-plan metadata without changing firmware or boot slots."""
    if not isinstance(boot_slot_configuration_known, bool):
        return {"state": "HOLD", "reasons": ["boot_slot_state_unknown"], **_DENIED}
    strings = (current_version, rollback_version, last_known_good_version,
               rollback_payload_sha256, recovery_evidence_ref, rollback_test_evidence_ref)
    if any(not isinstance(x, str) or not x.strip() for x in strings):
        return {"state": "HOLD", "reasons": ["rollback_plan_metadata_missing"], **_DENIED}
    pattern = re.compile(r"[0-9]+(?:\.[0-9]+){1,3}")
    if any(not pattern.fullmatch(x) for x in (current_version, rollback_version, last_known_good_version)):
        return {"state": "HOLD", "reasons": ["rollback_version_format_invalid"], **_DENIED}
    if not re.fullmatch(r"[0-9a-f]{64}", rollback_payload_sha256):
        return {"state": "HOLD", "reasons": ["rollback_digest_invalid"], **_DENIED}
    try:
        current_parts = _version_tuple(current_version)
        rollback_parts = _version_tuple(rollback_version)
        last_good_parts = _version_tuple(last_known_good_version)
    except (ValueError, OverflowError):
        return {"state": "HOLD", "reasons": ["rollback_version_component_out_of_numeric_range"], **_DENIED}
    if current_parts is None or rollback_parts is None or last_good_parts is None:
        return {"state": "HOLD", "reasons": ["rollback_version_component_out_of_numeric_range"], **_DENIED}
    if rollback_parts != last_good_parts:
        return {"state": "HOLD", "reasons": ["rollback_target_not_last_known_good"], **_DENIED}
    if rollback_parts >= current_parts:
        return {"state": "HOLD", "reasons": ["rollback_target_not_older_than_current"], **_DENIED}
    if not boot_slot_configuration_known:
        return {"state": "HOLD", "reasons": ["boot_slot_configuration_not_known"], **_DENIED}
    return {
        "state": "ROLLBACK_PLAN_METADATA_VALID_NOT_EXECUTED",
        "rollback_version": rollback_version,
        "reasons": ["no_ab_partition_proof_no_bootloader_proof_no_restore_or_rollback_execution"],
        **_DENIED,
    }
