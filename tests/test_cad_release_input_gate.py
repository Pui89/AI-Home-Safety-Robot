"""Fail-closed contract tests for the AI HOME CAD/BOM release-input gate."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
VALIDATOR_PATH = ROOT / "cad" / "ai_home_v0_2" / "validate_cad_release_inputs.py"
SPEC = importlib.util.spec_from_file_location("ai_home_cad_release_input_validator", VALIDATOR_PATH)
VALIDATOR = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(VALIDATOR)


class CADReleaseInputGateTests(unittest.TestCase):
    def test_current_placeholder_registers_fail_closed(self):
        bom = VALIDATOR.read_csv(
            ROOT / "engineering" / "one-person-build" / "MASTER_BOM.csv",
            VALIDATOR.BOM_REQUIRED,
        )
        instances = VALIDATOR.read_csv(
            ROOT / "engineering" / "one-person-build" / "ASSEMBLY_INSTANCE_REGISTER.csv",
            VALIDATOR.INSTANCE_REQUIRED,
        )

        blockers = VALIDATOR.audit(bom, instances)

        self.assertEqual(len(bom), 10)
        self.assertEqual(len(instances), 10)
        self.assertTrue(blockers, "Placeholder-only registers must never pass the release-input gate")
        self.assertTrue(any("subsystem placeholder" in item for item in blockers))
        self.assertTrue(any("manufacturer is unresolved" in item for item in blockers))
        self.assertTrue(any("part_id does not resolve to a BOM part" in item for item in blockers))

    def test_validator_cli_reports_hold_for_current_placeholder_registers(self):
        run = subprocess.run(
            [sys.executable, str(VALIDATOR_PATH)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )

        self.assertEqual(run.returncode, 2, run.stdout + run.stderr)
        report = json.loads(run.stdout)
        self.assertEqual(report["status"], "HOLD")
        self.assertEqual(report["bom_rows"], 10)
        self.assertEqual(report["assembly_instance_rows"], 10)
        self.assertGreater(report["blocker_count"], 0)

    def test_approved_status_alone_cannot_clear_unknown_part_identity(self):
        bom = [{
            "line_id": "L1", "part_id": "TBD", "part_class": "PHYSICAL_PART",
            "status": "APPROVED", "manufacturer": "TBD",
            "manufacturer_part_number": "TBD", "material_grade": "TBD",
            "manufacturing_process": "TBD", "mass_each_g": "TBD",
            "actual_country_of_origin": "TBD", "manufacturing_site": "TBD",
            "ownership_screen": "TBD", "source_evidence_url": "TBD",
            "quantity_per_parent": "1",
        }]
        instances = [{
            "instance_id": "I1", "assembly_id": "A1", "part_id": "TBD",
            "instance_quantity": "1", "installation_location": "TBD",
            "orientation_or_datum": "TBD", "source_cad_ref": "TBD",
            "status": "APPROVED",
        }]

        blockers = VALIDATOR.audit(bom, instances)

        self.assertTrue(blockers)
        self.assertTrue(any("part_id missing/TBD" in item for item in blockers))
        self.assertTrue(any("manufacturer_part_number is unresolved" in item for item in blockers))


if __name__ == "__main__":
    unittest.main(verbosity=2)
