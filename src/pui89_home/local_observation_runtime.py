"""Offline AI HOME observation/event contracts. Metadata only; no hardware control."""
from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime
import hashlib, json, math, sqlite3

def _num(x):
 if isinstance(x,bool) or not isinstance(x,(int,float)): return False
 try: return math.isfinite(float(x))
 except (OverflowError,TypeError,ValueError): return False
def _time(x):
    if not isinstance(x,str) or not x.strip(): return None
    try: d=datetime.fromisoformat(x.replace("Z","+00:00"))
    except ValueError: return None
    return d if d.tzinfo and d.utcoffset() is not None else None

@dataclass(frozen=True)
class Observation:
    observation_id:str; source_id:str; metric:str; value:float; unit:str
    timestamp:str; zone_id:str; quality:float; sensor_state:str
    calibration_state:str; provenance_ref:str; independence_group:str=""

@dataclass(frozen=True)
class Assessment:
    state:str; reasons:tuple[str,...]; age_seconds:float|None

def assess_observation(o,*,now,max_age_seconds,min_quality=.5):
    if not isinstance(o,Observation): return Assessment("INVALID",("invalid_observation",),None)
    fields=(o.observation_id,o.source_id,o.metric,o.unit,o.zone_id,o.provenance_ref)
    if any(not isinstance(v,str) or not v.strip() for v in fields): return Assessment("INVALID",("metadata_missing",),None)
    if not _num(o.value) or not _num(o.quality) or not 0.0 <= float(o.quality) <= 1.0: return Assessment("INVALID",("value_or_quality_invalid",),None)
    if not _num(max_age_seconds) or max_age_seconds<0 or not _num(min_quality) or not 0<=min_quality<=1: return Assessment("INVALID",("limits_invalid",),None)
    t,n=_time(o.timestamp),_time(now)
    if t is None or n is None: return Assessment("INVALID",("timestamp_invalid_or_timezone_naive",),None)
    age=(n-t).total_seconds()
    if age<0: return Assessment("INVALID",("timestamp_in_future",),age)
    reasons=[]
    if o.sensor_state!="HEALTHY": reasons.append("sensor_not_healthy")
    if o.calibration_state!="CURRENT": reasons.append("calibration_not_current")
    if age>max_age_seconds: reasons.append("observation_stale")
    if o.quality<min_quality: reasons.append("quality_below_minimum")
    return Assessment("UNCERTAIN" if reasons else "VALID",tuple(reasons),age)

@dataclass(frozen=True)
class SensorHealth:
    source_id:str; state:str; reasons:tuple[str,...]; calibration_due:bool

def evaluate_sensor_health(source_id,*,connected,self_test_ok,last_seen,now,max_age_seconds,calibration_due_at):
    if not isinstance(source_id,str) or not source_id.strip(): return SensorHealth("UNKNOWN","UNKNOWN",("source_id_missing",),True)
    if not isinstance(connected,bool) or not isinstance(self_test_ok,bool): return SensorHealth(source_id,"UNKNOWN",("status_unknown",),True)
    seen,current=_time(last_seen),_time(now)
    if seen is None or current is None or not _num(max_age_seconds) or max_age_seconds<0: return SensorHealth(source_id,"UNKNOWN",("time_or_limit_invalid",),True)
    if not connected: return SensorHealth(source_id,"DISCONNECTED",("sensor_disconnected",),True)
    if not self_test_ok: return SensorHealth(source_id,"FAULT",("self_test_failed",),True)
    age=(current-seen).total_seconds()
    if age<0 or age>max_age_seconds: return SensorHealth(source_id,"STALE",("heartbeat_stale_or_future",),True)
    due=_time(calibration_due_at) if calibration_due_at else None
    if due is None: return SensorHealth(source_id,"CALIBRATION_UNKNOWN",("calibration_due_unknown",),True)
    overdue=current>due
    return SensorHealth(source_id,"CALIBRATION_OVERDUE" if overdue else "HEALTHY",("calibration_overdue",) if overdue else (),overdue)

@dataclass(frozen=True)
class Disagreement:
    state:str; difference:float|None; reasons:tuple[str,...]

