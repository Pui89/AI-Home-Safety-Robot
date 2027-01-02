import unittest
from pui89_home.vibration_condition import compare_condition_features
BASE={"rms_ac":1.0,"peak_abs_ac":2.0,"crest_factor":2.0,"kurtosis":3.0}
TOL={"rms_ac":.2,"peak_abs_ac":.3,"crest_factor":.5,"kurtosis":1.0}
def call(**kw):
 a={"subsystem":"motor_gearbox","sensor_id":"V-01","baseline_id":"B-1","current_id":"C-1","baseline":BASE,"current":dict(BASE),"tolerances":TOL,"unit":"g","calibration_state":"CURRENT"}
 a.update(kw); return compare_condition_features(**a)
class VibrationConditionTests(unittest.TestCase):
 def test_within_band_is_not_diagnosis(self):
  r=call(); self.assertEqual(r["state"],"WITHIN_CONFIGURED_BASELINE_BAND"); self.assertFalse(r["fault_diagnosis_authority"])
 def test_deviation_requires_human_review(self):
  c=dict(BASE); c["rms_ac"]=1.5
  r=call(current=c); self.assertEqual(r["state"],"DEVIATION_REQUIRES_HUMAN_REVIEW"); self.assertIn("rms_ac",r["exceeded_features"])
 def test_motor_gearbox_and_wheel_bearing_domains(self):
  self.assertEqual(call(subsystem="wheel_bearing_fastener")["subsystem"],"wheel_bearing_fastener")
 def test_unknown_calibration_holds(self):
  self.assertEqual(call(calibration_state="UNKNOWN")["state"],"HOLD")
 def test_missing_feature_holds(self):
  c=dict(BASE); del c["kurtosis"]; self.assertEqual(call(current=c)["state"],"HOLD")
 def test_nonfinite_feature_holds(self):
  c=dict(BASE); c["rms_ac"]=float("nan"); self.assertEqual(call(current=c)["state"],"HOLD")
 def test_negative_tolerance_holds(self):
  t=dict(TOL); t["rms_ac"]=-1; self.assertEqual(call(tolerances=t)["state"],"HOLD")
 def test_extremely_large_integer_feature_holds(self):
  c=dict(BASE); c["rms_ac"]=10**10000; self.assertEqual(call(current=c)["state"],"HOLD")
 def test_boolean_feature_holds(self):
  c=dict(BASE); c["rms_ac"]=True; self.assertEqual(call(current=c)["state"],"HOLD")
 def test_unit_and_ids_required(self):
  self.assertEqual(call(unit=" ")["state"],"HOLD")
 def test_no_actuation_or_diagnosis_authority(self):
  r=call(); self.assertFalse(r["actuation_authority"]); self.assertEqual(r["diagnostic"],"NO_FAULT_DIAGNOSIS_OR_ANOMALY_CERTIFICATION")
if __name__=="__main__": unittest.main()
