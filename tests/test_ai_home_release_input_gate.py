"""Regression tests for the AI HOME CAD/BOM evidence gate."""
from __future__ import annotations

import importlib.util
from pathlib import Path
import unittest

MODULE_PATH = Path(__file__).parents[1] / "cad/ai_home_v0_2/validate_cad_release_inputs.py"
SPEC = importlib.util.spec_from_file_location("ai_home_release_input_gate", MODULE_PATH)
GATE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(GATE)


def valid_bom_row():
    return {
        "line_id": "BOM-001",
        "part_id": "PART-001",
        "description": "Verified sample component",
        "part_class": "PURCHASED_COMPONENT",
        "quantity_per_parent": "1",
        "manufacturer": "Example Manufacturer",
        "manufacturer_part_number": "PN-001",
        "material_grade": "6061-T6",
        "manufacturing_process": "CNC machining",
        "mass_each_g": "125.5",
        "actual_country_of_origin": "Thailand",
        "manufacturing_site": "Verified site, Thailand",
        "ownership_screen": "NON_CHINA_VERIFIED",
        "source_evidence_url": "https://example.com/datasheet",
        "sha256": "a" * 64,
        "status": "APPROVED",
    }


def valid_instance_row():
    return {
        "instance_id": "INST-001",
        "assembly_id": "ASSY-001",
        "parent_instance_id": "ROOT",
        "parent_instance_id": "ROOT",
        "part_id": "PART-001",
        "instance_quantity": "1",
        "installation_location": "Lower chassis",
        "orientation_or_datum": "Datum A/B/C",
        "source_cad_ref": "CAD:PART-001",
        "status": "APPROVED",
    }


class ReleaseInputGateTests(unittest.TestCase):
    def test_complete_non_china_records_clear_input_gate_only(self):
        blockers = GATE.audit([valid_bom_row()], [valid_instance_row()])
        self.assertEqual([], blockers)

    def test_china_origin_is_blocked(self):
        bom = valid_bom_row()
        bom["actual_country_of_origin"] = "China"
        blockers = GATE.audit([bom], [valid_instance_row()])
        self.assertTrue(any("China-origin" in item for item in blockers))

    def test_unverified_ownership_is_blocked(self):
        bom = valid_bom_row()
        bom["ownership_screen"] = "PENDING"
        blockers = GATE.audit([bom], [valid_instance_row()])
        self.assertTrue(any("NON_CHINA_VERIFIED" in item for item in blockers))

    def test_non_positive_non_numeric_or_non_finite_mass_is_blocked(self):
        for mass in ("0", "-1", "unknown", "NaN", "Infinity", "-Infinity"):
            with self.subTest(mass=mass):
                bom = valid_bom_row()
                bom["mass_each_g"] = mass
                blockers = GATE.audit([bom], [valid_instance_row()])
                self.assertTrue(any("mass_each_g" in item for item in blockers))

    def test_non_finite_quantities_are_blocked(self):
        for quantity in ("NaN", "Infinity", "-Infinity"):
            with self.subTest(quantity=quantity):
                bom = valid_bom_row()
                bom["quantity_per_parent"] = quantity
                blockers = GATE.audit([bom], [valid_instance_row()])
                self.assertTrue(any("quantity_per_parent" in item for item in blockers))

    def test_empty_bom_or_instance_register_is_blocked(self):
        self.assertTrue(any("BOM contains no data rows" in item
                            for item in GATE.audit([], [valid_instance_row()])))
        self.assertTrue(any("instance register contains no data rows" in item
                            for item in GATE.audit([valid_bom_row()], [])))

    def test_malformed_https_authority_is_rejected(self):
        bom = valid_bom_row()
        bom["source_evidence_url"] = "https://[malformed/datasheet"
        blockers = GATE.audit([bom], [valid_instance_row()])
        self.assertTrue(any("valid HTTPS URL" in item for item in blockers))

    def test_invalid_or_missing_sha256_is_blocked(self):
        for digest in ("not-a-hash", ""):
            with self.subTest(digest=digest):
                bom = valid_bom_row()
                bom["sha256"] = digest
                blockers = GATE.audit([bom], [valid_instance_row()])
                self.assertTrue(any("sha256" in item for item in blockers))

    def test_duplicate_bom_line_id_is_blocked(self):
        first = valid_bom_row()
        second = valid_bom_row()
        second["line_id"] = first["line_id"]
        second["part_id"] = "PART-002"
        blockers = GATE.audit([first, second], [valid_instance_row()])
        self.assertTrue(any("line_id" in item for item in blockers))

    def test_fractional_quantities_are_blocked(self):
        bom = valid_bom_row()
        bom["quantity_per_parent"] = "1.5"
        instance = valid_instance_row()
        instance["instance_quantity"] = "0.5"
        blockers = GATE.audit([bom], [instance])
        self.assertTrue(any("quantity_per_parent" in item for item in blockers))
        self.assertTrue(any("instance_quantity" in item for item in blockers))

    def test_placeholder_and_unapproved_rows_are_blocked(self):
        bom = valid_bom_row()
        bom["part_class"] = "SUBSYSTEM_PLACEHOLDER"
        bom["status"] = "HOLD"
        blockers = GATE.audit([bom], [valid_instance_row()])
        self.assertTrue(any("placeholder" in item for item in blockers))
        self.assertTrue(any("status" in item for item in blockers))

    def test_instance_must_resolve_to_bom_part(self):
        instance = valid_instance_row()
        instance["part_id"] = "PART-DOES-NOT-EXIST"
        blockers = GATE.audit([valid_bom_row()], [instance])
        self.assertTrue(any("does not resolve" in item for item in blockers))


if __name__ == "__main__":
    unittest.main()
