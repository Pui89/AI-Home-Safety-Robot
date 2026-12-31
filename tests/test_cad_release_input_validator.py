"""Regression tests for the fail-closed CAD/BOM/assembly input validator."""
from __future__ import annotations

import importlib.util
import math
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

MODULE = (
    Path(__file__).parents[1]
    / "cad/ai_home_v0_2/validate_cad_release_inputs.py"
)
SPEC = importlib.util.spec_from_file_location("cad_release_input_validator", MODULE)
VALIDATOR = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(VALIDATOR)


def bom_row(**overrides):
    row = {
        "line_id": "BOM-001",
        "part_id": "PART-001",
        "revision": "A",
        "description": "Test physical part",
        "part_class": "MECHANICAL",
        "subsystem": "Test subsystem",
        "make_or_buy": "BUY",
        "manufacturer": "Example Manufacturer",
        "manufacturer_part_number": "MPN-001",
        "material_grade": "Aluminium 6061-T6",
        "manufacturing_process": "CNC",
        "quantity_per_parent": "1",
        "unit": "ea",
        "assembly_parent": "ASSY-001",
        "drawing_id": "DWG-001",
        "cad_file": "cad/parts/part.step",
        "interface_reference": "IF-001",
        "mass_each_g": "100",
        "mass_source": "Manufacturer datasheet",
        "tolerance_reference": "ISO 2768-m",
        "finish": "As specified",
        "commercial_use_rights": "Reviewed",
        "actual_country_of_origin": "Thailand",
        "manufacturing_site": "Example site, Thailand",
        "ownership_screen": "NON_CHINA_VERIFIED",
        "source_evidence_url": "https://example.org/datasheet.pdf",
        "sha256": "a" * 64,
        "inspection_method": "Visual and dimensional",
        "criticality": "NORMAL",
        "status": "APPROVED",
    }
    row.update(overrides)
    return row


def instance_row(**overrides):
    row = {
        "instance_id": "INST-001",
        "assembly_id": "ASSY-001",
        "parent_instance_id": "ROOT",
        "part_id": "PART-001",
        "revision": "A",
        "instance_quantity": "1",
        "installation_location": "Test location",
        "orientation_or_datum": "XYZ datum",
        "fastener_group_id": "FAST-001",
        "tool_access_check": "Reviewed",
        "cable_or_fluid_interface": "None",
        "assembly_step": "STEP-001",
        "inspection_checkpoint": "QC-001",
        "service_removal_path": "Top access",
        "source_cad_ref": "cad/parts/part.step",
        "status": "APPROVED",
        "notes": "",
    }
    row.update(overrides)
    return row