def compare_independent_observations(a,b,*,now,max_age_seconds,max_skew_seconds,tolerance):
    if not isinstance(a,Observation) or not isinstance(b,Observation): return Disagreement("HOLD",None,("invalid_observation",))
    source_a = a.source_id.strip().casefold() if isinstance(a.source_id, str) else ""
    source_b = b.source_id.strip().casefold() if isinstance(b.source_id, str) else ""
    group_a = a.independence_group.strip().casefold() if isinstance(a.independence_group, str) else ""
    group_b = b.independence_group.strip().casefold() if isinstance(b.independence_group, str) else ""
    if not source_a or not source_b or not group_a or not group_b:
        return Disagreement("INSUFFICIENT_INDEPENDENCE",None,("independence_not_proven",))
    if source_a == source_b or group_a == group_b:
        return Disagreement("INSUFFICIENT_INDEPENDENCE",None,("independence_not_proven",))
    if (a.metric,a.unit,a.zone_id)!=(b.metric,b.unit,b.zone_id): return Disagreement("INCOMPARABLE",None,("scope_mismatch",))
    for o in (a,b):
        r=assess_observation(o,now=now,max_age_seconds=max_age_seconds)
        if r.state!="VALID": return Disagreement("UNCERTAIN",None,(f"{o.source_id}_invalid",*r.reasons))
    if not _num(max_skew_seconds) or max_skew_seconds<0 or not _num(tolerance) or tolerance<0: return Disagreement("HOLD",None,("comparison_limits_invalid",))
    if abs((_time(a.timestamp)-_time(b.timestamp)).total_seconds())>max_skew_seconds: return Disagreement("UNCERTAIN",None,("time_skew_exceeded",))
    delta=abs(float(a.value)-float(b.value))
    if not math.isfinite(delta):
        return Disagreement("HOLD",None,("sensor_difference_not_finite",))
    return Disagreement("DISAGREEMENT" if delta>tolerance else "AGREEMENT_WITHIN_TOLERANCE",delta,("sensor_values_disagree",) if delta>tolerance else ())

@dataclass(frozen=True)
class EventRule:
    rule_id:str; metric:str; unit:str; zone_id:str; minimum:float|None
    maximum:float|None; severity:str; description:str

def evaluate_event_rule(o,rule,*,now,max_age_seconds,min_quality=.5):
    if not isinstance(rule,EventRule) or not isinstance(rule.rule_id,str) or not rule.rule_id.strip(): return {"state":"HOLD","event":None,"reasons":["invalid_rule"]}
    if rule.severity not in {"INFO","NOTICE","WARNING"}: return {"state":"HOLD","event":None,"reasons":["severity_invalid"]}
    if rule.minimum is None and rule.maximum is None: return {"state":"HOLD","event":None,"reasons":["threshold_missing"]}
    if (rule.minimum is not None and not _num(rule.minimum)) or (rule.maximum is not None and not _num(rule.maximum)): return {"state":"HOLD","event":None,"reasons":["threshold_invalid"]}
    if rule.minimum is not None and rule.maximum is not None and rule.minimum>rule.maximum: return {"state":"HOLD","event":None,"reasons":["threshold_order_invalid"]}
    if not isinstance(o,Observation) or (o.metric,o.unit,o.zone_id)!=(rule.metric,rule.unit,rule.zone_id): return {"state":"HOLD","event":None,"reasons":["scope_mismatch"]}
    valid=assess_observation(o,now=now,max_age_seconds=max_age_seconds,min_quality=min_quality)
    if valid.state!="VALID": return {"state":"UNCERTAIN","event":None,"reasons":["observation_not_valid",*valid.reasons]}
    outside=(rule.minimum is not None and o.value<rule.minimum) or (rule.maximum is not None and o.value>rule.maximum)
    if not outside: return {"state":"WITHIN_CONFIGURED_RANGE_NOT_SAFE","event":None,"reasons":["not_a_safety_assessment"]}
    return {"state":"EVENT","event":{"rule_id":rule.rule_id,"observation_id":o.observation_id,"source_id":o.source_id,"metric":o.metric,"value":float(o.value),"unit":o.unit,"zone_id":o.zone_id,"timestamp":o.timestamp,"quality":float(o.quality),"severity":rule.severity,"description":rule.description,"evidence_ref":o.provenance_ref,"assessment_scope":"INFORMATIONAL_NOT_DIAGNOSIS_OR_CERTIFIED_ALARM"},"reasons":["configured_threshold_exceeded"]}

