import csv, tempfile, unittest
from pathlib import Path
from tools.audit_ai_home_master_function_coverage import audit
ROOT=Path(__file__).resolve().parents[1]
MASTER=ROOT/"engineering/prototype-1/AI_HOME_PROTOTYPE_1_MASTER_FUNCTION_REGISTER_V1.0.md"
COVER=ROOT/"engineering/one-person-build/AI_HOME_MASTER_95_FUNCTION_COVERAGE_REGISTER.csv"
class MasterCoverageTests(unittest.TestCase):
 def _copy(self,tmp,mutate):
  with COVER.open(encoding="utf-8-sig",newline="") as f: rows=list(csv.DictReader(f))
  mutate(rows); p=Path(tmp)/"x.csv"
  with p.open("w",newline="") as f:
   w=csv.DictWriter(f,fieldnames=rows[0]); w.writeheader(); w.writerows(rows)
  return p
 def test_all_95_functions_match_master_and_remain_unverified(self):
  r=audit(MASTER,COVER)
  self.assertEqual((r["status"],r["master_count"],r["coverage_count"],r["covered_count"]),("PASS_TRACEABILITY_STRUCTURE_ONLY",95,95,95))
  self.assertEqual((r["deferred_count"],r["implemented_count"],r["test_pass_count"],r["blocker_count"]),(0,0,0,0))
 def test_master_drift_blocks(self):
  with tempfile.TemporaryDirectory() as d:
   p=self._copy(d,lambda rows:rows[0].update(function_name="Invented"))
   self.assertEqual(audit(MASTER,p)["status"],"HOLD")
 def test_implemented_requires_test_and_evidence(self):
  with tempfile.TemporaryDirectory() as d:
   p=self._copy(d,lambda rows:rows[0].update(implementation_status="IMPLEMENTED"))
   self.assertEqual(audit(MASTER,p)["status"],"HOLD")
 def test_more_than_three_deferrals_blocks(self):
  def change(rows):
   for r in rows[:4]: r.update(implementation_status="DEFERRED",deferral_status="DEFERRED",deferral_reason="evidence-backed infeasibility",founder_approval_ref="FOUNDER-TEST")
  with tempfile.TemporaryDirectory() as d:
   p=self._copy(d,change); self.assertEqual(audit(MASTER,p)["status"],"HOLD")
if __name__=="__main__": unittest.main()
