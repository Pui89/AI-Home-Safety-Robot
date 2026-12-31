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

 def test_safety_and_observation_statuses_are_not_overclaimed(self):
  with REGISTER.open(encoding="utf-8-sig",newline="") as f:
   rows={r["function_id"]:r for r in csv.DictReader(f)}
  self.assertEqual(rows["MFR-079"]["software_status"],"PARTIAL_SOFTWARE_CONTRACT_TESTED")
  for fid in ("MFR-041","MFR-071","MFR-078","MFR-090"):
   self.assertEqual(rows[fid]["software_status"],"PARTIAL_SOFTWARE_CONTRACT_TESTED")
   self.assertTrue(rows[fid]["code_reference"])
   self.assertTrue(rows[fid]["test_reference"])
  self.assertEqual(rows["MFR-079"]["code_reference"],"src/pui89_home/safety_state_model.py")
  self.assertEqual(rows["MFR-079"]["test_reference"],"tests/test_safety_privacy_state_models.py")
  self.assertEqual(rows["MFR-034"]["software_status"],"PARTIAL_SOFTWARE_CONTRACT_TESTED")
  self.assertIn("src/pui89_home/local_observation_runtime.py",rows["MFR-034"]["code_reference"].split(";"))
  self.assertIn("src/pui89_home/review_events.py",rows["MFR-034"]["code_reference"].split(";"))
  self.assertIn("tests/test_ai_home_software_reference_layers.py",rows["MFR-034"]["test_reference"].split(";"))
  self.assertEqual(rows["MFR-037"]["software_status"],"PARTIAL_SOFTWARE_CONTRACT_TESTED")
  self.assertEqual(rows["MFR-038"]["software_status"],"PARTIAL_SOFTWARE_CONTRACT_TESTED")
  for fid in ("MFR-001","MFR-009","MFR-060"):
   self.assertEqual(rows[fid]["software_status"],"PARTIAL_SOFTWARE_CONTRACT_TESTED")
   self.assertTrue(rows[fid]["code_reference"])
   self.assertTrue(rows[fid]["test_reference"])
  for fid in ("MFR-051","MFR-052","MFR-053"):
   self.assertEqual(rows[fid]["software_status"],"PARTIAL_SOFTWARE_CONTRACT_TESTED")
   self.assertTrue(rows[fid]["code_reference"])
   self.assertTrue(rows[fid]["test_reference"])
  self.assertEqual(rows["MFR-066"]["software_status"],"PARTIAL_SOFTWARE_CONTRACT_TESTED")
  self.assertEqual(rows["MFR-067"]["software_status"],"PARTIAL_SOFTWARE_CONTRACT_TESTED")
  self.assertEqual(rows["MFR-043"]["software_status"],"PARTIAL_SOFTWARE_CONTRACT_TESTED")
  self.assertEqual(rows["MFR-012"]["software_status"],"PARTIAL_SOFTWARE_CONTRACT_TESTED")
  self.assertEqual(rows["MFR-025"]["software_status"],"PARTIAL_SOFTWARE_CONTRACT_TESTED")
  self.assertEqual(rows["MFR-028"]["software_status"],"PARTIAL_SOFTWARE_CONTRACT_TESTED")
  self.assertEqual(rows["MFR-069"]["software_status"],"PARTIAL_SOFTWARE_CONTRACT_TESTED")
  for fid in ("MFR-016","MFR-017"):
   self.assertEqual(rows[fid]["software_status"],"PARTIAL_SOFTWARE_CONTRACT_TESTED")
   code_refs = rows[fid]["code_reference"].split(";")
   test_refs = rows[fid]["test_reference"].split(";")
   self.assertIn("src/pui89_home/environmental_trend.py", code_refs)
   self.assertIn("src/pui89_home/environmental_snapshot.py", code_refs)
   self.assertIn("src/pui89_home/environmental_runtime_bridge.py", code_refs)
   self.assertIn("src/pui89_home/environmental_intelligence_pipeline.py", code_refs)
   self.assertIn("tests/test_environmental_intelligence_pipeline.py", test_refs)
   self.assertIn("tests/test_ai_home_environmental_trend.py", test_refs)
   self.assertIn("tests/test_ai_home_environmental_snapshot.py", test_refs)
   self.assertIn("tests/test_ai_home_environmental_runtime_bridge.py", test_refs)
  self.assertEqual(rows["MFR-018"]["software_status"],"PARTIAL_SOFTWARE_CONTRACT_TESTED")
  self.assertIn("src/pui89_home/local_observation_runtime.py",rows["MFR-018"]["code_reference"].split(";"))
  self.assertIn("src/pui89_home/persistent_event_assessment.py",rows["MFR-018"]["code_reference"].split(";"))
  self.assertIn("tests/test_ai_home_local_observation_runtime.py",rows["MFR-018"]["test_reference"].split(";"))
  self.assertIn("tests/test_ai_home_persistent_event_assessment.py",rows["MFR-018"]["test_reference"].split(";"))
  self.assertEqual(rows["MFR-093"]["software_status"],"SOFTWARE_CONTRACT_TESTED")
  self.assertEqual(rows["MFR-093"]["code_reference"],"src/pui89_home/local_access.py")
  self.assertEqual(rows["MFR-093"]["test_reference"],"tests/test_ai_home_local_access.py")
  self.assertEqual(rows["MFR-094"]["software_status"],"SOFTWARE_CONTRACT_TESTED")
  self.assertEqual(rows["MFR-094"]["code_reference"],"src/pui89_home/local_observation_runtime.py")
  self.assertEqual(rows["MFR-094"]["test_reference"],"tests/test_ai_home_local_observation_runtime.py")
  self.assertIn("Persistent SQLite metadata-only notification queue",rows["MFR-094"]["remaining_product_boundary"])
  self.assertIn("caller-reported",rows["MFR-094"]["remaining_product_boundary"])
  self.assertIn("no notification transport",rows["MFR-094"]["remaining_product_boundary"])

  self.assertEqual(rows["MFR-034"]["software_status"],"PARTIAL_SOFTWARE_CONTRACT_TESTED")
  self.assertEqual(rows["MFR-035"]["software_status"],"SOFTWARE_CONTRACT_TESTED")
  self.assertEqual(rows["MFR-036"]["software_status"],"SOFTWARE_CONTRACT_TESTED")
  self.assertEqual(rows["MFR-041"]["software_status"],"PARTIAL_SOFTWARE_CONTRACT_TESTED")
  self.assertIn("persistent SQLite review queue",rows["MFR-034"]["remaining_product_boundary"])
  self.assertIn("authenticated reviewer identity",rows["MFR-034"]["remaining_product_boundary"])
  self.assertIn("hash-chained audit history",rows["MFR-034"]["remaining_product_boundary"])
  self.assertIn("no secure element",rows["MFR-035"]["remaining_product_boundary"])
  self.assertEqual(rows["MFR-047"]["software_status"],"SOFTWARE_CONTRACT_TESTED")
  self.assertIn("hash-chain status",rows["MFR-047"]["remaining_product_boundary"])
  self.assertEqual(rows["MFR-035"]["code_reference"],"src/pui89_home/local_observation_runtime.py")
  self.assertEqual(rows["MFR-035"]["test_reference"],"tests/test_ai_home_local_observation_runtime.py")
  for fid in ("MFR-006","MFR-007","MFR-092","MFR-095"):
   self.assertEqual(rows[fid]["software_status"],"PARTIAL_SOFTWARE_CONTRACT_TESTED")
   self.assertEqual(rows[fid]["code_reference"],"src/pui89_home/safety_integrity_contracts.py")
   self.assertEqual(rows[fid]["test_reference"],"tests/test_ai_home_safety_integrity_contracts.py")
  self.assertEqual(rows["MFR-073"]["software_status"],"PARTIAL_SOFTWARE_CONTRACT_TESTED")
  self.assertEqual(rows["MFR-073"]["code_reference"],"src/pui89_home/safety_integrity_contracts.py")
  self.assertEqual(rows["MFR-073"]["test_reference"].split(";"),[
   "tests/test_ai_home_safety_integrity_contracts.py",
   "tests/test_ai_home_numeric_overflow_fail_closed.py",
  ])

if __name__=="__main__": unittest.main()
