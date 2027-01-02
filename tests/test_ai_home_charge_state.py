import unittest
from pui89_home.charge_state import summarize_charge_state
from pui89_home.power_telemetry_guard import PowerAssessment,PowerReadings
def readings(charger=True,current=0):
 return PowerReadings(12,current,0,(3.0,3.0,3.0,3.0),25,30,True,charger,True,True)
def assessment(state="WITHIN_LIMITS_NOT_SAFETY_CERTIFIED"):
 return PowerAssessment(state,(),False,False,"SOFTWARE_CHECK_ONLY")
class ChargeStateTests(unittest.TestCase):
 def test_not_charging(self): self.assertEqual(summarize_charge_state(readings(False),assessment())["state"],"NOT_CHARGING_REPORTED")
 def test_charging_reported_without_enable_authority(self):
  r=summarize_charge_state(readings(True,1),assessment()); self.assertEqual(r["state"],"CHARGING_REPORTED_NOT_VERIFIED"); self.assertFalse(r["charge_enable_authority"])
 def test_connected_zero_current(self): self.assertEqual(summarize_charge_state(readings(True,0),assessment())["state"],"CHARGER_CONNECTED_NOT_CHARGING")
 def test_fault_holds(self): self.assertEqual(summarize_charge_state(readings(),assessment("FAULT_HOLD"))["state"],"FAULT_HOLD")
 def test_synthetic_is_not_product_state(self): self.assertEqual(summarize_charge_state(readings(),assessment("SIMULATION_ONLY"))["state"],"SIMULATION_ONLY")
 def test_invalid_inputs_hold(self): self.assertEqual(summarize_charge_state(None,assessment())["state"],"HOLD")
 def test_no_power_authority(self):
  r=summarize_charge_state(readings(),assessment()); self.assertFalse(r["power_enable_authority"])
if __name__=="__main__": unittest.main()
