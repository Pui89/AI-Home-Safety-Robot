import unittest
from pui89_home.local_observation_runtime import (
 Observation,EventRule,LocalEventLedger,assess_observation,evaluate_sensor_health,
 compare_independent_observations,evaluate_event_rule,calculate_floor_coverage,
 transition_notification,
)
NOW="2026-12-31T12:00:00+07:00"
def obs(**kw):
 d=dict(observation_id="OBS-1",source_id="S1",metric="temperature",value=25.,unit="degC",timestamp=NOW,zone_id="F1",quality=.95,sensor_state="HEALTHY",calibration_state="CURRENT",provenance_ref="sha256:synthetic",independence_group="A"); d.update(kw); return Observation(**d)
class LocalRuntimeTests(unittest.TestCase):
 def test_fresh_observation_valid(self): self.assertEqual(assess_observation(obs(),now=NOW,max_age_seconds=5).state,"VALID")
 def test_stale_observation_uncertain(self): self.assertEqual(assess_observation(obs(timestamp="2026-12-31T11:00:00+07:00"),now=NOW,max_age_seconds=5).state,"UNCERTAIN")
 def test_naive_time_invalid(self): self.assertEqual(assess_observation(obs(timestamp="2026-12-31T12:00:00"),now=NOW,max_age_seconds=5).state,"INVALID")
 def test_future_time_invalid(self): self.assertEqual(assess_observation(obs(timestamp="2027-01-01T00:00:00+07:00"),now=NOW,max_age_seconds=5).state,"INVALID")
 def test_boolean_value_invalid(self): self.assertEqual(assess_observation(obs(value=True),now=NOW,max_age_seconds=5).state,"INVALID")
 def test_calibration_unknown_uncertain(self): self.assertEqual(assess_observation(obs(calibration_state="UNKNOWN"),now=NOW,max_age_seconds=5).state,"UNCERTAIN")
 def test_low_quality_uncertain(self): self.assertIn("quality_below_minimum",assess_observation(obs(quality=.1),now=NOW,max_age_seconds=5).reasons)
 def test_disconnected_sensor(self): self.assertEqual(evaluate_sensor_health("S1",connected=False,self_test_ok=True,last_seen=NOW,now=NOW,max_age_seconds=5,calibration_due_at=NOW).state,"DISCONNECTED")
 def test_failed_self_test(self): self.assertEqual(evaluate_sensor_health("S1",connected=True,self_test_ok=False,last_seen=NOW,now=NOW,max_age_seconds=5,calibration_due_at=NOW).state,"FAULT")
 def test_stale_sensor(self): self.assertEqual(evaluate_sensor_health("S1",connected=True,self_test_ok=True,last_seen="2026-12-31T11:00:00+07:00",now=NOW,max_age_seconds=5,calibration_due_at=NOW).state,"STALE")
 def test_calibration_unknown(self): self.assertEqual(evaluate_sensor_health("S1",connected=True,self_test_ok=True,last_seen=NOW,now=NOW,max_age_seconds=5,calibration_due_at=None).state,"CALIBRATION_UNKNOWN")
 def test_calibration_overdue(self): self.assertEqual(evaluate_sensor_health("S1",connected=True,self_test_ok=True,last_seen=NOW,now=NOW,max_age_seconds=5,calibration_due_at="2026-12-30T00:00:00+07:00").state,"CALIBRATION_OVERDUE")
 def test_independent_sensor_disagreement(self):
  r=compare_independent_observations(obs(),obs(source_id="S2",value=30,independence_group="B"),now=NOW,max_age_seconds=5,max_skew_seconds=2,tolerance=1); self.assertEqual(r.state,"DISAGREEMENT")
 def test_correlated_sources_not_independent(self):
  r=compare_independent_observations(obs(),obs(source_id="S2"),now=NOW,max_age_seconds=5,max_skew_seconds=2,tolerance=1); self.assertEqual(r.state,"INSUFFICIENT_INDEPENDENCE")
 def test_rule_event_has_provenance_and_scope(self):
  r=evaluate_event_rule(obs(),EventRule("TEMP","temperature","degC","F1",None,24,"NOTICE","Configured notice"),now=NOW,max_age_seconds=5)
  self.assertEqual(r["state"],"EVENT"); self.assertEqual(r["event"]["evidence_ref"],"sha256:synthetic"); self.assertIn("NOT_DIAGNOSIS",r["event"]["assessment_scope"])
 def test_stale_event_rule_uncertain(self):
  r=evaluate_event_rule(obs(timestamp="2026-12-31T11:00:00+07:00"),EventRule("TEMP","temperature","degC","F1",None,24,"NOTICE","Notice"),now=NOW,max_age_seconds=5); self.assertEqual(r["state"],"UNCERTAIN")
 def test_in_range_is_not_safe(self):
  r=evaluate_event_rule(obs(),EventRule("TEMP","temperature","degC","F1",None,30,"NOTICE","Notice"),now=NOW,max_age_seconds=5); self.assertEqual(r["state"],"WITHIN_CONFIGURED_RANGE_NOT_SAFE")
 def test_ledger_ack_and_audit(self):
  db=LocalEventLedger(); db.add({"event_id":"E1","created_at":NOW,"zone_id":"F1","metric":"temperature","severity":"NOTICE"})
  db.transition("E1","ACKNOWLEDGED",at=NOW); self.assertEqual(db.list_events()[0]["status"],"ACKNOWLEDGED")
  self.assertEqual([x["action"] for x in db.audit_history()],["CREATED","ACKNOWLEDGED"])
  with self.assertRaises(ValueError): db.transition("E1","DISMISSED",at=NOW)
  db.close()
 def test_ledger_rejects_raw_media_and_secrets(self):
  db=LocalEventLedger()
  for k in ("frame","audio","password","token"):
   with self.subTest(k=k),self.assertRaises(ValueError): db.add({"event_id":k,"created_at":NOW,"zone_id":"F1","metric":"x","severity":"INFO",k:"x"})
  db.close()
 def test_export_and_delete(self):
  db=LocalEventLedger(); db.add({"event_id":"E1","created_at":NOW,"zone_id":"F1","metric":"x","severity":"INFO"})
  self.assertIn("E1",db.export_json()); self.assertEqual(db.delete_all_events(at=NOW),1); self.assertEqual(db.list_events(),[])
  self.assertEqual(db.audit_history()[-1]["action"],"DATA_DELETION"); db.close()
 def test_floor_coverage_ceil_each_floor(self):
  r=calculate_floor_coverage([{"floor_id":"F1","accessible_area_m2":100,"accessible":True},{"floor_id":"F2","accessible_area_m2":300,"accessible":True}])
  self.assertEqual([x["required_robots"] for x in r["floors"]],[1,2]); self.assertEqual(r["required_robots"],3)
 def test_inaccessible_floor_not_covered(self):
  self.assertEqual(calculate_floor_coverage([{"floor_id":"F1","accessible_area_m2":100,"accessible":False}])["floors"][0]["coverage_state"],"NOT_IN_SCOPE")
 def test_duplicate_floor_id_rejected(self):
  f={"floor_id":"F1","accessible_area_m2":100,"accessible":True}
  with self.assertRaises(ValueError): calculate_floor_coverage([f,f])
 def test_notification_requires_local_event(self): self.assertEqual(transition_notification("N1","QUEUED","SENT",local_event_recorded=False)["state"],"HOLD")
 def test_notification_order_enforced(self):
  self.assertEqual(transition_notification("N1","QUEUED","SENT",local_event_recorded=True)["state"],"SENT")
  self.assertEqual(transition_notification("N1","DELIVERED","SENT",local_event_recorded=True)["state"],"HOLD")

 def test_quality_out_of_range_invalid(self):
  self.assertEqual(assess_observation(obs(quality=1.01),now=NOW,max_age_seconds=5).state,"INVALID")
  self.assertEqual(assess_observation(obs(quality=-0.01),now=NOW,max_age_seconds=5).state,"INVALID")
 def test_ledger_rejects_nested_unknown_fields(self):
  db=LocalEventLedger()
  with self.assertRaises(ValueError):
   db.add({"event_id":"E2","created_at":NOW,"zone_id":"F1","metric":"x","severity":"INFO","metadata":{"password":"secret"}})
  db.close()
 def test_ledger_rejects_nested_objects_in_reason_codes(self):
  db=LocalEventLedger()
  with self.assertRaises(ValueError):
   db.add({"event_id":"E3","created_at":NOW,"zone_id":"F1","metric":"x","severity":"INFO","reason_codes":[{"token":"secret"}]})
  db.close()
 def test_ledger_rejects_unsupported_severity(self):
  db=LocalEventLedger()
  with self.assertRaises(ValueError):
   db.add({"event_id":"E4","created_at":NOW,"zone_id":"F1","metric":"x","severity":"CRITICAL"})
  db.close()
 def test_ledger_rejects_nonfinite_value(self):
  db=LocalEventLedger()
  with self.assertRaises(ValueError):
   db.add({"event_id":"E5","created_at":NOW,"zone_id":"F1","metric":"x","severity":"INFO","value":float("nan")})
  db.close()

if __name__=="__main__": unittest.main()
