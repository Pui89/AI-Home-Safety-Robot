"""Fast, dependency-free structural tests for AI HOME interface registers."""
import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("validate_ai_home_interfaces", ROOT / "tools" / "validate_ai_home_interfaces.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class InterfaceRegisterTests(unittest.TestCase):
    def test_icd_device_ids_are_unique(self):
        data = json.loads((ROOT / "config/ai_home_sensor_signal_icd_v1.json").read_text())
        ids = [x["device_id"] for x in data["devices"]]
        self.assertEqual(len(ids), len(set(ids)))

    def test_candidate_register_contains_required_system_families(self):
        data = json.loads((ROOT / "config/ai_home_sensor_signal_icd_v1.json").read_text())
        ids = {x["device_id"] for x in data["devices"]}
        required = {"CAM-RGB-FRONT","CAM-RGB-REAR","CAM-RGB-LEFT","CAM-RGB-RIGHT","CAM-DEPTH-FRONT",
                    "IMU-BASE","BATTERY-PACK","BATTERY-BMS","COMPUTE-EDGE","ESTOP-HARDWARE"}
        self.assertTrue(required.issubset(ids))

    def test_unknown_device_fields_remain_hold(self):
        report = module.validate()
        self.assertEqual(report["status"], "HOLD")
        self.assertGreater(report["finding_count"], 0)
        self.assertIn("MISSING", " ".join(report["findings"]))

    def test_candidate_placement_does_not_claim_360_coverage(self):
        data = json.loads((ROOT / "config/ai_home_camera_sensor_placement_v1.json").read_text())
        self.assertEqual(data["result"], "NO_360_DEGREE_COVERAGE_CLAIM")
        self.assertTrue(all(x["position_mm"] is None for x in data["placement_candidates"] if "position_mm" in x))

    def test_china_origin_is_never_accepted_by_validator(self):
        data = json.loads((ROOT / "config/ai_home_sensor_signal_icd_v1.json").read_text())
        device = data["devices"][0]
        device["country_of_origin"] = "China"
        placement = json.loads((ROOT / "config/ai_home_camera_sensor_placement_v1.json").read_text())
        self.assertTrue(any("PROHIBITED_ORIGIN" in f for f in module.validate(data, placement)["findings"]))

if __name__ == "__main__":
    unittest.main()