class LocalEventLedger:
    """SQLite metadata ledger with a tamper-evident (not tamper-proof) audit hash chain.

    The ledger stores metadata only. A hash chain detects row edits when independently
    checked, but an attacker able to rewrite the whole database can recompute it.
    This is not a secure element, digital signature, authenticated log, or certification.
    """
    _GENESIS = "0" * 64

    def __init__(self,path=":memory:"):
        self.db=sqlite3.connect(path); self.db.row_factory=sqlite3.Row
        self.db.executescript("""CREATE TABLE IF NOT EXISTS events(event_id TEXT PRIMARY KEY,created_at TEXT NOT NULL,zone_id TEXT NOT NULL,metric TEXT NOT NULL,severity TEXT NOT NULL,status TEXT NOT NULL,payload TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS audit(seq INTEGER PRIMARY KEY AUTOINCREMENT,event_id TEXT,action TEXT NOT NULL,at TEXT NOT NULL,detail TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS audit_chain_meta(key TEXT PRIMARY KEY,value TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS notifications(
            notification_id TEXT PRIMARY KEY,
            event_id TEXT NOT NULL,
            channel TEXT NOT NULL,
            state TEXT NOT NULL,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL,
            attempt_count INTEGER NOT NULL DEFAULT 0,
            transport_ref TEXT NOT NULL DEFAULT '',
            error_code TEXT NOT NULL DEFAULT ''
        );""")
        columns={row["name"] for row in self.db.execute("PRAGMA table_info(audit)")}
        if "previous_hash" not in columns:
            self.db.execute("ALTER TABLE audit ADD COLUMN previous_hash TEXT")
        if "record_hash" not in columns:
            self.db.execute("ALTER TABLE audit ADD COLUMN record_hash TEXT")
        legacy=self.db.execute("SELECT 1 FROM audit WHERE record_hash IS NULL LIMIT 1").fetchone()
        if legacy:
            self.db.execute("INSERT OR REPLACE INTO audit_chain_meta(key,value) VALUES('legacy_history_rehashed','true')")
            for row in self.db.execute("SELECT * FROM audit ORDER BY seq").fetchall():
                if row["record_hash"] is None:
                    self._seal_existing_audit_row(row)
        self.db.commit()

    @staticmethod
    def _audit_digest(seq,event_id,action,at,detail,previous_hash):
        body={"seq":seq,"event_id":event_id,"action":action,"at":at,
              "detail":detail,"previous_hash":previous_hash}
        canonical=json.dumps(body,sort_keys=True,separators=(",",":"),allow_nan=False)
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()

    def _seal_existing_audit_row(self,row):
        previous=self.db.execute(
            "SELECT record_hash FROM audit WHERE seq < ? ORDER BY seq DESC LIMIT 1",
            (row["seq"],)).fetchone()
        previous_hash=previous["record_hash"] if previous else self._GENESIS
        digest=self._audit_digest(row["seq"],row["event_id"],row["action"],
                                  row["at"],row["detail"],previous_hash)
        self.db.execute("UPDATE audit SET previous_hash=?,record_hash=? WHERE seq=?",
                        (previous_hash,digest,row["seq"]))

    def _append_audit(self,event_id,action,at,detail):
        cursor=self.db.execute(
            "INSERT INTO audit(event_id,action,at,detail,previous_hash,record_hash) "
            "VALUES(?,?,?,?,NULL,NULL)",(event_id,action,at,detail))
        seq=cursor.lastrowid
        previous=self.db.execute(
            "SELECT record_hash FROM audit WHERE seq < ? ORDER BY seq DESC LIMIT 1",
            (seq,)).fetchone()
        previous_hash=previous["record_hash"] if previous else self._GENESIS
        digest=self._audit_digest(seq,event_id,action,at,detail,previous_hash)
        self.db.execute("UPDATE audit SET previous_hash=?,record_hash=? WHERE seq=?",
                        (previous_hash,digest,seq))

    def _rebuild_audit_chain(self):
        """Re-seal rows after an explicit privacy deletion mutation."""
        previous_hash=self._GENESIS
        rows=self.db.execute("SELECT * FROM audit ORDER BY seq").fetchall()
        for row in rows:
            digest=self._audit_digest(row["seq"],row["event_id"],row["action"],
                                      row["at"],row["detail"],previous_hash)
            self.db.execute("UPDATE audit SET previous_hash=?,record_hash=? WHERE seq=?",
                            (previous_hash,digest,row["seq"]))
            previous_hash=digest

    def verify_audit_chain(self):
        """Verify row hashes and links without overstating historical provenance."""
        previous_hash=self._GENESIS
        rows=self.db.execute("SELECT * FROM audit ORDER BY seq").fetchall()
        for row in rows:
            if row["previous_hash"] != previous_hash:
                return {"state":"INVALID","verified_records":0,
                        "failed_sequence":row["seq"],"reason":"previous_hash_mismatch"}
            expected=self._audit_digest(row["seq"],row["event_id"],row["action"],
                                         row["at"],row["detail"],previous_hash)
            if row["record_hash"] != expected:
                return {"state":"INVALID","verified_records":0,
                        "failed_sequence":row["seq"],"reason":"record_hash_mismatch"}
            previous_hash=expected
        legacy=self.db.execute(
            "SELECT value FROM audit_chain_meta WHERE key='legacy_history_rehashed'").fetchone()
        return {"state":"VALID_LEGACY_BASELINE_NOT_AUTHENTICATED" if legacy else "VALID",
                "verified_records":len(rows),
                "reason":"pre-upgrade history was rehashed; earlier authenticity is not established" if legacy else "hash_chain_consistent"}

    def add(self,event):
        keys=("event_id","created_at","zone_id","metric","severity")
        allowed={
            "event_id","created_at","zone_id","metric","severity","observation_id",
            "source_id","rule_id","value","unit","quality","timestamp","description",
            "evidence_ref","assessment_scope","reason_codes",
        }
        if not isinstance(event,dict) or any(not isinstance(event.get(k),str) or not event[k].strip() for k in keys):
            raise ValueError("required event metadata missing")
        unknown=set(event)-allowed
        if unknown:
            raise ValueError("unsupported event fields; metadata allowlist only")
        if _time(event["created_at"]) is None:
            raise ValueError("timezone-aware created_at required")
        if event["severity"] not in {"INFO","NOTICE","WARNING"}:
            raise ValueError("unsupported event severity")
        for field in ("value","quality"):
            if field in event and not _num(event[field]):
                raise ValueError(f"{field} must be finite numeric metadata")
        if "quality" in event and not 0.0 <= float(event["quality"]) <= 1.0:
            raise ValueError("quality must be in [0,1]")
        if "timestamp" in event and _time(event["timestamp"]) is None:
            raise ValueError("event timestamp must be timezone-aware")
        if "reason_codes" in event and (
            not isinstance(event["reason_codes"],list)
            or not all(isinstance(item,str) and item.strip() for item in event["reason_codes"])
        ):
            raise ValueError("reason_codes must be a flat list of non-empty strings")
        string_fields = {
            "event_id", "created_at", "zone_id", "metric", "severity",
            "observation_id", "source_id", "rule_id", "unit", "timestamp",
            "description", "evidence_ref", "assessment_scope",
        }
        numeric_fields = {"value", "quality"}
        for key, value in event.items():
            if key in string_fields:
                if not isinstance(value, str):
                    raise ValueError(f"{key} must be a string metadata field")
                if len(value) > 512:
                    raise ValueError("event text field exceeds metadata limit")
            elif key in numeric_fields:
                if not _num(value):
                    raise ValueError(f"{key} must be finite numeric metadata")
            elif key == "reason_codes":
                # The earlier check guarantees a flat list of non-empty strings.
                if len(value) > 64 or any(len(item) > 128 for item in value):
                    raise ValueError("reason_codes exceeds metadata limits")
            else:
                # Defensive fail-closed guard if the allowlist changes later.
                raise ValueError("unsupported event metadata field")
        payload=json.dumps(event,sort_keys=True,separators=(",",":"),allow_nan=False)
        self.db.execute("INSERT INTO events VALUES(?,?,?,?,?,?,?)",(event["event_id"],event["created_at"],event["zone_id"],event["metric"],event["severity"],"OPEN",payload))
        self._append_audit(event["event_id"],"CREATED",event["created_at"],"metadata_event_created"); self.db.commit()
    def transition(self,event_id,action,*,at):
        if action not in {"ACKNOWLEDGED","DISMISSED"} or _time(at) is None: raise ValueError("invalid transition")
        row=self.db.execute("SELECT status FROM events WHERE event_id=?",(event_id,)).fetchone()
        if row is None: raise KeyError(event_id)
        if row["status"]!="OPEN": raise ValueError("only OPEN events transition")
        self.db.execute("UPDATE events SET status=? WHERE event_id=?",(action,event_id))
        self._append_audit(event_id,action,at,"user_state_transition"); self.db.commit()
    def review(self,event_id,decision,*,reviewer,note,at):
        """Persist an explicit human acknowledge/dismiss decision; never executes actions."""
        if decision not in {"ACKNOWLEDGED","DISMISSED"} or _time(at) is None:
            raise ValueError("invalid_review_decision_or_time")
        if not isinstance(event_id,str) or not event_id.strip():
            raise ValueError("event_id_required")
        if not isinstance(reviewer,str) or not reviewer.strip() or len(reviewer)>80:
            raise ValueError("reviewer_required_or_too_long")
        if not isinstance(note,str) or not note.strip() or len(note)>512:
            raise ValueError("review_note_required_or_too_long")
        row=self.db.execute("SELECT status FROM events WHERE event_id=?",(event_id,)).fetchone()
        if row is None:
            raise KeyError(event_id)
        if row["status"]!="OPEN":
            raise ValueError("only_OPEN_events_can_be_reviewed")
        detail=json.dumps({"reviewer":reviewer.strip(),"note":note.strip()},
                          sort_keys=True,separators=(",",":"),ensure_ascii=False)
        self.db.execute("UPDATE events SET status=? WHERE event_id=?",(decision,event_id))
        self._append_audit(event_id,decision,at,detail)
        self.db.commit()

    def review_queue(self):
        """Return a minimal metadata-only queue; no media, credentials or execution controls."""
        return [dict(r) for r in self.db.execute(
            "SELECT event_id,created_at,zone_id,metric,severity,status "
            "FROM events WHERE status='OPEN' "
            "ORDER BY CASE severity WHEN 'WARNING' THEN 0 WHEN 'NOTICE' THEN 1 ELSE 2 END,"
            "created_at,event_id")]

    def enqueue_notification(self,notification_id,event_id,channel,*,at):
        """Persist a metadata-only notification request; this method sends nothing."""
        if not all(isinstance(v,str) and v.strip() for v in (notification_id,event_id,channel)):
            raise ValueError("notification_id_event_id_channel_required")
        if len(notification_id)>80 or len(channel)>40 or channel not in {"LOCAL_REVIEW","LOCAL_INDICATOR","REMOTE_OPTIONAL"}:
            raise ValueError("notification_channel_or_identifier_invalid")
        if _time(at) is None:
            raise ValueError("timezone_aware_notification_timestamp_required")
        integrity=self.verify_audit_chain()
        if integrity["state"] not in {"VALID","VALID_LEGACY_BASELINE_NOT_AUTHENTICATED"}:
            raise ValueError("audit_chain_invalid_notification_enqueue_refused")
        if self.db.execute("SELECT 1 FROM events WHERE event_id=?",(event_id,)).fetchone() is None:
            raise KeyError(event_id)
        if self.db.execute("SELECT 1 FROM notifications WHERE notification_id=?",(notification_id,)).fetchone():
            raise ValueError("notification_id_duplicate")
        detail=json.dumps({"channel":channel,"state":"QUEUED"},sort_keys=True,separators=(",",":"))
        self.db.execute(
            "INSERT INTO notifications(notification_id,event_id,channel,state,created_at,updated_at) "
            "VALUES(?,?,?,'QUEUED',?,?)",(notification_id,event_id,channel,at,at))
        self._append_audit(event_id,"NOTIFICATION_QUEUED",at,detail)
        self.db.commit()

    def mark_notification_attempt(self,notification_id,*,at):
        """Record that an external transport attempt was initiated; does not perform it."""
        if not isinstance(notification_id,str) or not notification_id.strip() or _time(at) is None:
            raise ValueError("notification_id_or_attempt_time_invalid")
        integrity=self.verify_audit_chain()
        if integrity["state"] not in {"VALID","VALID_LEGACY_BASELINE_NOT_AUTHENTICATED"}:
            raise ValueError("audit_chain_invalid_notification_attempt_refused")
        row=self.db.execute("SELECT * FROM notifications WHERE notification_id=?",(notification_id,)).fetchone()
        if row is None: raise KeyError(notification_id)
        if row["state"]!="QUEUED": raise ValueError("notification_not_queued")
        self.db.execute("UPDATE notifications SET state='ATTEMPTED',updated_at=?,attempt_count=attempt_count+1 WHERE notification_id=?",(at,notification_id))
        detail=json.dumps({"notification_id":notification_id,"state":"ATTEMPTED","attempt_count":row["attempt_count"]+1},sort_keys=True,separators=(",",":"))
        self._append_audit(row["event_id"],"NOTIFICATION_ATTEMPTED",at,detail)
        self.db.commit()

    def report_notification_result(self,notification_id,result,*,at,transport_ref="",error_code=""):
        """Persist a caller-reported transport result; no transport or delivery is implemented here."""
        if not isinstance(result,str) or result not in {"DELIVERED","FAILED"} or not isinstance(notification_id,str) or not notification_id.strip() or _time(at) is None:
            raise ValueError("notification_result_or_timestamp_invalid")
        if not isinstance(transport_ref,str) or not isinstance(error_code,str) or len(transport_ref)>160 or len(error_code)>80:
            raise ValueError("notification_result_metadata_invalid")
        if result=="DELIVERED" and not transport_ref.strip():
            raise ValueError("delivered_result_requires_transport_reference")
        if result=="FAILED" and not error_code.strip():
            raise ValueError("failed_result_requires_error_code")
        integrity=self.verify_audit_chain()
        if integrity["state"] not in {"VALID","VALID_LEGACY_BASELINE_NOT_AUTHENTICATED"}:
            raise ValueError("audit_chain_invalid_notification_result_refused")
        row=self.db.execute("SELECT * FROM notifications WHERE notification_id=?",(notification_id,)).fetchone()
        if row is None: raise KeyError(notification_id)
        if row["state"]!="ATTEMPTED": raise ValueError("notification_attempt_required")
        self.db.execute(
            "UPDATE notifications SET state=?,updated_at=?,transport_ref=?,error_code=? WHERE notification_id=?",
            (result,at,transport_ref.strip(),error_code.strip(),notification_id))
        detail=json.dumps({"notification_id":notification_id,"state":result,
                           "transport_ref":transport_ref.strip(),"error_code":error_code.strip(),
                           "result_source":"caller_reported_not_independently_verified"},
                          sort_keys=True,separators=(",",":"))
        self._append_audit(row["event_id"],"NOTIFICATION_RESULT_REPORTED",at,detail)
        self.db.commit()

    def notification_queue(self,*,include_terminal=False):
        """Return metadata-only queue state; never claims transport delivery independently."""
        if not isinstance(include_terminal,bool): raise ValueError("include_terminal_must_be_boolean")
        query="SELECT notification_id,event_id,channel,state,created_at,updated_at,attempt_count,transport_ref,error_code FROM notifications"
        if not include_terminal: query+=" WHERE state IN ('QUEUED','ATTEMPTED')"
        query+=" ORDER BY created_at,notification_id"
        return [dict(r) for r in self.db.execute(query)]

    def notification_status_counts(self):
        return {r["state"]:r["count"] for r in self.db.execute(
            "SELECT state,COUNT(*) AS count FROM notifications GROUP BY state ORDER BY state")}

    def list_events(self): return [dict(r) for r in self.db.execute("SELECT * FROM events ORDER BY created_at,event_id")]
    def audit_history(self): return [dict(r) for r in self.db.execute("SELECT * FROM audit ORDER BY seq")]
    def export_json(self): return json.dumps(self.list_events(),sort_keys=True,indent=2,allow_nan=False)
    def export_bundle_json(self):
        """Export event metadata and audit evidence only when the chain verifies."""
        integrity=self.verify_audit_chain()
        if integrity["state"] not in {"VALID","VALID_LEGACY_BASELINE_NOT_AUTHENTICATED"}:
            raise ValueError("audit_chain_invalid_export_refused")
        bundle={
            "schema_version":1,
            "export_scope":"metadata_only_no_raw_media_credentials_or_tokens",
            "events":self.list_events(),
            "audit_history":self.audit_history(),
            "audit_chain":integrity,
        }
        return json.dumps(bundle,sort_keys=True,indent=2,allow_nan=False)
    def delete_all_events(self,*,at):
        if _time(at) is None: raise ValueError("timezone-aware deletion timestamp required")
        integrity=self.verify_audit_chain()
        if integrity["state"] not in {"VALID","VALID_LEGACY_BASELINE_NOT_AUTHENTICATED"}:
            raise ValueError("audit_chain_invalid_deletion_refused")
        ids=[r[0] for r in self.db.execute("SELECT event_id FROM events")]
        n=len(ids)
        if ids:
            marks=",".join("?" for _ in ids)
            self.db.execute(f"UPDATE audit SET event_id=NULL WHERE event_id IN ({marks})",ids)
        self.db.execute("DELETE FROM events")
        self._rebuild_audit_chain()
        self._append_audit(None,"DATA_DELETION",at,f"deleted_event_count={n}")
        self.db.commit()
        return n
    def close(self): self.db.close()

