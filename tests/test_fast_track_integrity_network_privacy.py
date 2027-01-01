import json, tempfile, unittest
from pathlib import Path
from pui89_home.event_history import _check_metadata, append_verified_event, verify_event_history
from pui89_home.functional_core import append_event_record
from pui89_home.network_contracts import HouseholdMessage, TransportEvidence, NetworkDecision, evaluate_household_message
from pui89_home.privacy_contracts import evaluate_capture_controls, validate_persisted_event
from pui89_home.delivery_outbox import LocalNotificationOutbox

class EventHistoryTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup); self.path=Path(self.tmp.name)/"e.jsonl"
 def test_missing_file_genesis(self): self.assertTrue(verify_event_history(self.path).valid)
 def test_append_and_verify_chain(self):
  append_verified_event(self.path,{"event_id":"1"}); append_verified_event(self.path,{"event_id":"2"})
  r=verify_event_history(self.path); self.assertTrue(r.valid); self.assertEqual(r.records_verified,2)
 def test_tamper_detected(self):
  append_verified_event(self.path,{"event_id":"1"}); x=json.loads(self.path.read_text()); x["record"]["event_id"]="x"; self.path.write_text(json.dumps(x)+"\n")
  self.assertEqual(verify_event_history(self.path).error_code,"event_record_hash_mismatch")
 def test_broken_link_detected(self):
  append_verified_event(self.path,{"event_id":"1"}); append_verified_event(self.path,{"event_id":"2"})
  lines=self.path.read_text().splitlines(); x=json.loads(lines[1]); x["previous_hash"]="0"*64; lines[1]=json.dumps(x); self.path.write_text("\n".join(lines)+"\n")
  self.assertEqual(verify_event_history(self.path).error_code,"event_chain_link_mismatch")
 def test_corrupt_history_cannot_be_extended(self):
  append_verified_event(self.path,{"event_id":"1"}); self.path.write_text("bad\n")
  with self.assertRaisesRegex(ValueError,"event_history_integrity_failure"): append_verified_event(self.path,{"event_id":"2"})
 def test_duplicate_json_key_rejected(self):
  self.path.write_text('{"previous_hash":"GENESIS","previous_hash":"GENESIS","record":{},"record_hash":"x"}\n')
  self.assertEqual(verify_event_history(self.path).error_code,"duplicate_json_key")
 def test_blank_partial_line_rejected(self):
  self.path.write_text("\n"); self.assertEqual(verify_event_history(self.path).error_code,"blank_or_partial_line")
 def test_nested_private_fields_rejected(self):
  for key in ("image","audio","face_embedding","email","precise_location","location","resident_id"):
   with self.subTest(key=key), self.assertRaises(ValueError): append_verified_event(self.path,{"event_id":"1","meta":{key:"x"}})
 def test_nan_rejected(self):
  with self.assertRaises(ValueError): append_verified_event(self.path,{"event_id":"1","score":float("nan")})
 def test_event_history_mapping_fanout_and_key_size_are_bounded(self):
  cases = (
   ({f"k{i}":i for i in range(101)}, "metadata_mapping_too_large"),
   ({"k"*129:"value"}, "metadata_key_invalid_or_too_large"),
   ({"é"*65:"value"}, "metadata_key_invalid_or_too_large"),
  )
  for metadata, error in cases:
   with self.subTest(size=len(metadata), key_length=len(next(iter(metadata)))):
    with self.assertRaisesRegex(ValueError, error):
     _check_metadata(metadata)
    with self.assertRaisesRegex(ValueError, error):
     append_verified_event(self.path,{"event_id":"bounded","metadata":metadata})
 def test_event_history_total_metadata_node_budget_is_bounded(self):
  metadata={"items":[[{"v":i} for i in range(100)] for _ in range(100)]}
  with self.assertRaisesRegex(ValueError,"metadata_node_budget_exceeded"):
   append_verified_event(self.path,{"event_id":"budget","metadata":metadata})
 def test_existing_functional_core_append_refuses_tampered_history(self):
  append_event_record(self.path,{"event_id":"one"})
  lines=self.path.read_text().splitlines()
  entry=json.loads(lines[0]); entry["record"]["event_id"]="tampered"; lines[0]=json.dumps(entry)
  self.path.write_text("\n".join(lines)+"\n")
  with self.assertRaisesRegex(ValueError,"event_history_integrity_failure"):
   append_event_record(self.path,{"event_id":"two"})
 def test_corrupt_sqlite_outbox_fails_closed(self):
  db=Path(self.tmp.name)/"broken.sqlite"; db.write_bytes(b"not a sqlite database")
  with self.assertRaises(Exception): LocalNotificationOutbox(db)
 def test_normalized_sensitive_key_alias_rejected(self):
  for key in ("e-mail", "PHONE_NUMBER", "ＦａｃｅＥｍｂｅｄｄｉｎｇ"):
   with self.subTest(key=key), self.assertRaisesRegex(ValueError, "sensitive_payload_key_rejected"):
    append_verified_event(self.path, {"event_id":"e1", "meta":{key:"private"}})
 def test_email_shaped_metadata_value_rejected(self):
  with self.assertRaisesRegex(ValueError, "sensitive_payload_value_rejected"):
   append_verified_event(self.path, {"event_id":"e1", "note":"contact user@example.com"})

