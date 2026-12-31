"""Local, dependency-free notification outbox for AI HOME.

This is durable local queue storage only. It never sends notifications or
contacts a provider. The SQLite database is not encrypted; store only
minimal, non-sensitive alert metadata and protect the device filesystem.
"""
from __future__ import annotations

from contextlib import contextmanager
from dataclasses import dataclass
import json
import math
import re
from pathlib import Path
import sqlite3
from typing import Any, Iterator, Mapping

from .runtime_contracts import (
    DeliveryDecision, DeliveryState, RetryPolicy, evaluate_delivery_attempt,
)

_ALLOWED_FIELDS = frozenset({
    "alert_id", "observed_at", "zone", "signal", "severity",
    "requires_human_review", "execution_authorized", "evidence_ids",
    "message_en", "message_th", "delivery_status",
})
_FORBIDDEN_KEYS = frozenset({
    "image", "frame", "audio", "video", "password", "token", "credential",
    "authorization", "secret", "face_embedding", "address", "phone",
    "email", "resident_name", "person_name", "location", "coordinates",
    "gps", "resident_id", "person_id", "user_id", "device_owner",
    "photo", "picture", "biometric", "recording", "camera_frame",
    "audio_data", "video_frame", "raw_media", "birth_date",
    "date_of_birth", "national_id", "id_number",
})
_MAX_PAYLOAD_BYTES = 16_384
_EMAIL_PATTERN = re.compile(r"(?i)(?<![A-Z0-9._%+-])[A-Z0-9._%+-]+@[A-Z0-9.-]+[.][A-Z]{2,}(?![A-Z0-9.-])")
_EVIDENCE_ID_PATTERN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,127}$")


@dataclass(frozen=True)
class OutboxItem:
    idempotency_key: str
    payload: Mapping[str, Any]
    state: DeliveryState
    attempts: int
    next_attempt_at: int
    last_error_code: str | None


_SQLITE_INTEGER_MAX = (1 << 63) - 1


