#!/usr/bin/env python3
"""Fail-closed completeness audit for the AI HOME integrated engineering gate matrix."""
from __future__ import annotations
import argparse, csv, json
from pathlib import Path

REQUIRED = {"gate_id","workstream","required_evidence","verification_method","acceptance_rule","status","evidence_ref","release_effect"}
PASS = {"PASS","CLOSED","APPROVED"}
BLOCKING = {"HOLD","NOT_RUN","NOT_VERIFIED","FAIL",""}
def audit(path: Path):
    with path.open(newline="", encoding="utf-8-sig") as f:
        reader=csv.DictReader(f)
        headers=reader.fieldnames or []
        missing=sorted(REQUIRED-set(headers))
        if missing: raise ValueError("Missing columns: "+", ".join(missing))
        rows=list(reader)
    if not rows: raise ValueError("Gate matrix is empty")
    ids=set(); blockers=[]
    for n,row in enumerate(rows,2):
        gid=(row.get("gate_id") or "").strip()
        if not gid or gid in ids: blockers.append(f"row {n}: missing/duplicate gate_id")
        ids.add(gid)
        for field in ("workstream","required_evidence","verification_method","acceptance_rule","release_effect"):
            if not (row.get(field) or "").strip(): blockers.append(f"{gid}: {field} missing")
        status=(row.get("status") or "").strip().upper()
        evidence=(row.get("evidence_ref") or "").strip()
        if status not in PASS: blockers.append(f"{gid}: status={status or 'EMPTY'}")
        if status in PASS and not evidence: blockers.append(f"{gid}: PASS requires evidence_ref")
        if evidence.upper() in {"TBD","UNKNOWN","N/A","NONE"}: blockers.append(f"{gid}: evidence_ref is a placeholder")
    return {"status":"HOLD" if blockers else "PASS_MATRIX_ONLY","gate_count":len(rows),
            "closed_gate_count":sum((r.get("status") or "").strip().upper() in PASS for r in rows),
            "blocker_count":len(blockers),"blockers":blockers,
            "limitation":"This audit checks register completeness only; it does not execute CAD, FEA, electrical, supplier, safety or physical tests."}
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--matrix",type=Path,default=Path(__file__).with_name("AI_HOME_INTEGRATED_RELEASE_GATE_MATRIX.csv"))
    a=p.parse_args()
    try: result=audit(a.matrix)
    except (OSError,UnicodeError,csv.Error,ValueError) as e:
        print(json.dumps({"status":"INPUT_ERROR","error":str(e)},indent=2)); return 3
    print(json.dumps(result,indent=2))
    return 2 if result["blockers"] else 0
if __name__=="__main__": raise SystemExit(main())