def transition_notification(notification_id,current_state,requested_state,*,local_event_recorded):
    allowed={"QUEUED":{"SENT","FAILED"},"SENT":{"DELIVERED","FAILED"}}
    if not isinstance(notification_id,str) or not notification_id.strip() or not isinstance(local_event_recorded,bool): return {"state":"HOLD","reasons":["invalid_input"]}
    if not local_event_recorded: return {"state":"HOLD","reasons":["local_event_required"]}
    if requested_state not in allowed.get(current_state,set()): return {"state":"HOLD","reasons":["invalid_transition"]}
    return {"state":requested_state,"reasons":["delivery_state_only_local_event_remains_primary"]}


def evaluate_startup_gate(checks):
    required=("sensor_self_test","storage_ready","power_telemetry_valid","safety_feedback_valid","privacy_state_valid","clock_valid")
    if not isinstance(checks,dict) or set(checks)!=set(required) or any(not isinstance(checks[k],bool) for k in required):
        return {"state":"HOLD","reasons":["startup_check_missing_unknown_or_extra"],"motor_enable_authority":False,"capture_enable_authority":False}
    failed=[k for k in required if not checks[k]]
    if failed: return {"state":"HOLD","reasons":["startup_check_failed:"+k for k in failed],"motor_enable_authority":False,"capture_enable_authority":False}
    return {"state":"PRECHECK_READY_FOR_HUMAN_REVIEW_ONLY","reasons":["software_inputs_valid_hardware_not_verified"],"motor_enable_authority":False,"capture_enable_authority":False}

