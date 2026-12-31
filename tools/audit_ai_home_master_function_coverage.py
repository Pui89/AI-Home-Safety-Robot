"""Fail-closed audit for all 95 AI HOME Prototype 1 master functions."""
import argparse, csv, json, re
from pathlib import Path
ID=re.compile(r"^MFR-\d{3}$")
REQ={"function_id","function_name","target_acceptance_from_master","dependency_or_safety_boundary","master_initial_disposition","implementation_status","deferral_status","deferral_reason","founder_approval_ref","test_procedure_ref","test_result","evidence_ref","open_blocker"}
def audit(master_path,coverage_path):
    master={}
    for n,line in enumerate(Path(master_path).read_text(encoding="utf-8").splitlines(),1):
        if re.match(r"^\|\s*MFR-\d{3}\s*\|",line):
            c=[x.strip() for x in line.split("|")[1:-1]]
            if len(c)!=5 or c[0] in master: raise ValueError(f"Malformed/duplicate master row {n}")
            master[c[0]]=tuple(c[1:])
    with Path(coverage_path).open(newline="",encoding="utf-8-sig") as f:
        rd=csv.DictReader(f); heads=rd.fieldnames or []
        if len(heads)!=len(set(heads)) or any(not x or x!=x.strip() for x in heads): raise ValueError("Malformed coverage headers")
        miss=sorted(REQ-set(heads))
        if miss: raise ValueError("Missing coverage columns: "+", ".join(miss))
        rows=list(rd)
    problems=[]; ids=[r.get("function_id","").strip() for r in rows]
    if len(master)!=95: problems.append(f"Expected 95 master functions, found {len(master)}")
    if len(rows)!=len(master): problems.append(f"Coverage count {len(rows)} != master count {len(master)}")
    if len(ids)!=len(set(ids)): problems.append("Duplicate coverage IDs")
    for n,r in enumerate(rows,2):
        fid=r.get("function_id","").strip()
        if not ID.fullmatch(fid) or fid not in master:
            problems.append(f"Row {n}: invalid or unknown function ID {fid!r}"); continue
        if tuple(r.get(k,"").strip() for k in ("function_name","target_acceptance_from_master","dependency_or_safety_boundary","master_initial_disposition"))!=master[fid]:
            problems.append(f"{fid}: source fields differ from master")
        st=r.get("implementation_status","").strip(); df=r.get("deferral_status","").strip(); tr=r.get("test_result","").strip()
        if st not in {"NOT_VERIFIED","IMPLEMENTED","DEFERRED","CONDITIONAL"}: problems.append(f"{fid}: invalid implementation status")
        if df not in {"NOT_DECIDED","NOT_DEFERRED","DEFERRED"}: problems.append(f"{fid}: invalid deferral status")
        if tr not in {"NOT_RUN","PASS","FAIL","PARTIAL"}: problems.append(f"{fid}: invalid test result")
        if st=="IMPLEMENTED" and (not r.get("test_procedure_ref","").strip() or tr!="PASS" or not r.get("evidence_ref","").strip()): problems.append(f"{fid}: IMPLEMENTED requires test procedure, PASS and evidence")
        if tr=="PASS" and (not r.get("test_procedure_ref","").strip() or not r.get("evidence_ref","").strip()): problems.append(f"{fid}: PASS requires test procedure and evidence")
        if st=="DEFERRED":
            if df!="DEFERRED" or not r.get("deferral_reason","").strip() or not r.get("founder_approval_ref","").strip(): problems.append(f"{fid}: deferral requires reason and Founder approval")
        elif df=="DEFERRED": problems.append(f"{fid}: deferral status mismatch")
        if st!="IMPLEMENTED" and not r.get("open_blocker","").strip(): problems.append(f"{fid}: open blocker missing")
    deferred=sum(r.get("deferral_status","").strip()=="DEFERRED" for r in rows)
    if deferred>3: problems.append(f"Deferred functions exceed limit: {deferred} > 3")
    return {"status":"PASS_TRACEABILITY_STRUCTURE_ONLY" if not problems else "HOLD","master_count":len(master),"coverage_count":len(rows),"covered_count":len(set(ids)&set(master)),"deferred_count":deferred,"implemented_count":sum(r.get("implementation_status")=="IMPLEMENTED" for r in rows),"test_pass_count":sum(r.get("test_result")=="PASS" for r in rows),"blocker_count":len(problems),"blockers":problems,"limitation":"Structural traceability only; no tests are executed, evidence authenticated, or physical gates closed."}
def main():
    p=argparse.ArgumentParser(); p.add_argument("--master",default="engineering/prototype-1/AI_HOME_PROTOTYPE_1_MASTER_FUNCTION_REGISTER_V1.0.md"); p.add_argument("--coverage",default="engineering/one-person-build/AI_HOME_MASTER_95_FUNCTION_COVERAGE_REGISTER.csv"); a=p.parse_args()
    try: result=audit(a.master,a.coverage)
    except (OSError,ValueError,csv.Error) as e: print(json.dumps({"status":"INPUT_ERROR","error":str(e)},indent=2)); return 3
    print(json.dumps(result,indent=2)); return 2 if result["blockers"] else 0
if __name__=="__main__": raise SystemExit(main())