class CADReleaseInputValidatorTests(unittest.TestCase):
    def test_current_placeholder_registers_remain_hold(self):
        root = Path(__file__).parents[1]
        bom = VALIDATOR.read_csv(
            root / "engineering/one-person-build/MASTER_BOM.csv",
            VALIDATOR.BOM_REQUIRED,
        )
        instances = VALIDATOR.read_csv(
            root / "engineering/one-person-build/ASSEMBLY_INSTANCE_REGISTER.csv",
            VALIDATOR.INSTANCE_REQUIRED,
        )
        blockers = VALIDATOR.audit(bom, instances)
        self.assertTrue(blockers)
        self.assertTrue(any("placeholder" in item.lower() for item in blockers))

    def test_blank_or_whitespace_padded_csv_headers_are_rejected(self):
        root = Path(__file__).parents[1]
        source = root / "engineering/one-person-build/MASTER_BOM.csv"
        original = source.read_text(encoding="utf-8-sig")
        header, remainder = original.split("\n", 1)
        for replacement in ("", " line_id"):
            with self.subTest(replacement=replacement), tempfile.TemporaryDirectory() as directory:
                malformed = Path(directory) / "bad_bom.csv"
                columns = header.split(",")
                columns[0] = replacement
                malformed.write_text(",".join(columns) + "\n" + remainder, encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "blank or whitespace-padded"):
                    VALIDATOR.read_csv(malformed, VALIDATOR.BOM_REQUIRED)

    def test_empty_bom_and_instance_lists_are_blocked(self):
        blockers = VALIDATOR.audit([], [])
        self.assertTrue(any("BOM contains no data rows" in item for item in blockers))
        self.assertTrue(any("Assembly instance register contains no data rows" in item for item in blockers))

    def test_nan_and_infinite_mass_are_blocked(self):
        for mass in ("NaN", "Infinity", "-Infinity"):
            with self.subTest(mass=mass):
                blockers = VALIDATOR.audit([bom_row(mass_each_g=mass)], [instance_row()])
                self.assertTrue(any("mass_each_g" in item for item in blockers))

    def test_nonfinite_or_fractional_quantity_is_blocked(self):
        for quantity in ("NaN", "Infinity", "1.5", "0"):
            with self.subTest(quantity=quantity):
                blockers = VALIDATOR.audit(
                    [bom_row(quantity_per_parent=quantity)], [instance_row()]
                )
                self.assertTrue(any("quantity_per_parent" in item for item in blockers))

    def test_china_origin_is_blocked(self):
        blockers = VALIDATOR.audit(
            [bom_row(actual_country_of_origin="PRC")], [instance_row()]
        )
        self.assertTrue(any("China-origin" in item for item in blockers))

    def test_instance_must_resolve_to_bom_part(self):
        blockers = VALIDATOR.audit(
            [bom_row()], [instance_row(part_id="PART-DOES-NOT-EXIST")]
        )
        self.assertTrue(any("does not resolve to a BOM part" in item for item in blockers))

    def test_malformed_https_authority_is_blocked(self):
        blockers = VALIDATOR.audit(
            [bom_row(source_evidence_url="https://[malformed")], [instance_row()]
        )
        self.assertTrue(any("valid HTTPS URL" in item for item in blockers))

    def test_nan_instance_quantity_is_blocked(self):
        blockers = VALIDATOR.audit(
            [bom_row()], [instance_row(instance_quantity="NaN")]
        )
        self.assertTrue(any("instance_quantity" in item for item in blockers))

    def test_parent_instance_must_resolve(self):
        blockers = VALIDATOR.audit(
            [bom_row()], [instance_row(parent_instance_id="INST-MISSING")]
        )
        self.assertTrue(any("parent_instance_id does not resolve" in item for item in blockers))

    def test_parent_instance_cycles_are_blocked(self):
        first = instance_row(instance_id="INST-001", parent_instance_id="INST-002")
        second = instance_row(instance_id="INST-002", parent_instance_id="INST-001")
        blockers = VALIDATOR.audit([bom_row()], [first, second])
        self.assertTrue(any("parent cycle" in item for item in blockers))

    def test_absolute_or_traversing_cad_reference_is_blocked(self):
        for cad_ref in ("/tmp/part.step", "../outside/part.step"):
            with self.subTest(cad_ref=cad_ref):
                blockers = VALIDATOR.audit(
                    [bom_row()], [instance_row(source_cad_ref=cad_ref)]
                )
                self.assertTrue(any("repository-relative path" in item for item in blockers))

    def test_instance_quantity_must_be_finite(self):
        for quantity in ("NaN", "Infinity", "-Infinity"):
            with self.subTest(quantity=quantity):
                blockers = VALIDATOR.audit(
                    [bom_row()], [instance_row(instance_quantity=quantity)]
                )
                self.assertTrue(any("positive finite integer" in item for item in blockers))

    def test_cli_returns_hold_exit_code_for_placeholder_registers(self):
        root = Path(__file__).parents[1]
        run = subprocess.run(
            [sys.executable, str(MODULE),
             "--bom", str(root / "engineering/one-person-build/MASTER_BOM.csv"),
             "--instances", str(root / "engineering/one-person-build/ASSEMBLY_INSTANCE_REGISTER.csv")],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(run.returncode, 2, run.stdout + run.stderr)
        self.assertIn('"status": "HOLD"', run.stdout)

    def test_cli_returns_input_error_for_missing_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            missing = Path(tmp) / "missing.csv"
            run = subprocess.run(
                [sys.executable, str(MODULE), "--bom", str(missing),
                 "--instances", str(missing)],
                capture_output=True, text=True, check=False,
            )
        self.assertEqual(run.returncode, 3, run.stdout + run.stderr)
        self.assertIn('"status": "INPUT_ERROR"', run.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
