"""Evidence-bound local maintenance diagnostic aggregation."""
from __future__ import annotations
from datetime import datetime

_ALLOWED={"PASS","WARN","FAIL","UNKNOWN"}

def _parse(value):
    if not isinstance(value,str) or not value: return None
    try: d=datetime.fromisoformat(value.replace("Z","+00:00"))
    except ValueError: return None
    return d if d.tzinfo is not None and d.utcoffset() is not None else None

def evaluate_maintenance_snapshot(checks, *, observed_at, service_due_at):
    """Aggregate supplied, evidence-linked check outcomes; never run actuators.

    A PASS is only the upstream check's recorded result. This function does
    not independently measure sensors, inspect hardware or certify service.
    """
    now=_parse(observed_at); due=_parse(service_due_at)
    denied={"maintenance_execution_authority":False,"actuation_authority":False}
    if now is None or due is None or due<now:
        return {"state":"HOLD","reasons":["invalid_or_past_maintenance_schedule_timestamp"],**denied}
    if not isinstance(checks,list) or not checks:
        return {"state":"HOLD","reasons":["diagnostic_check_list_missing"],**denied}
    seen=set(); normalized=[]
    for item in checks:
        if not isinstance(item,dict) or set(item)!={"check_id","status","evidence_ref"}:
            return {"state":"HOLD","reasons":["diagnostic_check_schema_invalid"],**denied}
        cid=item["check_id"]; status=item["status"]; ref=item["evidence_ref"]
        if not isinstance(cid,str) or not cid.strip() or cid in seen:
            return {"state":"HOLD","reasons":["diagnostic_check_id_missing_or_duplicate"],**denied}
        if status not in _ALLOWED or not isinstance(ref,str) or not ref.strip():
            return {"state":"HOLD","reasons":["diagnostic_status_or_evidence_invalid"],**denied}
        seen.add(cid); normalized.append({"check_id":cid,"status":status,"evidence_ref":ref})
    failures=[x["check_id"] for x in normalized if x["status"]=="FAIL"]
    unknown=[x["check_id"] for x in normalized if x["status"]=="UNKNOWN"]
    warnings=[x["check_id"] for x in normalized if x["status"]=="WARN"]
    if failures: state="MAINTENANCE_REQUIRED"
    elif unknown: state="HOLD"
    elif warnings: state="HUMAN_REVIEW_REQUIRED"
    else: state="DIAGNOSTICS_CLEAR_FOR_REVIEW"
    return {"state":state,"observed_at":observed_at,"service_due_at":service_due_at,
            "check_count":len(normalized),"failed_checks":failures,
            "unknown_checks":unknown,"warning_checks":warnings,
            "checks":normalized,"reasons":["aggregated_supplied_diagnostic_evidence_only"],
            **denied}
