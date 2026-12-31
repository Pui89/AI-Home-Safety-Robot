"""Contract tests for the AI HOME Prototype 1 master function register."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
REGISTER = ROOT / "engineering" / "prototype-1" / "AI_HOME_PROTOTYPE_1_MASTER_FUNCTION_REGISTER_V1.0.md"


class Prototype1FunctionRegisterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = REGISTER.read_text(encoding="utf-8")

    def test_function_ids_are_unique_and_sequential(self):
        ids = re.findall(r"^\\| (MFR-\\d{3}) \\|", self.text, flags=re.MULTILINE)
        expected = [f"MFR-{number:03d}" for number in range(1, 76)]
        self.assertEqual(ids, expected)
        self.assertEqual(len(ids), len(set(ids)))

    def test_vibration_is_explicitly_in_scope(self):
        for phrase in (
            "MFR-051 | Robot vibration measurement",
            "MFR-052 | Motor and gearbox vibration condition monitoring",
            "MFR-053 | Wheel, bearing and fastener vibration anomaly monitoring",
            "MFR-054 | Environmental vibration observation",
            "sample rate",
            "reference measurements",
        ):
            self.assertIn(phrase, self.text)

    def test_safety_gap_functions_are_present(self):
        for phrase in (
            "MFR-055 | Tilt, pitch, roll and tip-over risk monitoring",
            "MFR-056 | Cliff, stair-edge and drop-off detection",
            "MFR-057 | Physical bumper/contact detection",
            "MFR-058 | Wheel jam, slip and traction-loss detection",
            "MFR-059 | Person and pet presence awareness",
            "MFR-061 | Internal electronics temperature monitoring",
            "MFR-062 | Battery temperature and pack health monitoring",
            "MFR-064 | Charging foreign-object and abnormal-heat protection",
            "MFR-068 | Watchdog and control-heartbeat supervision",
        ):
            self.assertIn(phrase, self.text)

    def test_deferred_function_limit_is_not_an_implementation_cap(self):
        self.assertIn("greatest practical number of planned product functions", self.text)
        self.assertIn("no more than three (3)", self.text)
        self.assertIn("The preferred outcome is zero deferred functions.", self.text)
        self.assertNotIn("Three is a cap on implemented functions", self.text)

    def test_no_unverified_function_is_marked_as_passed(self):
        self.assertIn("No function is marked IMPLEMENTED, VERIFIED or DEFERRED", self.text)
        self.assertIn("no vibration sensor, MPN, calibration result, vibration baseline or physical vibration test", self.text)


if __name__ == "__main__":
    unittest.main(verbosity=2)