def evaluate_shutdown_state(checks):
    required=("motion_zero","drive_inhibit_confirmed","capture_inhibit_confirmed","charge_disabled","storage_flush_complete","fault_state_recorded")
    if not isinstance(checks,dict) or set(checks)!=set(required) or any(not isinstance(checks[k],bool) for k in required):
        return {"state":"SHUTDOWN_HOLD","reasons":["shutdown_check_missing_unknown_or_extra"]}
    failed=[k for k in required if not checks[k]]
    return {"state":"SHUTDOWN_OBSERVED_SOFTWARE_ONLY" if not failed else "SHUTDOWN_HOLD","reasons":[] if not failed else ["shutdown_check_failed:"+k for k in failed]}

def evaluate_watchdog_heartbeat(last_heartbeat,now,*,max_age_seconds):
    last,current=_time(last_heartbeat),_time(now)
    if last is None or current is None or not _num(max_age_seconds) or max_age_seconds<0:
        return {"state":"HOLD","reasons":["heartbeat_time_or_limit_invalid"]}
    age=(current-last).total_seconds()
    if age<0 or age>max_age_seconds: return {"state":"FAULT_LATCHED","reasons":["heartbeat_stale_or_future"],"age_seconds":age}
    return {"state":"HEARTBEAT_CURRENT_SOFTWARE_ONLY","reasons":[],"age_seconds":age}

