import tempfile,unittest,csv
from pathlib import Path
from tools.audit_ai_home_software_function_traceability import audit
ROOT=Path(__file__).resolve().parents[1]
MASTER=ROOT/"engineering/prototype-1/AI_HOME_PROTOTYPE_1_MASTER_FUNCTION_REGISTER_V1.0.md"
REGISTER=ROOT/"engineering/one-person-build/AI_HOME_SOFTWARE_FUNCTION_IMPLEMENTATION_TRACEABILITY.csv"
class SoftwareTraceTests(unittest.TestCase):
 def mutate(self,d,fn):
  with REGISTER.open(encoding="utf-8-sig",newline="") as f: rows=list(csv.DictReader(f))
  fn(rows); p=Path(d)/"x.csv"
  with p.open("w",newline="") as f:
   w=csv.DictWriter(f,fieldnames=rows[0]); w.writeheader(); w.writerows(rows)
  return p
 def test_all_95_ids_match_and_references_exist(self):
  r=audit(MASTER,REGISTER,ROOT); self.assertEqual((r["status"],r["master_count"],r["traceability_count"],r["covered_ids"]),("PASS_TRACEABILITY_STRUCTURE_ONLY",95,95,95))
 def test_name_drift_holds(self):
  with tempfile.TemporaryDirectory() as d:
   p=self.mutate(d,lambda rows:rows[0].update(function_name_from_master="wrong")); self.assertEqual(audit(MASTER,p,ROOT)["status"],"HOLD")
 def test_missing_file_reference_holds(self):
  with tempfile.TemporaryDirectory() as d:
   p=self.mutate(d,lambda rows:rows[0].update(code_reference="missing.py")); self.assertEqual(audit(MASTER,p,ROOT)["status"],"HOLD")
 def test_unsupported_implemented_status_holds(self):
  with tempfile.TemporaryDirectory() as d:
   p=self.mutate(d,lambda rows:rows[0].update(software_status="IMPLEMENTED")); self.assertEqual(audit(MASTER,p,ROOT)["status"],"HOLD")
 def test_duplicate_id_holds(self):
  def f(rows): rows[1]["function_id"]=rows[0]["function_id"]
  with tempfile.TemporaryDirectory() as d:
   p=self.mutate(d,f); self.assertEqual(audit(MASTER,p,ROOT)["status"],"HOLD")
if __name__=="__main__": unittest.main()
