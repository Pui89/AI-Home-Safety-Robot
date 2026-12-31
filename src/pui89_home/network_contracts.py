"""Pure household-network admission contracts; no sockets or cryptography."""
from __future__ import annotations
from dataclasses import dataclass
from enum import Enum
from hashlib import sha256
import json
import math
import re
import unicodedata
from typing import Any, Mapping

class NetworkDecision(str, Enum):
    ACCEPTED_FOR_LOCAL_REVIEW = "ACCEPTED_FOR_LOCAL_REVIEW"
    DUPLICATE_IGNORED = "DUPLICATE_IGNORED"
    REJECTED = "REJECTED"

@dataclass(frozen=True)
class HouseholdMessage:
    device_id: str
    message_id: str
    sequence: int
    issued_at_epoch: int
    expires_at_epoch: int
    payload: Mapping[str, Any]

@dataclass(frozen=True)
class TransportEvidence:
    tls_version: str
    peer_authenticated: bool
    certificate_fingerprint: str

@dataclass(frozen=True)
class NetworkResult:
    decision: NetworkDecision
    reason: str
    payload_digest: str | None = None

_ALLOWED = frozenset({"alert_id", "observed_at", "zone", "signal", "severity",
                      "requires_human_review", "execution_authorized", "evidence_ids",
                      "message_en", "message_th"})
_EMAIL_PATTERN = re.compile(r"(?i)(?<![A-Z0-9._%+-])[A-Z0-9._%+-]+@[A-Z0-9.-]+[.][A-Z]{2,}(?![A-Z0-9.-])")

def _normalise_key(key: str) -> str:
    return "".join(ch for ch in unicodedata.normalize("NFKC", key).casefold() if ch.isalnum())

_FORBIDDEN = frozenset({"image", "frame", "audio", "video", "password", "token",
                        "credential", "secret", "face_embedding", "resident_name",
                        "person_name", "email", "phone", "address", "precise_location",
    "location", "coordinates", "gps", "resident_id", "person_id", "user_id",
    "device_owner", "photo", "picture", "biometric_template", "recording",
    "camera_frame", "audio_data", "video_frame", "raw_media", "birth_date",
    "date_of_birth", "national_id", "id_number", "phone_number", "email_address",
    "latitude", "longitude", "ip_address", "mac_address", "serial_number", "biometric",
})

_FORBIDDEN_NORMALISED = frozenset(_normalise_key(key) for key in _FORBIDDEN)
_IDENTIFIER = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,127}$")
MAX_METADATA_NODES = 10_000


def _valid_metadata(value: Any, depth: int = 0, budget: list[int] | None = None) -> bool:
    """Bound nested metadata; reject normalized sensitive keys and email-shaped values."""
    if budget is None:
        budget = [MAX_METADATA_NODES]
    budget[0] -= 1
    if budget[0] < 0 or depth > 8:
        return False
    if isinstance(value, Mapping):
        if len(value) > 100:
            return False
        return all(
            isinstance(key, str) and 0 < len(key) <= 128
            and _normalise_key(key) not in _FORBIDDEN_NORMALISED
            and _valid_metadata(child, depth + 1, budget)
            for key, child in value.items()
        )
    if isinstance(value, (list, tuple)):
        return len(value) <= 100 and all(_valid_metadata(child, depth + 1, budget) for child in value)
    if isinstance(value, str):
        return len(value) <= 1024 and _EMAIL_PATTERN.search(value) is None
    if value is None or type(value) in (bool, int):
        return True
    if type(value) is float:
        return math.isfinite(value)
    return False


def _valid_payload_fields(payload: Mapping[str, Any]) -> bool:
    if not isinstance(payload.get("alert_id"), str) or not _IDENTIFIER.fullmatch(payload["alert_id"]):
        return False
    for field in ("observed_at", "zone", "signal", "severity", "message_en", "message_th"):
        if field in payload:
            value = payload[field]
            if not isinstance(value, str) or not value or len(value) > 1024 or _EMAIL_PATTERN.search(value):
                return False
    if "evidence_ids" in payload:
        values = payload["evidence_ids"]
        if (not isinstance(values, (list, tuple)) or len(values) > 100
                or any(not isinstance(item, str) or not _IDENTIFIER.fullmatch(item) for item in values)):
            return False
    return True