def evaluate_motion_request(request,limits):
    fields=("speed_mps","acceleration_mps2","turn_rate_rps","localization_confidence","sensor_fresh","safety_state")
    limit_fields=("max_speed_mps","max_acceleration_mps2","max_turn_rate_rps","minimum_localization_confidence")
    if not isinstance(request,dict) or not isinstance(limits,dict) or set(request)!=set(fields) or set(limits)!=set(limit_fields):
        return {"state":"HOLD","reasons":["motion_request_or_limits_incomplete"],"actuation_authority":False}
    nums=(request["speed_mps"],request["acceleration_mps2"],request["turn_rate_rps"],request["localization_confidence"],limits["max_speed_mps"],limits["max_acceleration_mps2"],limits["max_turn_rate_rps"],limits["minimum_localization_confidence"])
    if not all(_num(x) for x in nums) or not isinstance(request["sensor_fresh"],bool) or not isinstance(request["safety_state"],str):
        return {"state":"HOLD","reasons":["motion_request_values_invalid"],"actuation_authority":False}
    if any(x<0 for x in nums[:3]) or any(x<=0 for x in nums[4:7]) or not 0<=nums[3]<=1 or not 0<=nums[7]<=1:
        return {"state":"HOLD","reasons":["motion_limits_or_values_out_of_domain"],"actuation_authority":False}
    failures=[]
    if request["speed_mps"]>limits["max_speed_mps"]: failures.append("speed_limit_exceeded")
    if request["acceleration_mps2"]>limits["max_acceleration_mps2"]: failures.append("acceleration_limit_exceeded")
    if request["turn_rate_rps"]>limits["max_turn_rate_rps"]: failures.append("turn_rate_limit_exceeded")
    if request["localization_confidence"]<limits["minimum_localization_confidence"]: failures.append("localization_confidence_below_limit")
    if not request["sensor_fresh"]: failures.append("motion_sensor_data_stale")
    if request["safety_state"]!="PRECHECK_READY_FOR_INDEPENDENT_HARDWARE_REVIEW": failures.append("safety_state_not_review_ready")
    if failures: return {"state":"BLOCKED","reasons":failures,"actuation_authority":False}
    return {"state":"REVIEW_REQUIRED_NOT_AUTHORIZED","reasons":["limits_checked_only_human_and_hardware_review_required"],"actuation_authority":False}

