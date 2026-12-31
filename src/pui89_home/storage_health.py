"""Read-only local storage health inspection for AI HOME."""
from __future__ import annotations
from datetime import datetime
from pathlib import Path
import sqlite3, shutil

def _valid_time(value):
    if not isinstance(value,str) or not value: return False
    try: d=datetime.fromisoformat(value.replace("Z","+00:00"))
    except ValueError: return False
    return d.tzinfo is not None and d.utcoffset() is not None

def inspect_local_storage(database_path, *, minimum_free_bytes, observed_at,
                          maximum_database_bytes=None, expected_schema_version=None):
    """Inspect disk capacity and SQLite integrity without modifying the database.

    Thresholds are supplied by the product configuration; this module invents
    no capacity policy and never deletes, compacts, repairs or overwrites data.
    """
    denied={"storage_write_authority":False,"data_deletion_authority":False}
    if (isinstance(minimum_free_bytes,bool) or not isinstance(minimum_free_bytes,int)
            or minimum_free_bytes<0 or not _valid_time(observed_at)):
        return {"state":"HOLD","reasons":["invalid_capacity_threshold_or_timestamp"],**denied}
    if maximum_database_bytes is not None and (
        isinstance(maximum_database_bytes,bool) or not isinstance(maximum_database_bytes,int)
        or maximum_database_bytes<1):
        return {"state":"HOLD","reasons":["invalid_database_size_limit"],**denied}
    if expected_schema_version is not None and (
        isinstance(expected_schema_version,bool) or not isinstance(expected_schema_version,int)
        or expected_schema_version<0):
        return {"state":"HOLD","reasons":["invalid_expected_schema_version"],**denied}
    db=Path(database_path)
    if not db.is_file():
        return {"state":"HOLD","reasons":["database_missing_or_not_a_regular_file"],**denied}
    try:
        disk=shutil.disk_usage(str(db.parent))
        size=db.stat().st_size
        uri=db.resolve().as_uri()+"?mode=ro"
        connection=sqlite3.connect(uri,uri=True,timeout=2)
        try:
            integrity=connection.execute("PRAGMA integrity_check").fetchone()
            schema_version=connection.execute("PRAGMA user_version").fetchone()[0]
        finally:
            connection.close()
    except (OSError,sqlite3.Error,ValueError) as exc:
        return {"state":"HOLD","reasons":["storage_inspection_failed:"+type(exc).__name__],**denied}
    reasons=[]
    if integrity is None or integrity[0]!="ok": reasons.append("sqlite_integrity_check_failed")
    if expected_schema_version is not None and schema_version!=expected_schema_version:
        reasons.append("sqlite_schema_version_mismatch")
    if maximum_database_bytes is not None and size>maximum_database_bytes:
        reasons.append("database_size_limit_exceeded")
    if disk.free<minimum_free_bytes: reasons.append("free_space_below_configured_minimum")
    state="HOLD" if reasons else "HEALTHY_READ_ONLY"
    if not reasons: reasons=["read_only_storage_checks_passed"]
    return {"state":state,"observed_at":observed_at,"database_bytes":size,
            "free_bytes":disk.free,"total_bytes":disk.total,"sqlite_integrity":integrity[0] if integrity else "unknown",
            "schema_version":schema_version,"reasons":reasons,**denied}
