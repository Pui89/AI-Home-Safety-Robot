"""Integration tests for all five mandatory component provenance groups."""
from __future__ import annotations
import csv
import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

MODULE = Path(__file__).parents[1] / "cad/ai_home_v0_3_component_input/validate_component_package.py"
SPEC = importlib.util.spec_from_file_location("component_package_provenance_validator", MODULE)
VALIDATOR = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(VALIDATOR)

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write_csv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

def read_csv(path):
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))

class ComponentProvenanceIntegrationTests(unittest.TestCase):
    def make_package(self, root):
        (root / "cad/native").mkdir(parents=True)
        (root / "cad/neutral").mkdir(parents=True)
        (root / "evidence").mkdir()
        (root / "manifest.json").write_text(json.dumps({
            "package_id": "PUI89-AIHOME-COMPONENT-INPUT",
            "package_revision": "test",
            "units": {"length": "mm", "mass": "g", "angle": "deg"},
            "release_authorization": False,
        }), encoding="utf-8")
        native = root / "cad/native/part.FCStd"
        step = root / "cad/neutral/part.step"
        datasheet = root / "evidence/datasheet.pdf"
        native.write_bytes(b"test native CAD")
        step.write_bytes(b"test STEP")
        datasheet.write_bytes(b"test datasheet")
        evidence_rows, component_rows = [], []
        for cid, part_id, mpn in (("CMP-001", "PART-001", "TEST-MPN-001"), ("CMP-002", "PART-002", "TEST-MPN-002")):
            refs = []
            kinds = (
                "manufacturer_datasheet", "manufacturer_step", "lot_country_of_origin",
                "beneficial_ownership", "founder_approval",
            )
            for index, kind in enumerate(kinds, 1):
                eid = f"{cid}-EV-{index}"
                refs.append(eid)
                suffix = ".step" if kind == "manufacturer_step" else ".pdf"
                evidence_file = root / "evidence" / f"{eid}{suffix}"
                evidence_file.write_bytes(f"synthetic fixture bytes {eid}".encode())
                evidence_rows.append({
                    "evidence_id": eid, "subject_id": cid, "evidence_type": kind,
                    "issuer": "PUI89 TEST FIXTURE", "document_number": f"TEST-{eid}",
                    "document_revision": "A", "document_date": "2026-01-01",
                    "document_path": f"evidence/{evidence_file.name}", "sha256": sha(evidence_file),
                    "review_status": "TEST_FIXTURE_ONLY", "reviewer": "TEST FIXTURE ONLY",
                    "review_date": "2026-01-02", "claim_scope": "Synthetic fixture only",
                    "source_url": f"https://example.invalid/{eid}",
                    "manufacturer": "TEST MANUFACTURER", "mpn": mpn,
                    "country_of_origin": "Thailand" if kind == "lot_country_of_origin" else "",
                    "manufacturing_site": "Test Factory, Thailand" if kind == "lot_country_of_origin" else "",
                    "lot_or_serial": f"TEST-LOT-{cid}" if kind == "lot_country_of_origin" else "",
                    "legal_entity": "TEST MANUFACTURER" if kind == "beneficial_ownership" else "",
                    "beneficial_owner_chain_json": json.dumps([{"legal_entity":"TEST HOLDCO","jurisdiction":"Japan","ownership_percent":100.0,"control_basis":"direct equity","evidence_reference":"TEST-OWNER-001"}]) if kind == "beneficial_ownership" else "",
                    "subtier_provenance_chain_json": json.dumps([{"entity":"TEST MATERIAL SOURCE","jurisdiction":"Thailand","material_or_service":"raw material supplier","evidence_reference":"TEST-SUBTIER-001"}]) if kind == "beneficial_ownership" else "",
                    "as_of_date": "2026-01-01" if kind == "beneficial_ownership" else "",
                    "approved_by": "PUI89 TEST FIXTURE" if kind == "founder_approval" else "",
                    "approval_reference": "TEST-ONLY-NOT-A-FOUNDER-APPROVAL" if kind == "founder_approval" else "",
                    "approved_at_utc": "2026-01-02T00:00:00Z" if kind == "founder_approval" else "",
                    "test_fixture_only": "true",
                })
            component_rows.append({
                "component_id": cid, "part_id": part_id, "description": "Synthetic component fixture",
                "manufacturer": "TEST MANUFACTURER", "manufacturer_part_number": mpn,
                "manufacturer_revision": "A", "quantity_per_robot": "1", "mass_each_g": "100",
                "dimensions_xyz_mm_json": json.dumps({"x": 10, "y": 20, "z": 30}),
                "datum_reference": "TEST DATUM", "actual_country_of_origin": "Thailand",
                "manufacturing_site": "Test Factory, Thailand", "ownership_control_result": "NON_CHINA_VERIFIED",
                "subtier_provenance_result": "NON_CHINA_VERIFIED", "native_cad_path": "cad/native/part.FCStd",
                "native_cad_sha256": sha(native), "step_path": "cad/neutral/part.step", "step_sha256": sha(step),
                "datasheet_path": "evidence/datasheet.pdf", "datasheet_sha256": sha(datasheet),
                "evidence_ids": ";".join(refs), "status": "SUBMITTED_FOR_REVIEW",
            })
        interface_file = root / "evidence/interface.pdf"
        interface_file.write_bytes(b"test interface")
        evidence_rows.append({
            "evidence_id": "IF-EV-001", "subject_id": "IF-001", "evidence_type": "interface_control",
            "issuer": "PUI89 TEST FIXTURE", "document_number": "TEST-IF",
            "document_revision": "A", "document_date": "2026-01-01",
            "document_path": "evidence/interface.pdf", "sha256": sha(interface_file),
            "review_status": "TEST_FIXTURE_ONLY", "reviewer": "TEST FIXTURE ONLY",
            "review_date": "2026-01-02", "claim_scope": "Synthetic interface only",
            "source_url": "https://example.invalid/interface", "manufacturer": "", "mpn": "",
            "country_of_origin": "", "manufacturing_site": "", "lot_or_serial": "",
            "legal_entity": "", "beneficial_owner_chain_json": "", "subtier_provenance_chain_json": "",
            "as_of_date": "", "approved_by": "", "approval_reference": "",
            "approved_at_utc": "", "test_fixture_only": "true",
        })
        write_csv(root / "component_register.csv", component_rows)
        write_csv(root / "evidence_register.csv", evidence_rows)
        write_csv(root / "interface_register.csv", [{
            "interface_id": "IF-001", "component_a_id": "CMP-001", "component_b_id": "CMP-002",
            "interface_type": "TEST FIXTURE", "datum_definition": "TEST DATUM",
            "dimensions_tolerance_json": json.dumps({"pitch_mm": 10, "tolerance_mm": 0.1}),
            "evidence_ids": "IF-EV-001", "status": "SUBMITTED_FOR_REVIEW",
        }])

    def run_audit(self, root):
        return VALIDATOR.audit(root, allow_test_fixtures=True)

    def test_five_complete_fixture_groups_are_review_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            result = self.run_audit(root)
            self.assertEqual(result["status"], "READY_FOR_INDEPENDENT_ENGINEERING_REVIEW", result["blockers"])
            self.assertEqual(result["provenance_required_evidence_groups"], 5)
            self.assertEqual(result["provenance_complete_component_count"], 2)
            self.assertFalse(json.loads((root / "manifest.json").read_text())["release_authorization"])

    def test_test_fixtures_are_rejected_by_production_mode(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            result = VALIDATOR.audit(root)
            self.assertEqual(result["status"], "HOLD")
            self.assertTrue(any("TEST_FIXTURE_ONLY evidence cannot enter production" in item for item in result["blockers"]))

    def test_founder_approval_group_is_mandatory(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            rows = read_csv(root / "component_register.csv")
            rows[0]["evidence_ids"] = ";".join(x for x in rows[0]["evidence_ids"].split(";") if not x.endswith("-5"))
            write_csv(root / "component_register.csv", rows)
            result = self.run_audit(root)
            self.assertTrue(any("requires exactly one founder_approval record; found 0" in item for item in result["blockers"]))

    def test_founder_approval_must_not_be_impersonated(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            rows = read_csv(root / "evidence_register.csv")
            next(x for x in rows if x["evidence_type"] == "founder_approval")["approved_by"] = "Other Person"
            write_csv(root / "evidence_register.csv", rows)
            result = self.run_audit(root)
            self.assertTrue(any("test fixture must not impersonate Founder approval" in item for item in result["blockers"]))

    def test_exact_manufacturer_and_mpn_must_match_every_evidence_group(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            rows = read_csv(root / "evidence_register.csv")
            next(x for x in rows if x["evidence_type"] == "manufacturer_datasheet")["mpn"] = "WRONG-MPN"
            write_csv(root / "evidence_register.csv", rows)
            result = self.run_audit(root)
            self.assertTrue(any("exact MPN mismatch" in item for item in result["blockers"]))

    def test_origin_evidence_requires_actual_site_and_lot(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            rows = read_csv(root / "evidence_register.csv")
            next(x for x in rows if x["evidence_type"] == "lot_country_of_origin")["lot_or_serial"] = ""
            write_csv(root / "evidence_register.csv", rows)
            result = self.run_audit(root)
            self.assertTrue(any("lot_or_serial required" in item for item in result["blockers"]))

    def test_beneficial_owner_chain_is_screened_for_prohibited_control(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            rows = read_csv(root / "evidence_register.csv")
            next(x for x in rows if x["evidence_type"] == "beneficial_ownership")["beneficial_owner_chain_json"] = json.dumps([{"legal_entity":"PRC-controlled parent","jurisdiction":"PRC","ownership_percent":100.0,"control_basis":"direct equity","evidence_reference":"TEST-OWNER-PRC"}])
            write_csv(root / "evidence_register.csv", rows)
            result = self.run_audit(root)
            self.assertTrue(any("China/Hong Kong/Macao ownership/control detected" in item for item in result["blockers"]))

    def test_subtier_chain_is_screened_for_prohibited_origin(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            rows = read_csv(root / "evidence_register.csv")
            next(x for x in rows if x["evidence_type"] == "beneficial_ownership")["subtier_provenance_chain_json"] = json.dumps([{"entity":"HK-controlled upstream supplier","jurisdiction":"Hong Kong","material_or_service":"upstream material","evidence_reference":"TEST-SUBTIER-HK"}])
            write_csv(root / "evidence_register.csv", rows)
            result = self.run_audit(root)
            self.assertTrue(any("China/Hong Kong/Macao sub-tier provenance detected" in item for item in result["blockers"]))

    def test_founder_approval_timestamp_must_be_utc(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            rows = read_csv(root / "evidence_register.csv")
            next(x for x in rows if x["evidence_type"] == "founder_approval")["approved_at_utc"] = "2026-01-02T07:00:00+07:00"
            write_csv(root / "evidence_register.csv", rows)
            result = self.run_audit(root)
            self.assertTrue(any("explicit UTC timezone" in item for item in result["blockers"]))

    def test_evidence_sha256_is_recomputed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            rows = read_csv(root / "evidence_register.csv")
            rows[0]["sha256"] = "0" * 64
            write_csv(root / "evidence_register.csv", rows)
            result = self.run_audit(root)
            self.assertTrue(any("evidence SHA-256 mismatch" in item for item in result["blockers"]))

    def test_evidence_source_must_be_https(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            rows = read_csv(root / "evidence_register.csv")
            rows[0]["source_url"] = "http://example.invalid/not-secure"
            write_csv(root / "evidence_register.csv", rows)
            result = self.run_audit(root)
            self.assertTrue(any("valid HTTPS source URL with hostname required" in item for item in result["blockers"]))

    def test_step_evidence_must_have_step_extension(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            rows = read_csv(root / "evidence_register.csv")
            next(x for x in rows if x["evidence_type"] == "manufacturer_step")["document_path"] = "evidence/datasheet.pdf"
            write_csv(root / "evidence_register.csv", rows)
            result = self.run_audit(root)
            self.assertTrue(any("file extension does not match evidence type" in item for item in result["blockers"]))


    def test_test_fixture_flag_must_be_explicit(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            rows = read_csv(root / "evidence_register.csv")
            rows[0]["test_fixture_only"] = ""
            write_csv(root / "evidence_register.csv", rows)
            result = self.run_audit(root)
            self.assertTrue(any("test_fixture_only must be explicitly true or false" in item for item in result["blockers"]))

    def test_origin_site_must_match_component_register(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            rows = read_csv(root / "evidence_register.csv")
            next(x for x in rows if x["evidence_type"] == "lot_country_of_origin")["manufacturing_site"] = "Different Factory, Thailand"
            write_csv(root / "evidence_register.csv", rows)
            result = self.run_audit(root)
            self.assertTrue(any("manufacturing site evidence does not match component register" in item for item in result["blockers"]))

    def test_chinese_controlled_beneficial_owner_is_prohibited(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            rows = read_csv(root / "evidence_register.csv")
            next(x for x in rows if x["evidence_type"] == "beneficial_ownership")["beneficial_owner_chain_json"] = json.dumps([{"legal_entity":"Chinese-controlled parent","jurisdiction":"Japan","ownership_percent":100.0,"control_basis":"voting control","evidence_reference":"TEST-OWNER-CHINESE"}])
            write_csv(root / "evidence_register.csv", rows)
            result = self.run_audit(root)
            self.assertTrue(any("China/Hong Kong/Macao ownership/control detected" in item for item in result["blockers"]))

    def test_origin_evidence_rejects_hong_kong_and_macao(self):
        for country in ("Hong Kong", "Macao", "Macau", "HK", "MO"):
            with self.subTest(country=country), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                self.make_package(root)
                rows = read_csv(root / "evidence_register.csv")
                origin = next(x for x in rows if x["evidence_type"] == "lot_country_of_origin")
                origin["country_of_origin"] = country
                write_csv(root / "evidence_register.csv", rows)
                components = read_csv(root / "component_register.csv")
                components[0]["actual_country_of_origin"] = country
                write_csv(root / "component_register.csv", components)
                result = self.run_audit(root)
                self.assertTrue(any("prohibited China/Hong Kong/Macao origin" in item for item in result["blockers"]))

    def test_https_url_must_have_a_hostname(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            rows = read_csv(root / "evidence_register.csv")
            rows[0]["source_url"] = "https://"
            write_csv(root / "evidence_register.csv", rows)
            result = self.run_audit(root)
            self.assertTrue(any("valid HTTPS source URL with hostname required" in item for item in result["blockers"]))


    def test_owner_chain_requires_jurisdiction_and_control_basis(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            rows = read_csv(root / "evidence_register.csv")
            next(x for x in rows if x["evidence_type"] == "beneficial_ownership")["beneficial_owner_chain_json"] = json.dumps([{"legal_entity":"Test Owner","jurisdiction":"Japan","ownership_percent":100.0,"evidence_reference":"TEST-OWNER"}])
            write_csv(root / "evidence_register.csv", rows)
            result = self.run_audit(root)
            self.assertTrue(any("each beneficial-owner entry needs" in item for item in result["blockers"]))

    def test_owner_percentage_must_be_between_zero_and_one_hundred(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            rows = read_csv(root / "evidence_register.csv")
            next(x for x in rows if x["evidence_type"] == "beneficial_ownership")["beneficial_owner_chain_json"] = json.dumps([{"legal_entity":"Test Owner","jurisdiction":"Japan","ownership_percent":150.0,"control_basis":"direct equity","evidence_reference":"TEST-OWNER"}])
            write_csv(root / "evidence_register.csv", rows)
            result = self.run_audit(root)
            self.assertTrue(any("ownership_percent must be null or finite 0..100" in item for item in result["blockers"]))

    def test_unknown_country_of_origin_cannot_pass_even_with_matching_fixture_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_package(root)
            components = read_csv(root / "component_register.csv")
            components[0]["actual_country_of_origin"] = "UNKNOWN"
            write_csv(root / "component_register.csv", components)
            evidence = read_csv(root / "evidence_register.csv")
            origin = next(x for x in evidence if x["evidence_type"] == "lot_country_of_origin" and x["subject_id"] == "CMP-001")
            origin["country_of_origin"] = "UNKNOWN"
            write_csv(root / "evidence_register.csv", evidence)
            result = self.run_audit(root)
            self.assertTrue(any("actual_country_of_origin unresolved" in item for item in result["blockers"]))

if __name__ == "__main__":
    unittest.main(verbosity=2)
