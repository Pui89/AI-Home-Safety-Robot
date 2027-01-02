"""Fail-closed audit for all 95 software function traceability rows."""
import argparse,csv,json,re
from pathlib import Path
ALLOWED={"SOFTWARE_CONTRACT_TESTED","PARTIAL_SOFTWARE_CONTRACT_TESTED","ADAPTER_CONTRACT_ONLY","PROHIBITED_CAPABILITY_GUARD_TESTED","NOT_IMPLEMENTED"}
REQUIRED={"function_id","function_name_from_master","software_status","code_reference","test_reference","remaining_product_boundary","next_action"}
def master(path):
 out={}
 for n,line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(),1):
  if re.match(r"^\|\s*MFR-\d{3}\s*\|",line):
   c=[x.strip() for x in line.split("|")[1:-1]]
   if len(c)!=5 or c[0] in out: raise ValueError(f"Malformed/duplicate MFR row {n}")
   out[c[0]]=c[1]
 return out
def audit(master_path,register_path,root):
 source=master(master_path)
 with Path(register_path).open(newline="",encoding="utf-8-sig") as f:
  rd=csv.DictReader(f); h=rd.fieldnames or []
  if len(h)!=len(set(h)) or not REQUIRED.issubset(h): raise ValueError("Traceability headers invalid")
  rows=list(rd)
 ids=[r.get("function_id","").strip() for r in rows]; blockers=[]
 if len(source)!=95: blockers.append(f"master_count={len(source)} expected=95")
 if len(rows)!=95: blockers.append(f"trace_count={len(rows)} expected=95")
 if len(ids)!=len(set(ids)): blockers.append("duplicate_function_ids")
 for n,r in enumerate(rows,2):
  fid=r.get("function_id","").strip(); status=r.get("software_status","").strip()
  if fid not in source: blockers.append(f"row_{n}:unknown_id:{fid}"); continue
  if r.get("function_name_from_master","").strip()!=source[fid]: blockers.append(f"{fid}:name_mismatch")
  if status not in ALLOWED: blockers.append(f"{fid}:unsupported_status:{status}")
  if not r.get("remaining_product_boundary","").strip() or not r.get("next_action","").strip(): blockers.append(f"{fid}:boundary_or_next_action_missing")
  refs=[x.strip() for f in ("code_reference","test_reference") for x in r.get(f,"").split(";") if x.strip()]
  if status=="NOT_IMPLEMENTED" and refs: blockers.append(f"{fid}:unimplemented_has_refs")
  if status!="NOT_IMPLEMENTED" and (not r.get("code_reference","").strip() or not r.get("test_reference","").strip()): blockers.append(f"{fid}:claimed_contract_missing_refs")
  for ref in refs:
   if not (Path(root)/ref).is_file(): blockers.append(f"{fid}:missing_ref:{ref}")
 return {"status":"PASS_TRACEABILITY_STRUCTURE_ONLY" if not blockers else "HOLD","master_count":len(source),"traceability_count":len(rows),"covered_ids":len(set(ids)&set(source)),"status_counts":{s:sum(r.get("software_status")==s for r in rows) for s in sorted(ALLOWED)},"blocker_count":len(blockers),"blockers":blockers,"limitation":"Checks master ID/name, allowed software status, boundary/next-action fields and referenced file existence only; it does not verify symbol presence, execute referenced tests or prove complete product/hardware function."}
def main():
 p=argparse.ArgumentParser(); p.add_argument("--master",default="engineering/prototype-1/AI_HOME_PROTOTYPE_1_MASTER_FUNCTION_REGISTER_V1.0.md"); p.add_argument("--register",default="engineering/one-person-build/AI_HOME_SOFTWARE_FUNCTION_IMPLEMENTATION_TRACEABILITY.csv"); p.add_argument("--root",default="."); a=p.parse_args()
 try:r=audit(a.master,a.register,a.root)
 except (OSError,ValueError,csv.Error) as e: print(json.dumps({"status":"INPUT_ERROR","error":str(e)},indent=2)); return 3
 print(json.dumps(r,indent=2)); return 2 if r["blockers"] else 0
if __name__=="__main__": raise SystemExit(main())
