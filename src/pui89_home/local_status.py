"""Offline status-snapshot contract for a future local AI HOME interface."""
from __future__ import annotations
from datetime import datetime

_REQUIRED={"safety","power","sensors","privacy","storage"}
_ALLOWED={"OK","NOTICE","FAULT","UNKNOWN"}
_RANK={"OK":0,"NOTICE":1,"UNKNOWN":2,"FAULT":3}

def _time(value):
    if not isinstance(value,str) or not value: return None
    try: d=datetime.fromisoformat(value.replace("Z","+00:00"))
    except ValueError: return None
    return d if d.tzinfo is not None and d.utcoffset() is not None else None

def build_local_status_snapshot(subsystems, *, observed_at):
    """Build a deterministic, local-only status payload; no UI or network."""
    now=_time(observed_at)
    if now is None or not isinstance(subsystems,dict) or set(subsystems)!=_REQUIRED:
        return {"state":"HOLD","reasons":["status_snapshot_schema_or_time_invalid"],"network_authority":False}
    normalized={}
    for name,item in subsystems.items():
        if not isinstance(item,dict) or set(item)!={"state","updated_at","evidence_ref"}:
            return {"state":"HOLD","reasons":[f"{name}_status_schema_invalid"],"network_authority":False}
        state=item["state"]; updated=_time(item["updated_at"]); ref=item["evidence_ref"]
        if state not in _ALLOWED or updated is None or updated>now or not isinstance(ref,str) or not ref.strip():
            return {"state":"HOLD","reasons":[f"{name}_status_value_invalid"],"network_authority":False}
        normalized[name]={"state":state,"updated_at":item["updated_at"],"evidence_ref":ref}
    overall=max((v["state"] for v in normalized.values()),key=lambda x:_RANK[x])
    return {"state":overall,"observed_at":observed_at,"subsystems":normalized,
            "reasons":["local_status_aggregation_only_not_a_diagnostic_or_safety_certification"],
            "network_authority":False}
