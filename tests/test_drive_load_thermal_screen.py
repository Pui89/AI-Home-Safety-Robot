import unittest
from tools.drive_load_thermal_screen import Inputs,calculate,load_distribution,duty_current_screen
class DriveScreenTests(unittest.TestCase):
 def test_four_drive_halves_torque(self):
  self.assertAlmostEqual(calculate(Inputs(driven_wheels=2))["per_driven_wheel_torque_nm"]/2,calculate(Inputs(driven_wheels=4))["per_driven_wheel_torque_nm"])
 def test_ratio_halves_speed(self):
  self.assertAlmostEqual(calculate(Inputs(gear_ratio=75))["screening_wheel_speed_m_s"]/2,calculate(Inputs(gear_ratio=150))["screening_wheel_speed_m_s"])
 def test_loads_sum(self):
  r=load_distribution(6,.16,.32,0,.28); self.assertAlmostEqual(r["total_n"],sum(r[k] for k in ("rear_left_n","rear_right_n","front_left_n","front_right_n")))
 def test_lateral_cg_shift(self):
  r=load_distribution(6,.16,.32,.03,.28); self.assertGreater(r["front_right_n"]+r["rear_right_n"],r["front_left_n"]+r["rear_left_n"])
 def test_invalid_cg(self):
  with self.assertRaises(ValueError): load_distribution(6,.4,.32,0,.28)
 def test_no_thermal_claim(self):
  self.assertIn("NOT_ESTABLISHED",calculate(Inputs())["thermal_model_status"])
 def test_rms_current(self):
  self.assertAlmostEqual(duty_current_screen(2,5,5,10)["rms_current_a"],2/(2**.5))
if __name__=="__main__": unittest.main()
