import unittest
from pui89_home.sensor_obstruction import evaluate_sensor_obstruction as assess
def call(**kw):
 args={"sensor_id":"S-01","self_test_ok":True,"obstruction_detected":False,"contamination_detected":False,"signal_quality":.9,"minimum_signal_quality":.5}
 args.update(kw); return assess(**args)
class SensorObstructionTests(unittest.TestCase):
 def test_clear_flags_are_only_indication_not_physical_proof(self):
  r=call(); self.assertEqual(r["state"],"NO_OBSTRUCTION_INDICATED"); self.assertFalse(r["sensor_recovery_authority"])
 def test_obstruction_flag_detected(self): self.assertEqual(call(obstruction_detected=True)["state"],"OBSTRUCTED")
 def test_contamination_requires_service(self): self.assertEqual(call(contamination_detected=True)["state"],"CONTAMINATION_SERVICE_REQUIRED")
 def test_low_quality_requires_attention(self): self.assertEqual(call(signal_quality=.2)["state"],"SIGNAL_QUALITY_LOW")
 def test_failed_self_test_faults(self): self.assertEqual(call(self_test_ok=False)["state"],"SENSOR_FAULT")
 def test_unknown_flags_hold(self): self.assertEqual(call(obstruction_detected=None)["state"],"HOLD")
 def test_invalid_quality_hold(self): self.assertEqual(call(signal_quality=float("nan"))["state"],"HOLD")
 def test_missing_identity_holds(self): self.assertEqual(call(sensor_id=" ")["state"],"HOLD")
 def test_limits_are_caller_supplied_and_bounded(self): self.assertEqual(call(minimum_signal_quality=1.1)["state"],"HOLD")
if __name__=="__main__": unittest.main()
