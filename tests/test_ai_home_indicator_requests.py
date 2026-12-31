import unittest
from pui89_home.indicator_requests import resolve_indicator_request
STATES=("NORMAL","NOTICE","WARNING","FAULT","PRIVACY_ACTIVE","UNKNOWN")
def config(): return {s:{"visual_pattern_id":"VIS-"+s,"audio_pattern_id":"AUD-"+s} for s in STATES}
class IndicatorRequestTests(unittest.TestCase):
 def test_configured_request_is_advisory_only(self):
  r=resolve_indicator_request("WARNING",config(),audio_muted=False,hardware_ready=True)
  self.assertEqual(r["state"],"INDICATOR_REQUEST_READY"); self.assertFalse(r["physical_output_authority"])
 def test_audio_mute_suppresses_only_audio_request(self):
  r=resolve_indicator_request("NOTICE",config(),audio_muted=True,hardware_ready=True)
  self.assertIsNone(r["audio_pattern_id"]); self.assertEqual(r["visual_pattern_id"],"VIS-NOTICE")
 def test_unknown_status_requires_explicit_mapping(self):
  self.assertEqual(resolve_indicator_request("UNKNOWN",config(),audio_muted=False,hardware_ready=True)["state"],"INDICATOR_REQUEST_READY")
 def test_missing_state_mapping_holds(self):
  c=config(); del c["FAULT"]
  self.assertEqual(resolve_indicator_request("FAULT",c,audio_muted=False,hardware_ready=True)["state"],"HOLD")
 def test_unverified_hardware_holds(self):
  self.assertEqual(resolve_indicator_request("NORMAL",config(),audio_muted=False,hardware_ready=False)["state"],"HOLD")
 def test_invalid_state_holds(self):
  self.assertEqual(resolve_indicator_request("OK",config(),audio_muted=False,hardware_ready=True)["state"],"HOLD")
 def test_invalid_control_types_hold(self):
  self.assertEqual(resolve_indicator_request("NORMAL",config(),audio_muted="false",hardware_ready=True)["state"],"HOLD")
 def test_pattern_ids_must_be_nonempty(self):
  c=config(); c["WARNING"]["visual_pattern_id"]=" "
  self.assertEqual(resolve_indicator_request("WARNING",c,audio_muted=False,hardware_ready=True)["state"],"HOLD")
if __name__=="__main__": unittest.main()