def _validate_epoch(value: int, field: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise ValueError(f"{field}_must_be_nonnegative_integer")
    if value > _SQLITE_INTEGER_MAX:
        raise ValueError(f"{field}_exceeds_storage_integer_range")
    return value


def _validate_payload(payload: Mapping[str, Any]) -> str:
    if not isinstance(payload, Mapping) or not payload:
        raise ValueError("alert_payload_must_be_nonempty_mapping")
    keys = set(payload)
    if any(not isinstance(key, str) for key in keys):
        raise ValueError("alert_payload_keys_must_be_strings")
    unknown = keys - _ALLOWED_FIELDS
    if unknown:
        raise ValueError("alert_payload_contains_unapproved_fields")
    if any(str(key).lower() in _FORBIDDEN_KEYS for key in keys):
        raise ValueError("sensitive_payload_key_rejected")
    if type(payload.get("execution_authorized")) is not bool:
        raise ValueError("execution_authorized_must_be_boolean")
    if type(payload.get("requires_human_review")) is not bool:
        raise ValueError("requires_human_review_must_be_boolean")
    if payload.get("execution_authorized") is not False:
        raise ValueError("outbox_only_accepts_non_executable_alerts")
    if payload.get("requires_human_review") is not True:
        raise ValueError("human_review_required")
    for field in ("alert_id", "observed_at", "zone", "signal", "severity",
                  "message_en", "message_th", "delivery_status"):
        if field in payload:
            value = payload[field]
            if not isinstance(value, str) or len(value) > 2048:
                raise ValueError(f"{field}_must_be_bounded_text")
            if _EMAIL_PATTERN.search(value):
                raise ValueError("sensitive_payload_value_rejected")
    if type(payload.get("execution_authorized")) is not bool:
        raise ValueError("execution_authorized_must_be_boolean")
    if type(payload.get("requires_human_review")) is not bool:
        raise ValueError("requires_human_review_must_be_boolean")
    if not isinstance(payload.get("alert_id"), str) or not payload["alert_id"].strip():
        raise ValueError("alert_id_required")
    if not isinstance(payload.get("observed_at"), str) or not payload["observed_at"].strip():
        raise ValueError("observed_at_required")
    if "evidence_ids" in payload and (
        not isinstance(payload["evidence_ids"], (list, tuple))
        or len(payload["evidence_ids"]) > 100
        or any(not isinstance(x, str) or not _EVIDENCE_ID_PATTERN.fullmatch(x)
               for x in payload["evidence_ids"])
    ):
        raise ValueError("evidence_ids_must_be_bounded_string_list")
    encoded = json.dumps(dict(payload), sort_keys=True, separators=(",", ":"),
                         ensure_ascii=False, allow_nan=False)
    if len(encoded.encode("utf-8")) > _MAX_PAYLOAD_BYTES:
        raise ValueError("alert_payload_too_large")
    return encoded


class LocalNotificationOutbox:
    """SQLite outbox with idempotent enqueue and explicit delivery state."""

    def __init__(self, database_path: str | Path):
        self.database_path = str(database_path)
        self._memory = self.database_path == ":memory:"
        self._closed = False
        if self._memory:
            self._uri = f"file:ai_home_outbox_{id(self)}?mode=memory&cache=shared"
            self._keeper = sqlite3.connect(self._uri, uri=True, timeout=5.0)
        else:
            path = Path(self.database_path)
            path.parent.mkdir(parents=True, exist_ok=True)
            self._uri = self.database_path
            self._keeper = None
        try:
            with self._connect() as db:
                db.execute("""
                    CREATE TABLE IF NOT EXISTS notification_outbox (
                        idempotency_key TEXT PRIMARY KEY,
                        payload_json TEXT NOT NULL,
                        state TEXT NOT NULL,
                        attempts INTEGER NOT NULL DEFAULT 0,
                        next_attempt_at INTEGER NOT NULL,
                        last_error_code TEXT,
                        created_at INTEGER NOT NULL,
                        delivered_at INTEGER
                    )
                """)
                db.execute("CREATE INDEX IF NOT EXISTS idx_outbox_due ON notification_outbox(state, next_attempt_at)")
                check = db.execute("PRAGMA quick_check").fetchone()
                if check is None or check[0] != "ok":
                    raise RuntimeError("outbox_storage_integrity_check_failed")
                columns = {row["name"] for row in db.execute(
                    "PRAGMA table_info(notification_outbox)"
                ).fetchall()}
                required = {"idempotency_key", "payload_json", "state", "attempts",
                            "next_attempt_at", "last_error_code", "created_at", "delivered_at"}
                if not required.issubset(columns):
                    raise RuntimeError("outbox_schema_invalid")
        except (sqlite3.DatabaseError, OSError) as exc:
            self.close()
            raise RuntimeError("outbox_storage_integrity_check_failed") from exc
        except BaseException:
            self.close()
            raise

    @contextmanager
    def _connect(self) -> Iterator[sqlite3.Connection]:
        """Yield one short-lived connection and always close it after the unit of work."""
        if self._closed:
            raise RuntimeError("outbox_closed")
        db = sqlite3.connect(self._uri, timeout=5.0, uri=self._memory)
        db.row_factory = sqlite3.Row
        try:
            yield db
            db.commit()
        except BaseException:
            db.rollback()
            raise
        finally:
            db.close()

    def close(self) -> None:
        """Release the keeper connection used only to preserve an in-memory database."""
        if self._keeper is not None:
            self._keeper.close()
            self._keeper = None
        self._closed = True

    def __enter__(self) -> "LocalNotificationOutbox":
        if self._closed:
            raise RuntimeError("outbox_closed")
        return self

    def __exit__(self, exc_type: Any, exc: Any, traceback: Any) -> None:
        self.close()

    def enqueue(self, idempotency_key: str, payload: Mapping[str, Any], *, now_epoch: int) -> OutboxItem:
        if not isinstance(idempotency_key, str) or not idempotency_key.strip() or len(idempotency_key) > 200:
            raise ValueError("idempotency_key_required_and_limited")
        now = _validate_epoch(now_epoch, "now_epoch")
        encoded = _validate_payload(payload)
        with self._connect() as db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute(
                "SELECT * FROM notification_outbox WHERE idempotency_key=?",
                (idempotency_key,),
            ).fetchone()
            if row:
                if row["payload_json"] != encoded:
                    raise ValueError("idempotency_key_payload_conflict")
                return self._row(row)
            db.execute(
                """INSERT INTO notification_outbox
                (idempotency_key,payload_json,state,attempts,next_attempt_at,created_at)
                VALUES(?,?,?,?,?,?)""",
                (idempotency_key, encoded, DeliveryState.QUEUED_OFFLINE.value, 0, now, now),
            )
            return self._row(db.execute(
                "SELECT * FROM notification_outbox WHERE idempotency_key=?",
                (idempotency_key,),
            ).fetchone())

    def list_due(self, *, now_epoch: int, limit: int = 100) -> tuple[OutboxItem, ...]:
        now = _validate_epoch(now_epoch, "now_epoch")
        if isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= 1000:
            raise ValueError("limit_must_be_between_1_and_1000")
        with self._connect() as db:
            rows = db.execute(
                """SELECT * FROM notification_outbox
                WHERE state IN (?,?) AND next_attempt_at<=?
                ORDER BY created_at,idempotency_key LIMIT ?""",
                (DeliveryState.QUEUED_OFFLINE.value, DeliveryState.RETRY_WAIT.value, now, limit),
            ).fetchall()
        return tuple(self._row(row) for row in rows)

    def record_attempt(
        self, idempotency_key: str, *, now_epoch: int, transport_available: bool,
        receipt_received: bool, permanent_failure: bool = False,
        policy: RetryPolicy = RetryPolicy(),
    ) -> DeliveryDecision:
        now = _validate_epoch(now_epoch, "now_epoch")
        if not isinstance(idempotency_key, str) or not idempotency_key.strip() or len(idempotency_key) > 200:
            raise ValueError("idempotency_key_required_and_limited")
        with self._connect() as db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute(
                "SELECT * FROM notification_outbox WHERE idempotency_key=?",
                (idempotency_key,),
            ).fetchone()
            if row is None:
                raise KeyError("outbox_item_not_found")
            if now < row["next_attempt_at"]:
                raise ValueError("delivery_attempt_not_due")
            if row["state"] == DeliveryState.DELIVERED.value:
                return DeliveryDecision(DeliveryState.DELIVERED, None, row["attempts"],
                                        "already_delivered", True)
            if row["state"] == DeliveryState.DEAD_LETTER.value:
                return DeliveryDecision(DeliveryState.DEAD_LETTER, None, row["attempts"],
                                        "already_dead_lettered", False)
            if row["state"] not in (DeliveryState.QUEUED_OFFLINE.value, DeliveryState.RETRY_WAIT.value):
                raise RuntimeError("outbox_state_invalid_fail_closed")
            decision = evaluate_delivery_attempt(
                row["attempts"], transport_available=transport_available,
                receipt_received=receipt_received, permanent_failure=permanent_failure,
                policy=policy,
            )
            next_time = now + math.ceil(decision.retry_after_seconds or 0)
            if decision.attempts_consumed > _SQLITE_INTEGER_MAX or next_time > _SQLITE_INTEGER_MAX:
                raise ValueError("delivery_state_exceeds_storage_integer_range")
            delivered_at = now if decision.delivery_confirmed else None
            db.execute(
                """UPDATE notification_outbox SET state=?,attempts=?,next_attempt_at=?,
                last_error_code=?,delivered_at=? WHERE idempotency_key=?""",
                (decision.state.value, decision.attempts_consumed, next_time,
                 None if decision.delivery_confirmed else decision.reason,
                 delivered_at, idempotency_key),
            )
            return decision

    def get(self, idempotency_key: str) -> OutboxItem:
        with self._connect() as db:
            row = db.execute(
                "SELECT * FROM notification_outbox WHERE idempotency_key=?",
                (idempotency_key,),
            ).fetchone()
        if row is None:
            raise KeyError("outbox_item_not_found")
        return self._row(row)

    def delete(self, idempotency_key: str) -> bool:
        """Delete one queued or terminal item; return False when it did not exist."""
        if not isinstance(idempotency_key, str) or not idempotency_key.strip():
            raise ValueError("idempotency_key_required")
        with self._connect() as db:
            db.execute("BEGIN IMMEDIATE")
            cursor = db.execute(
                "DELETE FROM notification_outbox WHERE idempotency_key=?",
                (idempotency_key,),
            )
            return cursor.rowcount == 1

    def purge_created_before(self, *, cutoff_epoch: int) -> int:
        """Explicitly purge every state created before caller-supplied retention cutoff."""
        cutoff = _validate_epoch(cutoff_epoch, "cutoff_epoch")
        with self._connect() as db:
            db.execute("BEGIN IMMEDIATE")
            cursor = db.execute(
                "DELETE FROM notification_outbox WHERE created_at < ?",
                (cutoff,),
            )
            return cursor.rowcount

    @staticmethod
    def _row(row: sqlite3.Row) -> OutboxItem:
        return OutboxItem(
            idempotency_key=row["idempotency_key"],
            payload=json.loads(row["payload_json"]),
            state=DeliveryState(row["state"]),
            attempts=row["attempts"],
            next_attempt_at=row["next_attempt_at"],
            last_error_code=row["last_error_code"],
        )
