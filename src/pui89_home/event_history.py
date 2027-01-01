"""Verifiable metadata-only append-only event history.

Hash chaining detects accidental edits, truncation, reordering and partial
corruption. It is NOT tamper-proof against a privileged attacker rewriting
and rehashing the complete file. Single-writer use is required; no
cross-process lock or fsync durability guarantee is provided.
"""
from __future__ import annotations
from dataclasses import dataclass
from hashlib import sha256
import hmac
import json
import math
import re
import unicodedata
from pathlib import Path
from typing import Any, Mapping

GENESIS = "GENESIS"
MAX_RECORD_BYTES = 65_536
MAX_METADATA_NODES = 10_000
_EMAIL_PATTERN = re.compile(r"(?i)(?<![A-Z0-9._%+-])[A-Z0-9._%+-]+@[A-Z0-9.-]+[.][A-Z]{2,}(?![A-Z0-9.-])")


def _normalise_key(key: str) -> str:
    return "".join(ch for ch in unicodedata.normalize("NFKC", key).casefold() if ch.isalnum())


_FORBIDDEN = frozenset({
    "image", "frame", "frames", "photo", "picture", "audio", "video",
    "password", "token", "credential", "authorization", "secret",
    "face_embedding", "face", "biometric", "resident_name", "person_name",
    "email", "phone", "address", "precise_location",
    "location", "coordinates", "gps", "resident_id", "person_id", "user_id",
    "device_owner", "photo", "picture", "biometric_template", "recording",
    "camera_frame", "audio_data", "video_frame", "raw_media", "birth_date",
    "date_of_birth", "national_id", "id_number", "phone_number", "email_address",
})

_FORBIDDEN_NORMALISED = frozenset(_normalise_key(key) for key in _FORBIDDEN)

@dataclass(frozen=True)
class HistoryVerification:
    valid: bool
    records_verified: int
    final_hash: str
    error_code: str | None = None
    error_line: int | None = None

def _reject_duplicate_pairs(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate_json_key")
        result[key] = value
    return result

def _check_metadata(value: Any, depth: int = 0, budget: list[int] | None = None) -> None:
    if budget is None:
        budget = [MAX_METADATA_NODES]
    budget[0] -= 1
    if budget[0] < 0:
        raise ValueError("metadata_node_budget_exceeded")
    if depth > 12:
        raise ValueError("metadata_nesting_too_deep")
    if isinstance(value, Mapping):
        if len(value) > 100:
            raise ValueError("metadata_mapping_too_large")
        for key, child in value.items():
            if not isinstance(key, str) or not key:
                raise ValueError("metadata_key_invalid_or_too_large")
            try:
                key_bytes = key.encode("utf-8", errors="strict")
            except UnicodeEncodeError as exc:
                raise ValueError("metadata_key_invalid_or_too_large") from exc
            if len(key) > 128 or len(key_bytes) > 128:
                raise ValueError("metadata_key_invalid_or_too_large")
            if _normalise_key(key) in _FORBIDDEN_NORMALISED:
                raise ValueError("sensitive_payload_key_rejected")
            _check_metadata(child, depth + 1, budget)
    elif isinstance(value, (list, tuple)):
        if len(value) > 100:
            raise ValueError("metadata_list_too_large")
        for child in value:
            _check_metadata(child, depth + 1, budget)
    elif isinstance(value, str):
        if len(value) > 1024:
            raise ValueError("metadata_text_too_large")
        if _EMAIL_PATTERN.search(value):
            raise ValueError("sensitive_payload_value_rejected")
    elif value is None or type(value) is bool:
        return
    elif type(value) is int:
        if not -(1 << 63) <= value <= (1 << 63) - 1:
            raise ValueError("metadata_integer_out_of_range")
    elif type(value) is float:
        if not math.isfinite(value):
            raise ValueError("metadata_number_not_finite")
    else:
        raise ValueError("metadata_value_type_unsupported")

def _canonical(previous_hash: str, record: Mapping[str, Any]) -> bytes:
    raw = json.dumps({"previous_hash": previous_hash, "record": dict(record)},
                     sort_keys=True, separators=(",", ":"), ensure_ascii=False,
                     allow_nan=False).encode("utf-8")
    if len(raw) > MAX_RECORD_BYTES:
        raise ValueError("event_record_too_large")
    return raw

def verify_event_history(path: str | Path) -> HistoryVerification:
    target = Path(path)
    if not target.exists():
        return HistoryVerification(True, 0, GENESIS)
    try:
        raw = target.read_bytes()
        if len(raw) > 64 * 1024 * 1024:
            return HistoryVerification(False, 0, GENESIS, "history_file_too_large", 0)
        text = raw.decode("utf-8")
    except (OSError, UnicodeDecodeError):
        return HistoryVerification(False, 0, GENESIS, "history_unreadable", 0)
    previous, verified = GENESIS, 0
    for line_no, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            return HistoryVerification(False, verified, previous, "blank_or_partial_line", line_no)
        try:
            entry = json.loads(line, object_pairs_hook=_reject_duplicate_pairs,
                               parse_constant=lambda _: (_ for _ in ()).throw(ValueError("non_finite_json_number")))
            if not isinstance(entry, dict) or set(entry) != {"previous_hash", "record", "record_hash"}:
                raise ValueError("event_record_schema_invalid")
            if entry["previous_hash"] != previous:
                raise ValueError("event_chain_link_mismatch")
            if not isinstance(entry["record"], dict):
                raise ValueError("event_record_payload_invalid")
            _check_metadata(entry["record"])
            expected = sha256(_canonical(previous, entry["record"])).hexdigest()
            if not isinstance(entry["record_hash"], str) or not hmac.compare_digest(entry["record_hash"], expected):
                raise ValueError("event_record_hash_mismatch")
            previous, verified = expected, verified + 1
        except (ValueError, TypeError, json.JSONDecodeError) as exc:
            return HistoryVerification(False, verified, previous, str(exc) or "event_record_invalid", line_no)
    return HistoryVerification(True, verified, previous)

def append_verified_event(path: str | Path, record: Mapping[str, Any]) -> dict[str, Any]:
    if not isinstance(record, Mapping):
        raise TypeError("record_must_be_mapping")
    _check_metadata(record)
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    check = verify_event_history(target)
    if not check.valid:
        raise ValueError(f"event_history_integrity_failure:{check.error_code}:{check.error_line}")
    canonical = _canonical(check.final_hash, record)
    digest = sha256(canonical).hexdigest()
    entry = {"previous_hash": check.final_hash, "record": dict(record), "record_hash": digest}
    line = json.dumps(entry, sort_keys=True, ensure_ascii=False, allow_nan=False) + "\n"
    with target.open("a", encoding="utf-8", newline="\n") as stream:
        stream.write(line)
    return {"record_hash": digest, "previous_hash": check.final_hash,
            "records_verified_before_append": check.records_verified}
