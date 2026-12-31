import unittest
from pui89_home.calibration_status import evaluate_calibration_record,compare_calibration_sample
NOW="2026-12-31T12:00:00+07:00"
def record(**changes):
 r={"sensor_id":"S-01","calibrated_at":"2026-01-01T00:00:00+00:00","due_at":"2027-01-01T00:00:00+00:00","certificate_ref":"controlled://certificate/001","provider":"accredited-provider","status":"VERIFIED"}
 r.update(changes); return r
class CalibrationStatusTests(unittest.TestCase):
 def test_verified_future_due_date_is_current(self):
  r=evaluate_calibration_record(record(),observed_at=NOW); self.assertEqual(r["state"],"CALIBRATION_CURRENT"); self.assertFalse(r["measurement_authority"])
 def test_expired_or_due_record_holds(self):
  r=evaluate_calibration_record(record(due_at="2026-12-30T00:00:00+00:00"),observed_at=NOW); self.assertEqual(r["state"],"CALIBRATION_DUE")
 def test_unverified_certificate_holds(self):
  self.assertEqual(evaluate_calibration_record(record(status="PENDING"),observed_at=NOW)["state"],"HOLD")
 def test_missing_certificate_identity_holds(self):
  self.assertEqual(evaluate_calibration_record(record(certificate_ref=" "),observed_at=NOW)["state"],"HOLD")
 def test_timezone_naive_date_holds(self):
  self.assertEqual(evaluate_calibration_record(record(due_at="2027-01-01T00:00:00"),observed_at=NOW)["state"],"HOLD")
 def test_invalid_date_order_holds(self):
  self.assertEqual(evaluate_calibration_record(record(calibrated_at="2027-01-02T00:00:00+00:00"),observed_at=NOW)["state"],"HOLD")
 def test_drift_within_caller_tolerance(self):
  r=compare_calibration_sample(measured_value=10.1,reference_value=10.0,tolerance=0.2,unit="degC"); self.assertEqual(r["state"],"WITHIN_CONFIGURED_TOLERANCE")
 def test_drift_outside_caller_tolerance(self):
  r=compare_calibration_sample(measured_value=10.3,reference_value=10.0,tolerance=0.2,unit="degC"); self.assertEqual(r["state"],"OUT_OF_TOLERANCE")
 def test_invalid_or_boolean_measurement_holds(self):
  self.assertEqual(compare_calibration_sample(measured_value=True,reference_value=1,tolerance=.1,unit="V")["state"],"HOLD")
 def test_tolerance_is_never_invented(self):
  self.assertEqual(compare_calibration_sample(measured_value=1,reference_value=1,tolerance=0,unit="V")["state"],"WITHIN_CONFIGURED_TOLERANCE")
    def test_finite_operands_with_overflowing_difference_hold(self):
        result = compare_calibration_sample(measured_value=1.7e308, reference_value=-1.7e308, tolerance=1.0, unit="V")
        self.assertEqual(result["state"], "HOLD")
if __name__=="__main__": unittest.main()