def _digest(payload: Mapping[str, Any]) -> str:
    raw = json.dumps(dict(payload), sort_keys=True, separators=(",", ":"),
                     ensure_ascii=False, allow_nan=False).encode("utf-8")
    if len(raw) > 8192:
        raise ValueError("payload_too_large")
    return sha256(raw).hexdigest()

def evaluate_household_message(message: HouseholdMessage, transport: TransportEvidence, *,
    trusted_devices: Mapping[str, str], last_sequence_by_device: Mapping[str, int],
    seen_message_digests: Mapping[str, str], now_epoch: int,
    max_clock_skew_seconds: int = 60, max_message_ttl_seconds: int = 300) -> NetworkResult:
    def reject(reason: str) -> NetworkResult:
        return NetworkResult(NetworkDecision.REJECTED, reason)
    if not isinstance(message, HouseholdMessage) or not isinstance(transport, TransportEvidence):
        return reject("message_or_transport_evidence_invalid")
    if not isinstance(trusted_devices, Mapping) or not isinstance(last_sequence_by_device, Mapping) or not isinstance(seen_message_digests, Mapping):
        return reject("network_state_mappings_invalid")
    if (isinstance(max_clock_skew_seconds, bool) or not isinstance(max_clock_skew_seconds, int)
            or max_clock_skew_seconds < 0 or isinstance(max_message_ttl_seconds, bool)
            or not isinstance(max_message_ttl_seconds, int) or max_message_ttl_seconds < 1):
        return reject("network_time_policy_invalid")
    if transport.tls_version != "TLS1.3" or transport.peer_authenticated is not True:
        return reject("authenticated_tls13_required")
    if not isinstance(message.device_id, str) or not message.device_id.strip() or len(message.device_id) > 200:
        return reject("device_id_invalid")
    trusted_fingerprint = trusted_devices.get(message.device_id)
    if not isinstance(trusted_fingerprint, str) or not trusted_fingerprint or transport.certificate_fingerprint != trusted_fingerprint:
        return reject("device_not_trusted")
    if not isinstance(message.message_id, str) or not message.message_id.strip() or len(message.message_id) > 200:
        return reject("message_id_invalid")
    for value in (message.sequence, message.issued_at_epoch, message.expires_at_epoch, now_epoch):
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            return reject("time_or_sequence_invalid")
    if message.sequence < 1:
        return reject("sequence_invalid")
    if message.expires_at_epoch <= now_epoch:
        return reject("message_expired")
    if message.issued_at_epoch > now_epoch + max_clock_skew_seconds:
        return reject("message_from_future")
    if message.expires_at_epoch <= message.issued_at_epoch or message.expires_at_epoch - message.issued_at_epoch > max_message_ttl_seconds:
        return reject("message_ttl_invalid")
    if not isinstance(message.payload, Mapping) or not message.payload:
        return reject("payload_invalid")
    keys = set(message.payload)
    if any(not isinstance(k, str) for k in keys) or keys - _ALLOWED:
        return reject("payload_field_not_allowed")
    if any(k.casefold() in _FORBIDDEN for k in keys):
        return reject("sensitive_payload_rejected")
    if message.payload.get("requires_human_review") is not True:
        return reject("human_review_required")
    if message.payload.get("execution_authorized") is not False:
        return reject("execution_must_remain_unauthorized")
    if not _valid_metadata(message.payload):
        return reject("payload_contains_sensitive_or_unbounded_nested_value")
    if not _valid_payload_fields(message.payload):
        return reject("payload_field_type_or_identifier_invalid")
    try:
        digest = _digest(message.payload)
    except (TypeError, ValueError):
        return reject("payload_not_canonical_json")
    prior = seen_message_digests.get(message.message_id)
    if prior is not None:
        return NetworkResult(NetworkDecision.DUPLICATE_IGNORED, "duplicate_message", digest) if prior == digest else reject("message_id_payload_conflict")
    last = last_sequence_by_device.get(message.device_id, 0)
    if isinstance(last, bool) or not isinstance(last, int) or message.sequence <= last:
        return reject("replayed_or_out_of_order_sequence")
    return NetworkResult(NetworkDecision.ACCEPTED_FOR_LOCAL_REVIEW, "admission_contract_satisfied", digest)