def evaluate_dock_approach(*,obstacle_clear,alignment_confirmed,retry_count,max_retries):
    if not isinstance(obstacle_clear,bool) or not isinstance(alignment_confirmed,bool) or isinstance(retry_count,bool) or not isinstance(retry_count,int) or isinstance(max_retries,bool) or not isinstance(max_retries,int) or retry_count<0 or max_retries<0:
        return {"state":"HOLD","reasons":["dock_state_or_retry_limit_invalid"],"charge_enable_authority":False}
    if not obstacle_clear: return {"state":"ABORT_AND_REPORT","reasons":["dock_approach_obstructed"],"charge_enable_authority":False}
    if alignment_confirmed: return {"state":"ALIGNMENT_OBSERVED_CHARGE_DISABLED","reasons":["charge_requires_independent_electrical_interlocks"],"charge_enable_authority":False}
    if retry_count>=max_retries: return {"state":"ABORT_AND_REPORT","reasons":["dock_retry_limit_reached"],"charge_enable_authority":False}
    return {"state":"BOUNDED_RETRY_PROPOSAL","reasons":["alignment_not_confirmed"],"charge_enable_authority":False}

def evaluate_unexpected_motion(*,commanded_stationary,measured_speed_mps,threshold_mps,telemetry_fresh):
    if not isinstance(commanded_stationary,bool) or not isinstance(telemetry_fresh,bool) or not _num(measured_speed_mps) or not _num(threshold_mps) or threshold_mps<=0 or measured_speed_mps<0:
        return {"state":"HOLD","reasons":["motion_feedback_invalid"],"drive_isolation_authority":False}
    if not telemetry_fresh: return {"state":"HOLD","reasons":["motion_feedback_stale"],"drive_isolation_authority":False}
    if commanded_stationary and measured_speed_mps>threshold_mps:
        return {"state":"UNEXPECTED_MOTION_FAULT_LATCHED","reasons":["motion_detected_while_stationary"],"drive_isolation_authority":False}
    return {"state":"NO_UNEXPECTED_MOTION_OBSERVED_NOT_SAFE_CERTIFICATION","reasons":[],"drive_isolation_authority":False}