class HouseholdNetworkTests(unittest.TestCase):
 def setUp(self):
  self.msg=HouseholdMessage("r1","m1",1,100,160,{"alert_id":"a","requires_human_review":True,"execution_authorized":False})
  self.transport=TransportEvidence("TLS1.3",True,"cert1")
  self.kw=dict(trusted_devices={"r1":"cert1"},last_sequence_by_device={},seen_message_digests={},now_epoch=120)
 def runcheck(self,msg=None,transport=None,**kw):
  args=dict(self.kw); args.update(kw); return evaluate_household_message(msg or self.msg,transport or self.transport,**args)
 def test_valid_message_review_only(self): self.assertEqual(self.runcheck().decision,NetworkDecision.ACCEPTED_FOR_LOCAL_REVIEW)
 def test_evidence_ids_must_be_bounded_identifiers(self):
  for evidence in (["user@example.com"], ["bad id"], [{"id":"obs-1"}], ["x"*129]):
   with self.subTest(evidence=evidence):
    payload={**self.msg.payload,"evidence_ids":evidence}
    msg=HouseholdMessage("r1","bad-evidence",2,100,160,payload)
    self.assertEqual(self.runcheck(msg).decision,NetworkDecision.REJECTED)
 def test_payload_text_fields_require_bounded_strings(self):
  for field,value in (("zone",{"room":"kitchen"}),("message_en",123),("alert_id","bad id")):
   with self.subTest(field=field):
    payload={**self.msg.payload,field:value}
    msg=HouseholdMessage("r1","bad-field",2,100,160,payload)
    self.assertEqual(self.runcheck(msg).reason,"payload_field_type_or_identifier_invalid")
 def test_tls12_rejected(self): self.assertEqual(self.runcheck(transport=TransportEvidence("TLS1.2",True,"cert1")).decision,NetworkDecision.REJECTED)
 def test_untrusted_device_rejected(self): self.assertEqual(self.runcheck(transport=TransportEvidence("TLS1.3",True,"bad")).reason,"device_not_trusted")
 def test_expired_message_rejected(self): self.assertEqual(self.runcheck(HouseholdMessage("r1","x",1,50,100,self.msg.payload)).reason,"message_expired")
 def test_future_message_rejected(self): self.assertEqual(self.runcheck(HouseholdMessage("r1","x",1,500,550,self.msg.payload)).reason,"message_from_future")
 def test_ttl_rejected(self): self.assertEqual(self.runcheck(HouseholdMessage("r1","x",1,100,500,self.msg.payload)).reason,"message_ttl_invalid")
 def test_replay_rejected(self): self.assertEqual(self.runcheck(last_sequence_by_device={"r1":1}).reason,"replayed_or_out_of_order_sequence")
 def test_duplicate_idempotent(self):
  d=self.runcheck().payload_digest
  self.assertEqual(self.runcheck(seen_message_digests={"m1":d}).decision,NetworkDecision.DUPLICATE_IGNORED)
 def test_conflicting_message_id_rejected(self): self.assertEqual(self.runcheck(seen_message_digests={"m1":"bad"}).reason,"message_id_payload_conflict")
 def test_media_field_rejected(self):
  m=HouseholdMessage("r1","x",2,100,160,{**self.msg.payload,"image":"x"})
  self.assertEqual(self.runcheck(m).decision,NetworkDecision.REJECTED)
 def test_actuation_payload_rejected(self):
  m=HouseholdMessage("r1","x",2,100,160,{**self.msg.payload,"execution_authorized":True})
  self.assertEqual(self.runcheck(m).reason,"execution_must_remain_unauthorized")

 def test_nested_sensitive_payload_field_rejected(self):
  for key in ("Email","location","resident_id","coordinates"):
   payload={**self.msg.payload,"evidence_ids":[{key:"private"}]}
   msg=HouseholdMessage("r1","nested-"+key,2,100,160,payload)
   self.assertEqual(self.runcheck(msg).reason,"payload_contains_sensitive_or_unbounded_nested_value")
 def test_unicode_and_separator_sensitive_key_aliases_rejected(self):
  for key in ("e-mail", "Ｅｍａｉｌ", "ＦａｃｅＥｍｂｅｄｄｉｎｇ"):
   payload={**self.msg.payload,"evidence_ids":[{key:"private"}]}
   msg=HouseholdMessage("r1","alias-"+key,2,100,160,payload)
   self.assertEqual(self.runcheck(msg).reason,"payload_contains_sensitive_or_unbounded_nested_value")
 def test_email_shaped_nested_value_rejected(self):
  payload={**self.msg.payload,"evidence_ids":["contact user@example.com"]}
  msg=HouseholdMessage("r1","email-value",2,100,160,payload)
  self.assertEqual(self.runcheck(msg).reason,"payload_contains_sensitive_or_unbounded_nested_value")

 def test_nested_mapping_size_and_key_length_are_bounded(self):
  oversized_mapping={f"field_{i}": i for i in range(101)}
  long_key={"k"*129: "value"}
  for index, evidence in enumerate((oversized_mapping, long_key)):
   with self.subTest(index=index):
    payload={**self.msg.payload,"evidence_ids":[evidence]}
    msg=HouseholdMessage("r1",f"oversized-{index}",2,100,160,payload)
    self.assertEqual(self.runcheck(msg).reason,"payload_contains_sensitive_or_unbounded_nested_value")

 def test_nested_unbounded_payload_rejected(self):
  payload={**self.msg.payload,"evidence_ids":["x"*1025]}
  msg=HouseholdMessage("r1","large",2,100,160,payload)
  self.assertEqual(self.runcheck(msg).reason,"payload_contains_sensitive_or_unbounded_nested_value")
 def test_non_finite_nested_payload_rejected(self):
  payload={**self.msg.payload,"evidence_ids":[float("nan")]}
  msg=HouseholdMessage("r1","nan",2,100,160,payload)
  self.assertEqual(self.runcheck(msg).reason,"payload_contains_sensitive_or_unbounded_nested_value")
 def test_invalid_device_id_type_rejected_without_exception(self):
  msg=HouseholdMessage([], "bad-device", 2,100,160,self.msg.payload)
  self.assertEqual(self.runcheck(msg).reason,"device_id_invalid")
 def test_invalid_network_time_policy_rejected(self):
  self.assertEqual(self.runcheck(max_message_ttl_seconds=True).reason,"network_time_policy_invalid")


