import unittest
from pui89_home.maintenance_diagnostics import evaluate_maintenance_snapshot
NOW="2026-12-31T12:00:00+07:00"; DUE="2027-01-31T12:00:00+07:00"
def check(cid="power",status="PASS",ref="evidence://check/1"):
 return {"check_id":cid,"status":status,"evidence_ref":ref}
class MaintenanceDiagnosticsTests(unittest.TestCase):
 def test_all_pass_is_review_clear_not_service_certification(self):
  r=evaluate_maintenance_snapshot([check(),check("storage")],observed_at=NOW,service_due_at=DUE)
  self.assertEqual(r["state"],"DIAGNOSTICS_CLEAR_FOR_REVIEW"); self.assertFalse(r["maintenance_execution_authority"])
 def test_failure_requires_maintenance(self):
  r=evaluate_maintenance_snapshot([check(status="FAIL")],observed_at=NOW,service_due_at=DUE)
  self.assertEqual(r["state"],"MAINTENANCE_REQUIRED")
 def test_unknown_state_holds(self):
  self.assertEqual(evaluate_maintenance_snapshot([check(status="UNKNOWN")],observed_at=NOW,service_due_at=DUE)["state"],"HOLD")
 def test_warning_requires_human_review(self):
  self.assertEqual(evaluate_maintenance_snapshot([check(status="WARN")],observed_at=NOW,service_due_at=DUE)["state"],"HUMAN_REVIEW_REQUIRED")
 def test_missing_evidence_holds(self):
  self.assertEqual(evaluate_maintenance_snapshot([check(ref=" ")],observed_at=NOW,service_due_at=DUE)["state"],"HOLD")
 def test_duplicate_check_id_holds(self):
  self.assertEqual(evaluate_maintenance_snapshot([check(),check()],observed_at=NOW,service_due_at=DUE)["state"],"HOLD")
 def test_missing_check_list_holds(self):
  self.assertEqual(evaluate_maintenance_snapshot([],observed_at=NOW,service_due_at=DUE)["state"],"HOLD")
 def test_invalid_or_naive_schedule_holds(self):
  self.assertEqual(evaluate_maintenance_snapshot([check()],observed_at="2026-12-31T12:00:00",service_due_at=DUE)["state"],"HOLD")
 def test_expired_service_schedule_holds(self):
  self.assertEqual(evaluate_maintenance_snapshot([check()],observed_at=NOW,service_due_at="2026-12-30T00:00:00+00:00")["state"],"HOLD")
 def test_no_maintenance_or_actuation_authority(self):
  r=evaluate_maintenance_snapshot([check()],observed_at=NOW,service_due_at=DUE)
  self.assertFalse(r["maintenance_execution_authority"]); self.assertFalse(r["actuation_authority"])
if __name__=="__main__": unittest.main()
