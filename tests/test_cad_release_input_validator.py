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
        "description": "Test physical part",
        "part_class": "MECHANICAL",
        "quantity_per_parent": "1",
        "manufacturer": "Example Manufacturer",
        "manufacturer_part_number": "MPN-001",
        "material_grade": "Aluminium 6061-T6",
        "manufacturing_process": "CNC",
        "mass_each_g": "100",
        "actual_country_of_origin": "Thailand",
        "manufacturing_site": "Example site, Thailand",
        "ownership_screen": "NON_CHINA_VERIFIED",
        "source_evidence_url": "https://example.org/datasheet.pdf",
        "sha256": "a" * 64,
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
        "instance_quantity": "1",
        "installation_location": "Test location",
        "orientation_or_datum": "XYZ datum",
        "source_cad_ref": "part.step",
        "status": "APPROVED",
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

    def test_instance_parent_must_resolve_or_be_explicit_root(self):
        blockers = VALIDATOR.audit(
            [bom_row()],
            [instance_row(parent_instance_id="MISSING-PARENT")],
        )
        self.assertTrue(any("parent_instance_id does not resolve" in item for item in blockers))

    def test_instance_cannot_be_its_own_parent(self):
        blockers = VALIDATOR.audit(
            [bom_row()],
            [instance_row(parent_instance_id="INST-001")],
        )
        self.assertEqual(sum("cannot be its own parent" in item for item in blockers), 1)
        self.assertFalse(any("Assembly parent cycle detected" in item for item in blockers))

    def test_assembly_parent_cycle_is_blocked(self):
        first = instance_row(instance_id="INST-001", parent_instance_id="INST-002")
        second = instance_row(instance_id="INST-002", parent_instance_id="INST-001")
        blockers = VALIDATOR.audit([bom_row()], [first, second])
        self.assertTrue(any("Assembly parent cycle detected" in item for item in blockers))

    def test_reserved_root_marker_cannot_be_an_instance_id(self):
        blockers = VALIDATOR.audit(
            [bom_row()],
            [instance_row(instance_id="ROOT", parent_instance_id="ROOT")],
        )
        self.assertTrue(any("reserved root marker" in item for item in blockers))

    def test_three_instance_parent_cycle_is_blocked(self):
        first = instance_row(instance_id="INST-001", parent_instance_id="INST-002")
        second = instance_row(instance_id="INST-002", parent_instance_id="INST-003")
        third = instance_row(instance_id="INST-003", parent_instance_id="INST-001")
        blockers = VALIDATOR.audit([bom_row()], [first, second, third])
        self.assertTrue(any("Assembly parent cycle detected" in item for item in blockers))

    def test_explicit_root_and_valid_parent_chain_are_accepted(self):
        root = instance_row(instance_id="INST-001", parent_instance_id="ROOT")
        child = instance_row(instance_id="INST-002", parent_instance_id="INST-001")
        blockers = VALIDATOR.audit([bom_row()], [root, child])
        self.assertEqual(blockers, [])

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
