"""Unit tests for the explicit-input power and thermal calculator."""
import importlib.util
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("power_calc",ROOT/"tools/calc_ai_home_power_thermal.py")
module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)

def fixture():
    return {
      "battery":{"nominal_voltage_v":24,"capacity_ah":10,"usable_energy_fraction":0.8,"discharge_efficiency":0.9,"maximum_continuous_power_w":500},
      "loads":[
        {"load_id":"compute","average_power_w":20,"peak_power_w":35,"duty_cycle":1.0,"thermal_dissipation_w":18},
        {"load_id":"motors","average_power_w":30,"peak_power_w":120,"duty_cycle":0.5,"thermal_dissipation_w":8}],
      "thermal":{"ambient_max_c":35,"compute_thermal_resistance_c_per_w":1.5,"compute_dissipation_w":18,"maximum_junction_temperature_c":85}
    }

class PowerThermalTests(unittest.TestCase):
    def test_runtime_and_power_calculation(self):
        result=module.calculate(fixture())
        self.assertAlmostEqual(result["average_load_w"],35.0)
        self.assertAlmostEqual(result["aggregate_peak_load_w"],155.0)
        self.assertAlmostEqual(result["runtime_estimate_hours"],(24*10*0.8*0.9)/35)
        self.assertAlmostEqual(result["continuous_power_margin_fraction"],0.69)

    def test_missing_values_do_not_get_guessed(self):
        data=fixture(); data["battery"]["capacity_ah"]=None
        with self.assertRaises(ValueError): module.calculate(data)

    def test_peak_below_average_is_rejected(self):
        data=fixture(); data["loads"][0]["peak_power_w"]=10
        with self.assertRaises(ValueError): module.calculate(data)

    def test_invalid_duty_cycle_is_rejected(self):
        data=fixture(); data["loads"][0]["duty_cycle"]=1.2
        with self.assertRaises(ValueError): module.calculate(data)

    def test_thermal_margin_is_explicit(self):
        result=module.calculate(fixture())
        self.assertAlmostEqual(result["compute_junction_estimate_c"],62.0)
        self.assertAlmostEqual(result["compute_thermal_margin_c"],23.0)

if __name__=="__main__": unittest.main()
