"""Tests for the controlled AI HOME component-input package contract."""
from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

MODULE = Path(__file__).parents[1] / "cad/ai_home_v0_3_component_input/validate_component_package.py"
SPEC = importlib.util.spec_from_file_location("component_package_validator", MODULE)
VALIDATOR = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(VALIDATOR)


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_csv(path: Path, rows: list[dict]) -> None:
    if path.name == "evidence_register.csv":
        for row in rows:
            for column in ["source_url","manufacturer","mpn","country_of_origin","manufacturing_site","lot_or_serial","legal_entity","beneficial_owner_chain_json","subtier_provenance_chain_json","as_of_date","approved_by","approval_reference","approved_at_utc","test_fixture_only"]:
                row.setdefault(column, "")
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]) if rows else [])
        writer.writeheader()
        writer.writerows(rows)


def read_component_rows(root: Path) -> list[dict]:
    with (root / "component_register.csv").open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


class ComponentInputPackageTests(unittest.TestCase):
    def make_package(self, root: Path) -> None:
        (root / "cad/native").mkdir(parents=True)
        (root / "cad/neutral").mkdir(parents=True)
        (root / "evidence").mkdir()
        (root / "manifest.json").write_text(json.dumps({
            "package_id": "PUI89-AIHOME-COMPONENT-INPUT",
            "package_revision": "test",
            "units": {"length": "mm", "mass": "g", "angle": "deg"},
            "release_authorization": False,
        }), encoding="utf-8")
        native, step, datasheet = (
            root / "cad/native/part.FCStd",
            root / "cad/neutral/part.step",
            root / "evidence/datasheet.pdf",
        )
        evidence_files = {
            "EV-001": (root / "evidence/component1.pdf", "CMP-001"),
            "EV-002": (root / "evidence/component2.pdf", "CMP-002"),
            "EV-IF-001": (root / "evidence/interface.pdf", "IF-001"),
        }
        native.write_bytes(b"synthetic test native CAD bytes")
        step.write_bytes(b"synthetic test STEP bytes")
        datasheet.write_bytes(b"synthetic test datasheet bytes")
        for path, _ in evidence_files.values():
            path.write_bytes(b"synthetic test evidence bytes: " + path.name.encode())
        evidence_rows = []
        for index, (eid, (path, subject_id)) in enumerate(evidence_files.items(), 1):
            evidence_rows.append({
                "evidence_id": eid, "subject_id": subject_id,
                "evidence_type": "synthetic_test_evidence", "issuer": "TEST FIXTURE ONLY",
                "document_number": f"TEST-{index:03d}", "document_revision": "A",
                "document_date": "2026-01-01", "document_path": f"evidence/{path.name}",
                "sha256": digest(path), "review_status": "PRIMARY_SOURCE_REVIEWED",
                "reviewer": "TEST FIXTURE ONLY", "review_date": "2026-01-02",
                "claim_scope": "Synthetic test only; not real supplier evidence",
            })
        write_csv(root / "evidence_register.csv", evidence_rows)
        write_csv(root / "component_register.csv", [{
            "component_id": "CMP-001", "part_id": "PART-001",
            "description": "Synthetic test part", "manufacturer": "TEST FIXTURE ONLY",
            "manufacturer_part_number": "TEST-MPN", "manufacturer_revision": "A",
            "quantity_per_robot": "1", "mass_each_g": "100",
            "dimensions_xyz_mm_json": json.dumps({"x": 10, "y": 20, "z": 30}),
            "datum_reference": "TEST DATUM ONLY", "actual_country_of_origin": "Thailand",
            "manufacturing_site": "TEST FIXTURE ONLY",
            "ownership_control_result": "NON_CHINA_VERIFIED",
            "subtier_provenance_result": "NON_CHINA_VERIFIED",
            "native_cad_path": "cad/native/part.FCStd", "native_cad_sha256": digest(native),
            "step_path": "cad/neutral/part.step", "step_sha256": digest(step),
            "datasheet_path": "evidence/datasheet.pdf", "datasheet_sha256": digest(datasheet),
            "evidence_ids": "EV-001", "status": "SUBMITTED_FOR_REVIEW",
        }])
        write_csv(root / "interface_register.csv", [{
            "interface_id": "IF-001", "component_a_id": "CMP-001",
            "component_b_id": "CMP-002", "interface_type": "TEST FIXTURE ONLY",
            "datum_definition": "TEST DATUM ONLY",
            "dimensions_tolerance_json": json.dumps({"pitch_mm": 10, "tolerance_mm": 0.1}),
            "evidence_ids": "EV-IF-001", "status": "SUBMITTED_FOR_REVIEW",
        }])

    def test_empty_template_returns_hold_not_pass(self):
        report = VALIDATOR.audit(MODULE.parent)
        self.assertEqual(report["status"], "HOLD")
        self.assertGreater(report["blocker_count"], 0)

    def test_complete_synthetic_fixture_is_only_ready_for_review(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            # Add the second interface component only in the same fixture package.
            # The component register has one real row; add a second test-only row
            # by cloning it with distinct IDs and files to satisfy interface references.
            rows = read_component_rows(root)
            second = dict(rows[0])
            second.update({"component_id": "CMP-002", "part_id": "PART-002",
                           "manufacturer_part_number": "TEST-MPN-2",
                           "evidence_ids": "EV-002",
                           "native_cad_path": "cad/native/part.FCStd",
                           "step_path": "cad/neutral/part.step"})
            write_csv(root / "component_register.csv", [rows[0], second])
            interface_rows = []
            with (root / "interface_register.csv").open(newline="", encoding="utf-8") as stream:
                interface_rows = list(csv.DictReader(stream))
            interface_rows[0]["evidence_ids"] = "EV-IF-001"
            write_csv(root / "interface_register.csv", interface_rows)
            report = VALIDATOR.audit(root)
            self.assertEqual(report["status"], "HOLD")
            self.assertTrue(any("requires exactly one manufacturer_datasheet record; found 0" in item for item in report["blockers"]))

    def test_duplicate_exact_manufacturer_mpn_revision_is_blocked(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            rows = read_component_rows(root)
            second = dict(rows[0])
            second.update({"component_id": "CMP-002", "part_id": "PART-002",
                           "evidence_ids": "EV-002"})
            write_csv(root / "component_register.csv", [rows[0], second])
            report = VALIDATOR.audit(root)
            self.assertTrue(any("duplicate manufacturer + MPN + revision" in item for item in report["blockers"]))

    def test_component_cannot_reference_another_components_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            rows = read_component_rows(root)
            second = dict(rows[0])
            second.update({"component_id": "CMP-002", "part_id": "PART-002",
                           "manufacturer_part_number": "TEST-MPN-2"})
            write_csv(root / "component_register.csv", [rows[0], second])
            report = VALIDATOR.audit(root)
            self.assertTrue(any("subject_id must match this component_id" in item for item in report["blockers"]))

    def test_interface_cannot_reference_component_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            path = root / "interface_register.csv"
            with path.open(newline="", encoding="utf-8") as stream:
                rows = list(csv.DictReader(stream))
            rows[0]["evidence_ids"] = "EV-001"
            write_csv(path, rows)
            report = VALIDATOR.audit(root)
            self.assertTrue(any("subject_id must match this interface_id" in item for item in report["blockers"]))

    def test_orphan_evidence_subject_is_blocked(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            path = root / "evidence_register.csv"
            with path.open(newline="", encoding="utf-8") as stream:
                rows = list(csv.DictReader(stream))
            rows[0]["subject_id"] = "CMP-DOES-NOT-EXIST"
            write_csv(path, rows)
            report = VALIDATOR.audit(root)
            self.assertTrue(any("subject_id must resolve" in item for item in report["blockers"]))

    def test_missing_interface_register_rows_are_blocked(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            with (root / "interface_register.csv").open("w", newline="", encoding="utf-8") as stream:
                csv.DictWriter(stream, fieldnames=sorted(VALIDATOR.INTERFACE_COLUMNS)).writeheader()
            report = VALIDATOR.audit(root)
            self.assertTrue(any("No component mating-interface" in item for item in report["blockers"]))

    def test_hash_mismatch_is_blocked(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            rows = read_component_rows(root)
            rows[0]["step_sha256"] = "0" * 64
            write_csv(root / "component_register.csv", rows)
            report = VALIDATOR.audit(root)
            self.assertTrue(any("SHA-256 does not match" in item for item in report["blockers"]))

    def test_symlink_path_escape_is_blocked(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            outside = Path(tmp).parent / (Path(tmp).name + "-outside.FCStd")
            outside.write_bytes(b"outside package test data")
            try:
                link = root / "cad/native/escape.FCStd"
                link.symlink_to(outside)
                rows = read_component_rows(root)
                rows[0]["native_cad_path"] = "cad/native/escape.FCStd"
                write_csv(root / "component_register.csv", rows)
                report = VALIDATOR.audit(root)
                self.assertTrue(any("path escapes package root" in item
                                    for item in report["blockers"]))
            finally:
                outside.unlink(missing_ok=True)

    def test_path_traversal_is_blocked(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            rows = read_component_rows(root)
            rows[0]["native_cad_path"] = "../outside.FCStd"
            write_csv(root / "component_register.csv", rows)
            report = VALIDATOR.audit(root)
            self.assertTrue(any("safe package-relative" in item for item in report["blockers"]))

    def test_china_origin_is_blocked(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            rows = read_component_rows(root)
            rows[0]["actual_country_of_origin"] = "PRC"
            write_csv(root / "component_register.csv", rows)
            report = VALIDATOR.audit(root)
            self.assertTrue(any("China-origin" in item for item in report["blockers"]))

    def test_china_origin_aliases_are_blocked(self):
        for country in ("China (PRC)", "China, PRC", "People's Republic of China (PRC)"):
            with self.subTest(country=country), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                self.make_package(root)
                rows = read_component_rows(root)
                rows[0]["actual_country_of_origin"] = country
                write_csv(root / "component_register.csv", rows)
                report = VALIDATOR.audit(root)
                self.assertTrue(any("China-origin component prohibited" in item for item in report["blockers"]))

    def test_empty_or_duplicate_headers_are_input_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            path = root / "component_register.csv"
            path.write_text("component_id,component_id\n", encoding="utf-8")
            with self.assertRaisesRegex(VALIDATOR.PackageInputError, "duplicate header"):
                VALIDATOR.read_csv(path, VALIDATOR.COMPONENT_COLUMNS)

    def test_manifest_must_be_a_json_object(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            (root / "manifest.json").write_text("[]", encoding="utf-8")
            with self.assertRaisesRegex(VALIDATOR.PackageInputError, "top-level value must be a JSON object"):
                VALIDATOR.audit(root)

    def test_interface_dimensions_and_tolerances_must_be_numeric_mm(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            path = root / "interface_register.csv"
            with path.open(newline="", encoding="utf-8") as stream:
                rows = list(csv.DictReader(stream))
            rows[0]["dimensions_tolerance_json"] = json.dumps({"pitch_mm": "ten", "tolerance_mm": 0.1})
            write_csv(path, rows)
            report = VALIDATOR.audit(root)
            self.assertTrue(any("finite numeric millimetre value" in item for item in report["blockers"]))

    def test_duplicate_interface_ids_are_blocked(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            path = root / "interface_register.csv"
            with path.open(newline="", encoding="utf-8") as stream:
                rows = list(csv.DictReader(stream))
            rows.append(dict(rows[0]))
            write_csv(path, rows)
            report = VALIDATOR.audit(root)
            self.assertTrue(any("interface_id missing or duplicated" in item for item in report["blockers"]))


if __name__ == "__main__":
    unittest.main(verbosity=2)
