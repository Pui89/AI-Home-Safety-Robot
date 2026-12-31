"""Tests for the local AI HOME notification outbox; no network is used."""
import sqlite3
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

from pui89_home.delivery_outbox import LocalNotificationOutbox
from pui89_home.runtime_contracts import DeliveryState, RetryPolicy


def alert(**overrides):
    value = {
        "alert_id": "alert-001", "observed_at": "2026-12-31T12:00:00+00:00",
        "zone": "kitchen", "signal": "water_leak", "severity": "ADVISORY",
        "requires_human_review": True, "execution_authorized": False,
        "evidence_ids": ["obs-1"], "message_en": "Please check the area.",
        "message_th": "โปรดตรวจสอบพื้นที่",
        "delivery_status": "NOT_SENT",
    }
    value.update(overrides)
    return value


class LocalNotificationOutboxTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.db = Path(self.temp.name) / "outbox.sqlite3"
        self.outbox = LocalNotificationOutbox(self.db)

    def test_enqueue_persists_across_reopen(self):
        item = self.outbox.enqueue("k1", alert(), now_epoch=100)
        reopened = LocalNotificationOutbox(self.db)
        self.assertEqual(reopened.get("k1"), item)

    def test_enqueue_is_idempotent_for_same_payload(self):
        a = self.outbox.enqueue("k1", alert(), now_epoch=100)
        b = self.outbox.enqueue("k1", alert(), now_epoch=200)
        self.assertEqual(a, b)

    def test_idempotency_conflict_rejected(self):
        self.outbox.enqueue("k1", alert(), now_epoch=100)
        with self.assertRaises(ValueError):
            self.outbox.enqueue("k1", alert(zone="bedroom"), now_epoch=100)

    def test_offline_attempt_keeps_queue_and_attempt_count(self):
        self.outbox.enqueue("k1", alert(), now_epoch=100)
        result = self.outbox.record_attempt("k1", now_epoch=100, transport_available=False,
                                            receipt_received=False)
        item = self.outbox.get("k1")
        self.assertEqual(result.state, DeliveryState.QUEUED_OFFLINE)
        self.assertEqual(item.attempts, 0)

    def test_online_without_receipt_schedules_retry(self):
        self.outbox.enqueue("k1", alert(), now_epoch=100)
        result = self.outbox.record_attempt("k1", now_epoch=100, transport_available=True,
                                            receipt_received=False)
        self.assertEqual(result.state, DeliveryState.RETRY_WAIT)
        self.assertEqual(self.outbox.get("k1").attempts, 1)

    def test_retry_is_not_due_before_backoff(self):
        self.outbox.enqueue("k1", alert(), now_epoch=100)
        self.outbox.record_attempt("k1", now_epoch=100, transport_available=True,
                                   receipt_received=False,
                                   policy=RetryPolicy(base_delay_seconds=10, max_delay_seconds=60))
        self.assertEqual(self.outbox.list_due(now_epoch=109), ())
        self.assertEqual(len(self.outbox.list_due(now_epoch=110)), 1)

    def test_attempt_before_initial_enqueue_time_is_rejected_without_mutation(self):
        self.outbox.enqueue("future", alert(), now_epoch=100)
        with self.assertRaisesRegex(ValueError, "delivery_attempt_not_due"):
            self.outbox.record_attempt("future", now_epoch=99, transport_available=True,
                receipt_received=False)
        item = self.outbox.get("future")
        self.assertEqual(item.attempts, 0)
        self.assertEqual(item.state, DeliveryState.QUEUED_OFFLINE)

    def test_retry_cannot_be_attempted_before_backoff_expires(self):
        self.outbox.enqueue("k1", alert(), now_epoch=100)
        self.outbox.record_attempt("k1", now_epoch=100, transport_available=True,
            receipt_received=False, policy=RetryPolicy(base_delay_seconds=10, max_delay_seconds=60))
        with self.assertRaisesRegex(ValueError, "delivery_attempt_not_due"):
            self.outbox.record_attempt("k1", now_epoch=109, transport_available=True,
                receipt_received=False, policy=RetryPolicy(base_delay_seconds=10, max_delay_seconds=60))
        item = self.outbox.get("k1")
        self.assertEqual(item.attempts, 1)
        self.assertEqual(item.state, DeliveryState.RETRY_WAIT)
        self.assertEqual(item.next_attempt_at, 110)

    def test_receipt_marks_delivered(self):
        self.outbox.enqueue("k1", alert(), now_epoch=100)
        result = self.outbox.record_attempt("k1", now_epoch=100, transport_available=True,
                                            receipt_received=True)
        self.assertTrue(result.delivery_confirmed)
        self.assertEqual(self.outbox.get("k1").state, DeliveryState.DELIVERED)

    def test_permanent_failure_dead_letters(self):
        self.outbox.enqueue("k1", alert(), now_epoch=100)
        result = self.outbox.record_attempt("k1", now_epoch=100, transport_available=True,
                                            receipt_received=False, permanent_failure=True)
        self.assertEqual(result.state, DeliveryState.DEAD_LETTER)

    def test_dead_letter_is_not_due(self):
        self.outbox.enqueue("k1", alert(), now_epoch=100)
        self.outbox.record_attempt("k1", now_epoch=100, transport_available=True,
                                   receipt_received=False, permanent_failure=True)
        self.assertEqual(self.outbox.list_due(now_epoch=1000), ())

    def test_executable_alert_rejected(self):
        with self.assertRaises(ValueError):
            self.outbox.enqueue("k1", alert(execution_authorized=True), now_epoch=100)

    def test_human_review_cannot_be_disabled(self):
        with self.assertRaises(ValueError):
            self.outbox.enqueue("k1", alert(requires_human_review=False), now_epoch=100)

    def test_raw_media_and_identity_fields_rejected(self):
        for key in ("image", "audio", "email", "phone", "resident_name"):
            with self.subTest(key=key):
                with self.assertRaises(ValueError):
                    self.outbox.enqueue("k1", alert(**{key: "private"}), now_epoch=100)

    def test_unapproved_fields_rejected(self):
        with self.assertRaises(ValueError):
            self.outbox.enqueue("k1", alert(extra="not permitted"), now_epoch=100)

    def test_invalid_epoch_and_limit_rejected(self):
        with self.assertRaises(ValueError):
            self.outbox.enqueue("k1", alert(), now_epoch=True)
        with self.assertRaises(ValueError):
            self.outbox.list_due(now_epoch=100, limit=0)

    def test_epoch_outside_sqlite_integer_range_rejected(self):
        too_large = (1 << 63)
        with self.assertRaisesRegex(ValueError, "now_epoch_exceeds_storage_integer_range"):
            self.outbox.enqueue("too-large", alert(), now_epoch=too_large)
        with self.assertRaisesRegex(ValueError, "now_epoch_exceeds_storage_integer_range"):
            self.outbox.list_due(now_epoch=too_large)
        with self.assertRaisesRegex(ValueError, "cutoff_epoch_exceeds_storage_integer_range"):
            self.outbox.purge_created_before(cutoff_epoch=too_large)

    def test_retry_timestamp_overflow_fails_without_mutation(self):
        self.outbox.enqueue("near-limit", alert(), now_epoch=(1 << 63) - 1)
        with self.assertRaisesRegex(ValueError, "delivery_state_exceeds_storage_integer_range"):
            self.outbox.record_attempt("near-limit", now_epoch=(1 << 63) - 1,
                transport_available=True, receipt_received=False,
                policy=RetryPolicy(base_delay_seconds=5, max_delay_seconds=5))
        item = self.outbox.get("near-limit")
        self.assertEqual(item.attempts, 0)
        self.assertEqual(item.state, DeliveryState.QUEUED_OFFLINE)

    def test_corrupt_unknown_state_fails_closed_without_mutation(self):
        self.outbox.enqueue("corrupt-state", alert(), now_epoch=100)
        with sqlite3.connect(self.db) as db:
            db.execute("UPDATE notification_outbox SET state='UNKNOWN_STATE' WHERE idempotency_key='corrupt-state'")
        with self.assertRaisesRegex(RuntimeError, "outbox_state_invalid_fail_closed"):
            self.outbox.record_attempt("corrupt-state", now_epoch=100,
                transport_available=True, receipt_received=True)
        with sqlite3.connect(self.db) as db:
            state = db.execute("SELECT state FROM notification_outbox WHERE idempotency_key='corrupt-state'").fetchone()[0]
        self.assertEqual(state, "UNKNOWN_STATE")

    def test_record_attempt_rejects_oversized_idempotency_key(self):
        with self.assertRaisesRegex(ValueError, "idempotency_key_required_and_limited"):
            self.outbox.record_attempt("k" * 201, now_epoch=100,
                transport_available=True, receipt_received=False)

    def test_unknown_item_rejected(self):
        with self.assertRaises(KeyError):
            self.outbox.get("missing")

    def test_memory_database_is_supported(self):
        memory = LocalNotificationOutbox(":memory:")
        memory.enqueue("mem-1", alert(), now_epoch=10)
        self.assertEqual(memory.get("mem-1").state, DeliveryState.QUEUED_OFFLINE)

    def test_nested_or_unbounded_evidence_payload_rejected(self):
        with self.assertRaises(ValueError):
            self.outbox.enqueue("k1", alert(evidence_ids=[{"email": "private"}]), now_epoch=100)
        with self.assertRaises(ValueError):
            self.outbox.enqueue("k1", alert(message_en="x" * 3000), now_epoch=100)

    def test_evidence_ids_must_be_plain_bounded_identifiers(self):
        for evidence in (["user@example.com"], ["bad id"], ["x" * 129], [{"id": "obs-1"}]):
            with self.subTest(evidence=evidence), self.assertRaisesRegex(
                ValueError, "evidence_ids_must_be_bounded_string_list"
            ):
                self.outbox.enqueue("bad-evidence", alert(evidence_ids=evidence), now_epoch=100)

    def test_existing_wrong_schema_fails_closed(self):
        wrong_db = Path(self.temp.name) / "wrong-schema.sqlite3"
        with sqlite3.connect(wrong_db) as db:
            db.execute("CREATE TABLE notification_outbox (id TEXT PRIMARY KEY)")
        with self.assertRaisesRegex(RuntimeError, "outbox_storage_integrity_check_failed|outbox_schema_invalid"):
            LocalNotificationOutbox(wrong_db)

    def test_short_lived_connections_are_closed_and_commit(self):
        with self.outbox._connect() as db:
            connection = db
            db.execute("CREATE TABLE lifecycle_probe (value TEXT)")
            db.execute("INSERT INTO lifecycle_probe VALUES ('committed')")
        with self.assertRaises(sqlite3.ProgrammingError):
            connection.execute("SELECT 1")
        with self.outbox._connect() as db:
            self.assertEqual(db.execute("SELECT value FROM lifecycle_probe").fetchone()[0], "committed")

    def test_context_manager_closes_memory_keeper(self):
        with LocalNotificationOutbox(":memory:") as memory:
            memory.enqueue("mem-2", alert(), now_epoch=10)
            keeper = memory._keeper
            self.assertIsNotNone(keeper)
        self.assertIsNone(memory._keeper)
        with self.assertRaises(sqlite3.ProgrammingError):
            keeper.execute("SELECT 1")

    def test_closed_memory_outbox_rejects_reuse(self):
        memory = LocalNotificationOutbox(":memory:")
        memory.enqueue("mem-closed", alert(), now_epoch=10)
        memory.close()
        with self.assertRaisesRegex(RuntimeError, "outbox_closed"):
            memory.get("mem-closed")
        with self.assertRaisesRegex(RuntimeError, "outbox_closed"):
            memory.__enter__()

    def test_context_manager_closes_file_backed_outbox(self):
        with LocalNotificationOutbox(self.db) as managed:
            managed.enqueue("managed", alert(), now_epoch=10)
        with self.assertRaisesRegex(RuntimeError, "outbox_closed"):
            managed.get("managed")

    def test_failed_initialization_closes_memory_keeper(self):
        instance = LocalNotificationOutbox.__new__(LocalNotificationOutbox)
        captured_keepers = []

        def fail_after_keeper_creation():
            captured_keepers.append(instance._keeper)
            raise RuntimeError("injected_init_failure")

        with patch.object(LocalNotificationOutbox, "_connect",
                          side_effect=fail_after_keeper_creation):
            with self.assertRaisesRegex(RuntimeError, "injected_init_failure"):
                LocalNotificationOutbox.__init__(instance, ":memory:")
        self.assertIsNone(instance._keeper)
        self.assertTrue(instance._closed)
        self.assertEqual(len(captured_keepers), 1)
        with self.assertRaises(sqlite3.ProgrammingError):
            captured_keepers[0].execute("SELECT 1")


    def test_email_in_alert_text_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "sensitive_payload_value_rejected"):
            self.outbox.enqueue("email-leak", alert(message_en="Contact user@example.com"), now_epoch=10)

    def test_boolean_controls_require_actual_booleans(self):
        with self.assertRaisesRegex(ValueError, "execution_authorized_must_be_boolean"):
            self.outbox.enqueue("bad-bool", alert(execution_authorized=0), now_epoch=10)

    def test_delete_removes_any_state_and_is_idempotent(self):
        self.outbox.enqueue("delete-me", alert(), now_epoch=10)
        self.assertTrue(self.outbox.delete("delete-me"))
        self.assertFalse(self.outbox.delete("delete-me"))
        with self.assertRaises(KeyError):
            self.outbox.get("delete-me")

    def test_retention_purge_uses_explicit_cutoff_and_all_states(self):
        self.outbox.enqueue("old", alert(), now_epoch=10)
        self.outbox.enqueue("boundary", alert(alert_id="boundary"), now_epoch=20)
        self.outbox.enqueue("new", alert(alert_id="new"), now_epoch=30)
        self.assertEqual(self.outbox.purge_created_before(cutoff_epoch=20), 1)
        with self.assertRaises(KeyError):
            self.outbox.get("old")
        self.assertEqual(self.outbox.get("boundary").idempotency_key, "boundary")
        self.assertEqual(self.outbox.get("new").idempotency_key, "new")

    def test_retention_purge_failure_rolls_back(self):
        self.outbox.enqueue("keep-on-error", alert(), now_epoch=10)
        with sqlite3.connect(self.db) as db:
            db.execute("""
                CREATE TRIGGER reject_outbox_delete
                BEFORE DELETE ON notification_outbox
                BEGIN
                    SELECT RAISE(ABORT, 'simulated_storage_delete_failure');
                END
            """)
        with self.assertRaisesRegex(sqlite3.IntegrityError, "simulated_storage_delete_failure"):
            self.outbox.purge_created_before(cutoff_epoch=11)
        self.assertEqual(self.outbox.get("keep-on-error").idempotency_key, "keep-on-error")

    def test_failed_storage_write_rolls_back_and_can_retry(self):
        with sqlite3.connect(self.db) as db:
            db.execute("""
                CREATE TRIGGER reject_outbox_insert
                BEFORE INSERT ON notification_outbox
                BEGIN
                    SELECT RAISE(ABORT, 'simulated_storage_write_failure');
                END
            """)
        with self.assertRaisesRegex(sqlite3.IntegrityError, "simulated_storage_write_failure"):
            self.outbox.enqueue("fault-injected", alert(), now_epoch=200)
        with self.assertRaises(KeyError):
            self.outbox.get("fault-injected")
        with sqlite3.connect(self.db) as db:
            db.execute("DROP TRIGGER reject_outbox_insert")
        item = self.outbox.enqueue("fault-injected", alert(), now_epoch=201)
        self.assertEqual(item.state, DeliveryState.QUEUED_OFFLINE)
        self.assertEqual(item.attempts, 0)

if __name__ == "__main__":
    unittest.main()
