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
        ids = re.findall(r"^\| (MFR-\d{3}) \|", self.text, flags=re.MULTILINE)
        expected = [f"MFR-{number:03d}" for number in range(1, 96)]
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

    def test_additional_system_safety_and_integrity_gaps_are_present(self):
        for phrase in (
            "MFR-076 | Fail-safe braking and holding",
            "MFR-077 | Safety-gated power-up and restart",
            "MFR-078 | Localisation-confidence motion inhibit",
            "MFR-079 | Independent safety-command arbitration",
            "MFR-080 | Battery short-circuit and overcurrent protection supervision",
            "MFR-081 | Cell imbalance and voltage-limit supervision",
            "MFR-082 | Battery thermal fault isolation",
            "MFR-083 | Internal liquid-ingress detection and response",
            "MFR-084 | Internal condensation-risk monitoring",
            "MFR-085 | Charging polarity and contact-fault protection",
            "MFR-086 | Dock approach obstruction and alignment recovery",
            "MFR-087 | Wheel and drivetrain pinch-point guarding",
            "MFR-088 | Unexpected-motion detection",
            "MFR-089 | Calibration drift and due-status supervision",
            "MFR-090 | Cross-sensor disagreement detection",
            "MFR-091 | Local storage integrity and capacity supervision",
            "MFR-092 | Secure boot and firmware integrity verification",
            "MFR-093 | Authenticated local access and session revocation",
            "MFR-094 | Notification queue and delivery-state reporting",
            "MFR-095 | EMC and electrical-noise health resilience",
        ):
            self.assertIn(phrase, self.text)

    def test_all_95_functions_have_one_complete_traceability_row(self):
        gap_path = ROOT / "engineering" / "prototype-1" / "AI_HOME_PROTOTYPE_1_GAP_AUDIT_AND_TRACEABILITY_MATRIX_V1.0.md"
        gap_text = gap_path.read_text(encoding="utf-8")
        lines = gap_text.splitlines()
        start = next(i for i, line in enumerate(lines)
                     if line.startswith("## 3. Function-to-system traceability matrix"))
        end = next(i for i in range(start + 1, len(lines))
                   if lines[i].startswith("## 4. "))
        rows = []
        for line in lines[start:end]:
            match = re.match(r"^\\|\\s*(MFR-\\d{3})\\s*\\|(.+)\\|$", line)
            if match:
                cells = [cell.strip() for cell in match.group(2).split("|")]
                rows.append((match.group(1), cells))

        expected_ids = [f"MFR-{number:03d}" for number in range(1, 96)]
        self.assertEqual([row[0] for row in rows], expected_ids)
        for function_id, cells in rows:
            self.assertEqual(len(cells), 5, function_id)
            self.assertTrue(all(cells), f"{function_id}: blank traceability field")
            self.assertEqual(cells[-1], "TBD / HOLD",
                             f"{function_id}: unverified traceability cannot be promoted")

    def test_traceability_function_names_match_master_register(self):
        gap_path = ROOT / "engineering" / "prototype-1" / "AI_HOME_PROTOTYPE_1_GAP_AUDIT_AND_TRACEABILITY_MATRIX_V1.0.md"
        gap_text = gap_path.read_text(encoding="utf-8")
        lines = gap_text.splitlines()
        start = next(i for i, line in enumerate(lines)
                     if line.startswith("## 3. Function-to-system traceability matrix"))
        end = next(i for i in range(start + 1, len(lines))
                   if lines[i].startswith("## 4. "))
        master = {
            function_id: name.strip()
            for function_id, name in re.findall(
                r"^\\|\\s*(MFR-\\d{3})\\s*\\|\\s*([^|]+)\\|",
                self.text, flags=re.MULTILINE
            )
        }
        trace = {}
        for line in lines[start:end]:
            match = re.match(r"^\\|\\s*(MFR-\\d{3})\\s*\\|([^|]+)\\|", line)
            if match:
                trace[match.group(1)] = match.group(2).strip()
        self.assertEqual(trace, master)

    def test_gap_matrix_is_linked(self):
        self.assertIn("AI_HOME_PROTOTYPE_1_GAP_AUDIT_AND_TRACEABILITY_MATRIX_V1.0.md", self.text)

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
