import unittest
from pui89_home.local_status import build_local_status_snapshot
NOW="2026-12-31T12:00:00+07:00"
def subsystems(state="OK"):
 return {k:{"state":state,"updated_at":NOW,"evidence_ref":"evidence://"+k} for k in ("safety","power","sensors","privacy","storage")}
class LocalStatusTests(unittest.TestCase):
 def test_all_healthy_snapshot(self):
  r=build_local_status_snapshot(subsystems(),observed_at=NOW); self.assertEqual(r["state"],"OK"); self.assertFalse(r["network_authority"])
 def test_fault_has_highest_priority(self):
  s=subsystems(); s["safety"]["state"]="FAULT"; self.assertEqual(build_local_status_snapshot(s,observed_at=NOW)["state"],"FAULT")
 def test_unknown_is_not_reported_healthy(self):
  s=subsystems(); s["sensors"]["state"]="UNKNOWN"; self.assertEqual(build_local_status_snapshot(s,observed_at=NOW)["state"],"UNKNOWN")
 def test_notice_is_propagated(self):
  s=subsystems(); s["power"]["state"]="NOTICE"; self.assertEqual(build_local_status_snapshot(s,observed_at=NOW)["state"],"NOTICE")
 def test_missing_subsystem_holds(self):
  s=subsystems(); del s["privacy"]; self.assertEqual(build_local_status_snapshot(s,observed_at=NOW)["state"],"HOLD")
 def test_missing_evidence_holds(self):
  s=subsystems(); s["storage"]["evidence_ref"]=" "; self.assertEqual(build_local_status_snapshot(s,observed_at=NOW)["state"],"HOLD")
 def test_future_or_naive_timestamp_holds(self):
  s=subsystems(); s["power"]["updated_at"]="2027-01-01T00:00:00+07:00"; self.assertEqual(build_local_status_snapshot(s,observed_at=NOW)["state"],"HOLD")
 def test_invalid_state_holds(self):
  s=subsystems(); s["privacy"]["state"]="SAFE"; self.assertEqual(build_local_status_snapshot(s,observed_at=NOW)["state"],"HOLD")
if __name__=="__main__": unittest.main()