class PrivacyContractTests(unittest.TestCase):
 def controls(self,**kw):
  d=dict(owner_permission=True,manual_shutter_open=True,hardware_capture_inhibit_released=True,shutter_sensor_healthy=True,microphone_owner_permission=False,physical_microphone_mute_released=False,microphone_mute_sensor_healthy=True); d.update(kw)
  return evaluate_capture_controls(**d)
 def test_camera_all_gates_required(self):
  self.assertTrue(self.controls().camera_enabled)
  for k,v in (("owner_permission",False),("manual_shutter_open",False),("hardware_capture_inhibit_released",False),("shutter_sensor_healthy",False)):
   with self.subTest(k=k): self.assertFalse(self.controls(**{k:v}).camera_enabled)
 def test_unknown_physical_state_fails_closed(self): self.assertFalse(self.controls(manual_shutter_open=None).camera_enabled)
 def test_truthy_nonbool_fails_closed(self): self.assertFalse(self.controls(shutter_sensor_healthy=1).camera_enabled)
 def test_microphone_separate_gate(self):
  self.assertFalse(self.controls().microphone_enabled)
  self.assertTrue(self.controls(microphone_owner_permission=True,physical_microphone_mute_released=True).microphone_enabled)
 def test_metadata_only_event(self):
  self.assertTrue(validate_persisted_event({"event_id":"e","requires_human_review":True,"execution_authorized":False})[0])
 def test_nested_sensitive_data_rejected(self):
  for key in ("email","location","resident_id","coordinates"):
   self.assertFalse(validate_persisted_event({"event_id":"e","requires_human_review":True,"execution_authorized":False,"evidence_ids":[{key:"x"}]})[0])
 def test_evidence_ids_must_be_flat_identifiers(self):
  for values in ([{"note":"private"}], ["x"*129], ["bad value"]):
   with self.subTest(values=values):
    self.assertFalse(validate_persisted_event({"event_id":"e","requires_human_review":True,"execution_authorized":False,"evidence_ids":values})[0])
 def test_sensitive_key_alias_and_email_value_rejected(self):
  self.assertFalse(validate_persisted_event({"event_id":"e","requires_human_review":True,"execution_authorized":False,"e-mail":"x"})[0])
  self.assertFalse(validate_persisted_event({"event_id":"e","requires_human_review":True,"execution_authorized":False,"zone":"user@example.com"})[0])
 def test_raw_media_or_unknown_field_rejected(self):
  for k in ("image","audio","email","location"):
   with self.subTest(k=k): self.assertFalse(validate_persisted_event({"event_id":"e","requires_human_review":True,"execution_authorized":False,k:"x"})[0])
 def test_execution_authorization_rejected(self):
  self.assertFalse(validate_persisted_event({"event_id":"e","requires_human_review":True,"execution_authorized":True})[0])

if __name__ == "__main__": unittest.main()
