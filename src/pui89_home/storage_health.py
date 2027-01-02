"""Read-only local storage health inspection for AI HOME."""
from __future__ import annotations

from datetime import datetime
from pathlib import Path
import os
import shutil
import sqlite3


def _valid_time(value):
    if not isinstance(value, str) or not value:
        return False
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return False
    return parsed.tzinfo is not None and parsed.utcoffset() is not None


def _file_snapshot(path: Path):
    """Return a stable metadata tuple for an existing regular file."""
    try:
        info = path.lstat()
    except FileNotFoundError:
        return (False, 0, None)
    if not path.is_file():
        raise ValueError("storage_sidecar_not_regular_file")
    info = path.stat()
    return (True, info.st_size, (info.st_ino, info.st_mtime_ns))


def inspect_local_storage(
    database_path,
    *,
    minimum_free_bytes,
    observed_at,
    maximum_database_bytes=None,
    expected_schema_version=None,
):
    """Inspect disk capacity and SQLite integrity without modifying the database.

    The configured database-size limit applies to the main SQLite file plus
    existing WAL/SHM sidecars. Thresholds are supplied by product configuration;
    this function never invents policy and never deletes, compacts, repairs,
    checkpoints, or overwrites data.
    """
    denied = {
        "storage_write_authority": False,
        "data_deletion_authority": False,
    }
    if (
        isinstance(minimum_free_bytes, bool)
        or not isinstance(minimum_free_bytes, int)
        or minimum_free_bytes < 0
        or not _valid_time(observed_at)
    ):
        return {
            "state": "HOLD",
            "reasons": ["invalid_capacity_threshold_or_timestamp"],
            **denied,
        }
    if maximum_database_bytes is not None and (
        isinstance(maximum_database_bytes, bool)
        or not isinstance(maximum_database_bytes, int)
        or maximum_database_bytes < 1
    ):
        return {
            "state": "HOLD",
            "reasons": ["invalid_database_size_limit"],
            **denied,
        }
    if expected_schema_version is not None and (
        isinstance(expected_schema_version, bool)
        or not isinstance(expected_schema_version, int)
        or expected_schema_version < 0
    ):
        return {
            "state": "HOLD",
            "reasons": ["invalid_expected_schema_version"],
            **denied,
        }
    if isinstance(database_path, bool) or not isinstance(
        database_path, (str, os.PathLike)
    ):
        return {
            "state": "HOLD",
            "reasons": ["database_path_invalid"],
            **denied,
        }

    try:
        db = Path(database_path).resolve(strict=False)
        if not db.is_file():
            return {
                "state": "HOLD",
                "reasons": ["database_missing_or_not_a_regular_file"],
                **denied,
            }

        sidecars = {
            "database": db,
            "wal": Path(str(db) + "-wal"),
            "shm": Path(str(db) + "-shm"),
        }
        before = {name: _file_snapshot(path) for name, path in sidecars.items()}
        footprint = sum(snapshot[1] for snapshot in before.values())
        disk = shutil.disk_usage(str(db.parent))

        uri = db.as_uri() + "?mode=ro"
        connection = sqlite3.connect(uri, uri=True, timeout=2)
        try:
            integrity_rows = connection.execute("PRAGMA integrity_check").fetchall()
            schema_version = connection.execute("PRAGMA user_version").fetchone()[0]
        finally:
            connection.close()

        after = {name: _file_snapshot(path) for name, path in sidecars.items()}
    except FileNotFoundError:
        return {
            "state": "HOLD",
            "reasons": ["database_missing_or_not_a_regular_file"],
            **denied,
        }
    except (OSError, sqlite3.Error, ValueError, TypeError, RuntimeError) as exc:
        reason = (
            "storage_sidecar_not_regular_file"
            if str(exc) == "storage_sidecar_not_regular_file"
            else "storage_inspection_failed:" + type(exc).__name__
        )
        return {"state": "HOLD", "reasons": [reason], **denied}

    reasons = []
    if before != after:
        reasons.append("database_changed_during_inspection")
    if not integrity_rows or any(row[0] != "ok" for row in integrity_rows):
        reasons.append("sqlite_integrity_check_failed")
    if expected_schema_version is not None and schema_version != expected_schema_version:
        reasons.append("sqlite_schema_version_mismatch")
    if maximum_database_bytes is not None and footprint > maximum_database_bytes:
        reasons.append("database_size_limit_exceeded_including_sidecars")
    if disk.free < minimum_free_bytes:
        reasons.append("free_space_below_configured_minimum")

    state = "HOLD" if reasons else "HEALTHY_READ_ONLY"
    if not reasons:
        reasons = ["read_only_storage_checks_passed"]
    return {
        "state": state,
        "observed_at": observed_at,
        "database_bytes": before["database"][1],
        "wal_bytes": before["wal"][1],
        "shm_bytes": before["shm"][1],
        "database_footprint_bytes": footprint,
        "free_bytes": disk.free,
        "total_bytes": disk.total,
        "sqlite_integrity": (
            "ok"
            if integrity_rows and all(row[0] == "ok" for row in integrity_rows)
            else "failed"
        ),
        "schema_version": schema_version,
        "reasons": reasons,
        **denied,
    }
