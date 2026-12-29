import unittest
from ai_home_sizing import Inputs, calculate
class TestSizing(unittest.TestCase):
 def setUp(self): self.i=Inputs(6.0,.05,2,4,.3,.2,0,.02,.8,1.5,1.0)
 def test_force_torque_and_power(self):
  r=calculate(self.i); expected=6*9.80665*.02+6*.2
  self.assertAlmostEqual(r["tractive_force_N"],expected); self.assertAlmostEqual(r["wheel_torque_total_Nm"],expected*.05)
  self.assertGreater(r["required_output_torque_per_driven_wheel_Nm"],0); self.assertGreater(r["motor_input_power_estimate_W"],0)
 def test_ideal_stop_distance(self): self.assertAlmostEqual(calculate(self.i)["ideal_stop_distance_m_excludes_delays_and_floor_limits"],.15)
 def test_reject_bad_efficiency(self):
  with self.assertRaises(ValueError): calculate(Inputs(6,.05,2,4,.3,.2,0,.02,0,1.5,1))
 def test_reject_bad_driven_wheel_count(self):
  with self.assertRaises(ValueError): calculate(Inputs(6,.05,5,4,.3,.2,0,.02,.8,1.5,1))
 def test_reject_negative_grade(self):
  with self.assertRaises(ValueError): calculate(Inputs(6,.05,2,4,.3,.2,-2,.02,.8,1.5,1))
 def test_reject_nan_mass(self):
  with self.assertRaises(ValueError): calculate(Inputs(float("nan"),.05,2,4,.3,.2,0,.02,.8,1.5,1))
 def test_reject_infinite_speed(self):
  with self.assertRaises(ValueError): calculate(Inputs(6,.05,2,4,float("inf"),.2,0,.02,.8,1.5,1))
 def test_reject_fractional_wheel_count(self):
  with self.assertRaises(ValueError): calculate(Inputs(6,.05,1.5,4,.3,.2,0,.02,.8,1.5,1))
if __name__=="__main__": unittest.main(verbosity=2)