def evaluate_human_review_recommendation(recommendation):
    """Validate an informational recommendation; never issue or execute commands."""
    required = {"recommendation_id", "summary", "evidence_refs", "review_required"}
    prohibited = {"command", "actuator", "device_target", "execute", "automation"}
    if not isinstance(recommendation, dict) or set(recommendation) != required:
        return {"state": "HOLD", "reasons": ["recommendation_schema_invalid"],
                "execution_authority": False, "actuation_authority": False}
    if prohibited.intersection(recommendation):
        return {"state": "HOLD", "reasons": ["actuation_or_automation_field_prohibited"],
                "execution_authority": False, "actuation_authority": False}
    rid, summary = recommendation["recommendation_id"], recommendation["summary"]
    refs, review = recommendation["evidence_refs"], recommendation["review_required"]
    if (not isinstance(rid, str) or not rid.strip()
            or not isinstance(summary, str) or not summary.strip()
            or len(summary) > 512
            or not isinstance(refs, (list, tuple))
            or not refs
            or not all(isinstance(x, str) and x.strip() for x in refs)
            or not isinstance(review, bool)):
        return {"state": "HOLD", "reasons": ["recommendation_fields_invalid"],
                "execution_authority": False, "actuation_authority": False}
    if not review:
        return {"state": "HOLD", "reasons": ["human_review_cannot_be_bypassed"],
                "execution_authority": False, "actuation_authority": False}
    return {"state": "PENDING_HUMAN_REVIEW",
            "reasons": ["informational_only_no_device_control"],
            "recommendation_id": rid, "summary": summary,
            "evidence_refs": tuple(refs),
            "execution_authority": False, "actuation_authority": False}
