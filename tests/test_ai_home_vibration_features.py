import unittest
from pui89_home.vibration_features import extract_vibration_features as extract
S=[-1,1,-1,1,-1,1,-1,1]
def call(**kw):
 a={"samples":S,"sample_rate_hz":1000,"calibration_state":"CURRENT","evidence_ref":"samples://window/1"};a.update(kw);return extract(**a)
class VibrationFeaturesTests(unittest.TestCase):
 def test_features_are_extracted_not_diagnosis(self):
  r=call();self.assertEqual(r["state"],"FEATURES_EXTRACTED_NOT_DIAGNOSIS");self.assertAlmostEqual(r["features"]["rms_ac"],1.0);self.assertFalse(r["fault_diagnosis_authority"])
 def test_dc_offset_removed(self): self.assertAlmostEqual(call(samples=[9+x for x in S])["features"]["rms_ac"],1.0)
 def test_not_calibrated_holds(self): self.assertEqual(call(calibration_state="UNKNOWN")["state"],"HOLD")
 def test_invalid_sample_rate_holds(self): self.assertEqual(call(sample_rate_hz=0)["state"],"HOLD")
 def test_too_few_samples_holds(self): self.assertEqual(call(samples=[1,2,3])["state"],"HOLD")
 def test_extremely_large_integer_sample_rate_holds(self): self.assertEqual(call(sample_rate_hz=10**10000)["state"],"HOLD")
 def test_extremely_large_integer_sample_holds(self): self.assertEqual(call(samples=[10**10000]+S[1:])["state"],"HOLD")
 def test_nonfinite_samples_hold(self): self.assertEqual(call(samples=[1,2,3,4,5,6,7,float("nan")])["state"],"HOLD")
 def test_missing_evidence_holds(self): self.assertEqual(call(evidence_ref=" ")["state"],"HOLD")
 def test_constant_window_has_zero_features(self):
  r=call(samples=[5]*8);self.assertEqual(r["features"]["rms_ac"],0);self.assertEqual(r["features"]["peak_abs_ac"],0)
 def test_finite_samples_with_overflowing_features_hold(self):
  self.assertEqual(call(samples=[1.7e308,-1.7e308]*4)["state"],"HOLD")
 def test_no_actuation_authority(self): self.assertFalse(call()["actuation_authority"])
if __name__=="__main__": unittest.main()
