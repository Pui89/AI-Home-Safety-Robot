import os, tempfile, unittest
from pui89_home.local_observation_runtime import (
 Observation,EventRule,LocalEventLedger,assess_observation,evaluate_sensor_health,
 compare_independent_observations,evaluate_event_rule,
 transition_notification,evaluate_startup_gate,evaluate_shutdown_state,
 evaluate_watchdog_heartbeat,evaluate_motion_request,evaluate_dock_approach,
 evaluate_unexpected_motion,evaluate_human_review_recommendation,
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
 def test_blank_or_normalized_duplicate_independence_identity_holds(self):
  for other in (obs(source_id="S2",independence_group=" "), obs(source_id=" S1 ",independence_group="B"), obs(source_id="S2",independence_group=" a ")):
   r=compare_independent_observations(obs(),other,now=NOW,max_age_seconds=5,max_skew_seconds=2,tolerance=1)
   self.assertEqual(r.state,"INSUFFICIENT_INDEPENDENCE")
 def test_non_finite_sensor_difference_holds(self):
  r=compare_independent_observations(obs(value=1e308),obs(source_id="S2",value=-1e308,independence_group="B"),now=NOW,max_age_seconds=5,max_skew_seconds=2,tolerance=1)
  self.assertEqual(r.state,"HOLD")
  self.assertIn("sensor_difference_not_finite",r.reasons)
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
 def test_export_bundle_contains_events_audit_and_integrity(self):
  db=LocalEventLedger()
  db.add({"event_id":"E1","created_at":NOW,"zone_id":"F1","metric":"temperature","severity":"NOTICE"})
  bundle=__import__("json").loads(db.export_bundle_json())
  self.assertEqual(bundle["schema_version"],1)
  self.assertEqual(bundle["audit_chain"]["state"],"VALID")
  self.assertEqual(bundle["events"][0]["event_id"],"E1")
  self.assertEqual(bundle["audit_history"][0]["action"],"CREATED")
  self.assertIn("no_raw_media",bundle["export_scope"])
  db.close()

 def test_export_bundle_refuses_tampered_audit(self):
  db=LocalEventLedger()
  db.add({"event_id":"E1","created_at":NOW,"zone_id":"F1","metric":"temperature","severity":"NOTICE"})
  db.db.execute("UPDATE audit SET detail='tampered' WHERE seq=1")
  db.db.commit()
  with self.assertRaisesRegex(ValueError,"audit_chain_invalid_export_refused"):
   db.export_bundle_json()
  db.close()

 def test_persistent_review_queue_prioritises_warning_without_media(self):
  db=LocalEventLedger()
  db.add({"event_id":"E1","created_at":NOW,"zone_id":"F1","metric":"temperature","severity":"INFO"})
  db.add({"event_id":"E2","created_at":NOW,"zone_id":"F1","metric":"water","severity":"WARNING"})
  queue=db.review_queue()
  self.assertEqual([x["event_id"] for x in queue],["E2","E1"])
  self.assertNotIn("payload",queue[0])
  self.assertEqual(db.verify_audit_chain()["state"],"VALID")
  db.close()

 def test_human_review_persists_reviewer_note_and_chain(self):
  db=LocalEventLedger()
  db.add({"event_id":"E1","created_at":NOW,"zone_id":"F1","metric":"temperature","severity":"NOTICE"})
  db.review("E1","ACKNOWLEDGED",reviewer="local-owner",note="Inspected locally",at=NOW)
  self.assertEqual(db.list_events()[0]["status"],"ACKNOWLEDGED")
  audit=db.audit_history()[-1]
  detail=__import__("json").loads(audit["detail"])
  self.assertEqual(detail,{"note":"Inspected locally","reviewer":"local-owner"})
  self.assertEqual(db.verify_audit_chain()["state"],"VALID")
  db.close()

 def test_human_review_requires_reviewer_and_note_and_open_state(self):
  db=LocalEventLedger()
  db.add({"event_id":"E1","created_at":NOW,"zone_id":"F1","metric":"temperature","severity":"NOTICE"})
  with self.assertRaisesRegex(ValueError,"reviewer_required"):
   db.review("E1","ACKNOWLEDGED",reviewer="",note="checked",at=NOW)
  db.review("E1","DISMISSED",reviewer="owner",note="not relevant",at=NOW)
  with self.assertRaisesRegex(ValueError,"only_OPEN_events_can_be_reviewed"):
   db.review("E1","ACKNOWLEDGED",reviewer="owner",note="again",at=NOW)
  db.close()

 def test_audit_hash_chain_valid_after_create_and_transition(self):
  db=LocalEventLedger()
  db.add({"event_id":"E1","created_at":NOW,"zone_id":"F1","metric":"temperature","severity":"NOTICE"})
  db.transition("E1","ACKNOWLEDGED",at=NOW)
  result=db.verify_audit_chain()
  self.assertEqual(result["state"],"VALID")
  self.assertEqual(result["verified_records"],2)
  db.close()

 def test_audit_hash_chain_detects_record_tampering(self):
  db=LocalEventLedger()
  db.add({"event_id":"E1","created_at":NOW,"zone_id":"F1","metric":"temperature","severity":"NOTICE"})
  db.db.execute("UPDATE audit SET detail='rewritten' WHERE seq=1")
  db.db.commit()
  result=db.verify_audit_chain()
  self.assertEqual(result["state"],"INVALID")
  self.assertEqual(result["failed_sequence"],1)
  self.assertEqual(result["reason"],"record_hash_mismatch")
  db.close()

 def test_audit_hash_chain_detects_link_tampering(self):
  db=LocalEventLedger()
  db.add({"event_id":"E1","created_at":NOW,"zone_id":"F1","metric":"temperature","severity":"NOTICE"})
  db.add({"event_id":"E2","created_at":NOW,"zone_id":"F1","metric":"temperature","severity":"NOTICE"})
  db.db.execute("UPDATE audit SET previous_hash=? WHERE seq=2",("f"*64,))
  db.db.commit()
  self.assertEqual(db.verify_audit_chain()["state"],"INVALID")
  db.close()

 def test_audit_hash_chain_survives_database_reopen(self):
  fd,path=tempfile.mkstemp()
  os.close(fd)
  try:
   db=LocalEventLedger(path)
   db.add({"event_id":"E1","created_at":NOW,"zone_id":"F1","metric":"temperature","severity":"NOTICE"})
   db.close()
   reopened=LocalEventLedger(path)
   self.assertEqual(reopened.verify_audit_chain()["state"],"VALID")
   self.assertEqual(reopened.list_events()[0]["event_id"],"E1")
   reopened.close()
  finally:
   os.remove(path)

 def test_deletion_refuses_to_reseal_tampered_audit(self):
  db=LocalEventLedger()
  db.add({"event_id":"E1","created_at":NOW,"zone_id":"F1","metric":"temperature","severity":"NOTICE"})
  db.db.execute("UPDATE audit SET detail='tampered' WHERE seq=1")
  db.db.commit()
  with self.assertRaisesRegex(ValueError,"audit_chain_invalid_deletion_refused"):
   db.delete_all_events(at=NOW)
  self.assertEqual(len(db.list_events()),1)
  db.close()

 def test_ledger_rejects_raw_media_and_secrets(self):
  db=LocalEventLedger()
  for k in ("frame","audio","password","token"):
   with self.subTest(k=k),self.assertRaises(ValueError): db.add({"event_id":k,"created_at":NOW,"zone_id":"F1","metric":"x","severity":"INFO",k:"x"})
  db.close()
 def test_export_and_delete(self):
  db=LocalEventLedger(); db.add({"event_id":"E1","created_at":NOW,"zone_id":"F1","metric":"x","severity":"INFO"})
  self.assertIn("E1",db.export_json()); self.assertEqual(db.delete_all_events(at=NOW),1); self.assertEqual(db.list_events(),[])
  self.assertEqual(db.audit_history()[-1]["action"],"DATA_DELETION"); self.assertTrue(all(x["event_id"] is None for x in db.audit_history())); self.assertEqual(db.verify_audit_chain()["state"],"VALID"); db.close()
 def test_persistent_notification_queue_and_delivery_state_audit(self):
  fd,path=tempfile.mkstemp()
  os.close(fd)
  try:
   db=LocalEventLedger(path)
   db.add({"event_id":"E1","created_at":NOW,"zone_id":"F1","metric":"water","severity":"WARNING"})
   db.enqueue_notification("N1","E1","LOCAL_REVIEW",at=NOW)
   self.assertEqual(db.notification_queue()[0]["state"],"QUEUED")
   db.mark_notification_attempt("N1",at=NOW)
   self.assertEqual(db.notification_queue()[0]["attempt_count"],1)
   db.report_notification_result("N1","DELIVERED",at=NOW,transport_ref="local-adapter-receipt-1")
   self.assertEqual(db.notification_queue(),[])
   terminal=db.notification_queue(include_terminal=True)[0]
   self.assertEqual(terminal["state"],"DELIVERED")
   self.assertEqual(terminal["transport_ref"],"local-adapter-receipt-1")
   self.assertEqual(db.notification_status_counts(),{"DELIVERED":1})
   self.assertEqual(db.verify_audit_chain()["state"],"VALID")
   db.close()
   reopened=LocalEventLedger(path)
   self.assertEqual(reopened.notification_queue(include_terminal=True)[0]["state"],"DELIVERED")
   self.assertEqual(reopened.verify_audit_chain()["state"],"VALID")
   reopened.close()
  finally:
   os.remove(path)

 def test_notification_result_rejects_unhashable_or_non_string_state(self):
  db=LocalEventLedger()
  db.add({"event_id":"E1","created_at":NOW,"zone_id":"Z1","metric":"temperature","severity":"WARNING"})
  db.enqueue_notification("N1","E1","LOCAL_REVIEW",at=NOW)
  db.mark_notification_attempt("N1",at=NOW)
  for invalid in ([], {}, 1, None):
   with self.subTest(invalid=invalid):
    with self.assertRaisesRegex(ValueError,"notification_result_or_timestamp_invalid"):
     db.report_notification_result("N1",invalid,at=NOW)
  db.close()

 def test_notification_delivery_requires_attempt_and_transport_evidence(self):
  db=LocalEventLedger()
  db.add({"event_id":"E1","created_at":NOW,"zone_id":"F1","metric":"water","severity":"WARNING"})
  db.enqueue_notification("N1","E1","REMOTE_OPTIONAL",at=NOW)
  with self.assertRaisesRegex(ValueError,"notification_attempt_required"):
   db.report_notification_result("N1","DELIVERED",at=NOW,transport_ref="receipt")
  db.mark_notification_attempt("N1",at=NOW)
  with self.assertRaisesRegex(ValueError,"delivered_result_requires_transport_reference"):
   db.report_notification_result("N1","DELIVERED",at=NOW)
  with self.assertRaisesRegex(ValueError,"failed_result_requires_error_code"):
   db.report_notification_result("N1","FAILED",at=NOW)
  db.report_notification_result("N1","FAILED",at=NOW,error_code="transport_timeout")
  self.assertEqual(db.notification_queue(include_terminal=True)[0]["state"],"FAILED")
  db.close()

 def test_notification_queue_refuses_tampered_audit(self):
  db=LocalEventLedger()
  db.add({"event_id":"E1","created_at":NOW,"zone_id":"F1","metric":"water","severity":"WARNING"})
  db.db.execute("UPDATE audit SET detail='tampered' WHERE seq=1")
  db.db.commit()
  with self.assertRaisesRegex(ValueError,"audit_chain_invalid_notification_enqueue_refused"):
   db.enqueue_notification("N1","E1","LOCAL_REVIEW",at=NOW)
  db.close()

 def test_notification_requires_local_event(self): self.assertEqual(transition_notification("N1","QUEUED","SENT",local_event_recorded=False)["state"],"HOLD")
 def test_notification_order_enforced(self):
  self.assertEqual(transition_notification("N1","QUEUED","SENT",local_event_recorded=True)["state"],"SENT")
  self.assertEqual(transition_notification("N1","DELIVERED","SENT",local_event_recorded=True)["state"],"HOLD")

 def test_quality_out_of_range_invalid(self):
  self.assertEqual(assess_observation(obs(quality=1.01),now=NOW,max_age_seconds=5).state,"INVALID")
  self.assertEqual(assess_observation(obs(quality=-0.01),now=NOW,max_age_seconds=5).state,"INVALID")
 def test_ledger_rejects_nested_list_in_optional_text_field(self):
  db=LocalEventLedger()
  event={"event_id":"E6","created_at":NOW,"zone_id":"F1","metric":"x","severity":"INFO","description":[{"token":"secret"}]}
  with self.assertRaisesRegex(ValueError,"description must be a string"):
   db.add(event)
  db.close()
 def test_ledger_rejects_nested_list_in_optional_metadata_field(self):
  db=LocalEventLedger()
  event={"event_id":"E7","created_at":NOW,"zone_id":"F1","metric":"x","severity":"INFO","evidence_ref":["private-frame-reference"]}
  with self.assertRaisesRegex(ValueError,"evidence_ref must be a string"):
   db.add(event)
  db.close()
 def test_ledger_rejects_boolean_as_numeric_quality(self):
  db=LocalEventLedger()
  event={"event_id":"E8","created_at":NOW,"zone_id":"F1","metric":"x","severity":"INFO","quality":True}
  with self.assertRaisesRegex(ValueError,"quality must be finite numeric"):
   db.add(event)
  db.close()
 def test_ledger_rejects_oversized_reason_codes(self):
  db=LocalEventLedger()
  event={"event_id":"E9","created_at":NOW,"zone_id":"F1","metric":"x","severity":"INFO","reason_codes":["R"]*65}
  with self.assertRaisesRegex(ValueError,"reason_codes exceeds"):
   db.add(event)
  db.close()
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


 def test_startup_gate_requires_all_explicit_checks(self):
  good={k:True for k in ("sensor_self_test","storage_ready","power_telemetry_valid","safety_feedback_valid","privacy_state_valid","clock_valid")}
  r=evaluate_startup_gate(good); self.assertEqual(r["state"],"PRECHECK_READY_FOR_HUMAN_REVIEW_ONLY"); self.assertFalse(r["motor_enable_authority"]); self.assertFalse(r["capture_enable_authority"])
 def test_startup_gate_fails_closed(self):
  good={k:True for k in ("sensor_self_test","storage_ready","power_telemetry_valid","safety_feedback_valid","privacy_state_valid","clock_valid")}
  self.assertEqual(evaluate_startup_gate({})["state"],"HOLD"); good["privacy_state_valid"]=False; self.assertEqual(evaluate_startup_gate(good)["state"],"HOLD")
 def test_shutdown_requires_all_checks(self):
  good={k:True for k in ("motion_zero","drive_inhibit_confirmed","capture_inhibit_confirmed","charge_disabled","storage_flush_complete","fault_state_recorded")}
  self.assertEqual(evaluate_shutdown_state(good)["state"],"SHUTDOWN_OBSERVED_SOFTWARE_ONLY"); good["motion_zero"]=False; self.assertEqual(evaluate_shutdown_state(good)["state"],"SHUTDOWN_HOLD")
 def test_watchdog_stale_heartbeat_latches(self): self.assertEqual(evaluate_watchdog_heartbeat("2026-12-31T11:00:00+07:00",NOW,max_age_seconds=2)["state"],"FAULT_LATCHED")
 def test_watchdog_current_is_software_only(self): self.assertEqual(evaluate_watchdog_heartbeat(NOW,NOW,max_age_seconds=2)["state"],"HEARTBEAT_CURRENT_SOFTWARE_ONLY")
 def test_motion_within_limits_still_requires_review(self):
  req={"speed_mps":.1,"acceleration_mps2":.1,"turn_rate_rps":.2,"localization_confidence":.9,"sensor_fresh":True,"safety_state":"PRECHECK_READY_FOR_INDEPENDENT_HARDWARE_REVIEW"}
  lim={"max_speed_mps":.2,"max_acceleration_mps2":.2,"max_turn_rate_rps":.3,"minimum_localization_confidence":.7}
  r=evaluate_motion_request(req,lim); self.assertEqual(r["state"],"REVIEW_REQUIRED_NOT_AUTHORIZED"); self.assertFalse(r["actuation_authority"])
 def test_motion_limit_or_stale_sensor_blocks(self):
  req={"speed_mps":.5,"acceleration_mps2":.1,"turn_rate_rps":.2,"localization_confidence":.9,"sensor_fresh":True,"safety_state":"PRECHECK_READY_FOR_INDEPENDENT_HARDWARE_REVIEW"}
  lim={"max_speed_mps":.2,"max_acceleration_mps2":.2,"max_turn_rate_rps":.3,"minimum_localization_confidence":.7}
  self.assertIn("speed_limit_exceeded",evaluate_motion_request(req,lim)["reasons"]); req["speed_mps"]=.1; req["sensor_fresh"]=False; self.assertIn("motion_sensor_data_stale",evaluate_motion_request(req,lim)["reasons"])
 def test_dock_obstruction_aborts(self): self.assertEqual(evaluate_dock_approach(obstacle_clear=False,alignment_confirmed=False,retry_count=0,max_retries=2)["state"],"ABORT_AND_REPORT")
 def test_dock_alignment_never_enables_charge(self):
  r=evaluate_dock_approach(obstacle_clear=True,alignment_confirmed=True,retry_count=0,max_retries=2); self.assertEqual(r["state"],"ALIGNMENT_OBSERVED_CHARGE_DISABLED"); self.assertFalse(r["charge_enable_authority"])
 def test_dock_retry_is_bounded(self): self.assertEqual(evaluate_dock_approach(obstacle_clear=True,alignment_confirmed=False,retry_count=2,max_retries=2)["state"],"ABORT_AND_REPORT")
 def test_unexpected_motion_latches_fault(self):
  r=evaluate_unexpected_motion(commanded_stationary=True,measured_speed_mps=.1,threshold_mps=.02,telemetry_fresh=True); self.assertEqual(r["state"],"UNEXPECTED_MOTION_FAULT_LATCHED"); self.assertFalse(r["drive_isolation_authority"])
 def test_stale_motion_feedback_holds(self): self.assertEqual(evaluate_unexpected_motion(commanded_stationary=True,measured_speed_mps=.1,threshold_mps=.02,telemetry_fresh=False)["state"],"HOLD")


 def test_human_review_recommendation_never_executes_or_actuates(self):
  r=evaluate_human_review_recommendation({"recommendation_id":"REC-1","summary":"Inspect the reported leak area.","evidence_refs":["OBS-1"],"review_required":True})
  self.assertEqual(r["state"],"PENDING_HUMAN_REVIEW")
  self.assertFalse(r["execution_authority"]); self.assertFalse(r["actuation_authority"])
 def test_human_review_recommendation_fails_closed_on_bypass_or_commands(self):
  base={"recommendation_id":"REC-1","summary":"Inspect area.","evidence_refs":["OBS-1"],"review_required":True}
  self.assertEqual(evaluate_human_review_recommendation(base|{"review_required":False})["state"],"HOLD")
  self.assertEqual(evaluate_human_review_recommendation(base|{"command":"unlock"})["state"],"HOLD")
  self.assertEqual(evaluate_human_review_recommendation({})["state"],"HOLD")

if __name__=="__main__": unittest.main()
