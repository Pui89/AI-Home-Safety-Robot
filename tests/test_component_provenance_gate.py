"""Integration tests for all five mandatory component provenance groups."""
from __future__ import annotations
import csv, hashlib, importlib.util, json
from pathlib import Path
import tempfile, unittest
MODULE = Path(__file__).parents[1] / "cad/ai_home_v0_3_component_input/validate_component_package.py"
SPEC = importlib.util.spec_from_file_location("component_package_provenance_validator", MODULE)
VALIDATOR = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(VALIDATOR)
def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write_csv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0])); writer.writeheader(); writer.writerows(rows)
def read_csv(path):
    with path.open(newline="", encoding="utf-8") as stream: return list(csv.DictReader(stream))
class ComponentProvenanceIntegrationTests(unittest.TestCase):
    def make_package(self, root):
        (root / "cad/native").mkdir(parents=True); (root / "cad/neutral").mkdir(parents=True); (root / "evidence").mkdir()
        (root / "manifest.json").write_text(json.dumps({"package_id":"PUI89-AIHOME-COMPONENT-INPUT","package_revision":"test","units":{"length":"mm","mass":"g","angle":"deg"},"release_authorization":False}), encoding="utf-8")
        native=root/"cad/native/part.FCStd"; step=root/"cad/neutral/part.step"; datasheet=root/"evidence/datasheet.pdf"
        native.write_bytes(b"test native CAD"); step.write_bytes(b"test STEP"); datasheet.write_bytes(b"test datasheet")
        ev, comps = [], []
        for cid,mpn in (("CMP-001","TEST-MPN-001"),("CMP-002","TEST-MPN-002")):
            refs=[]
            for i,kind in enumerate(("manufacturer_datasheet","manufacturer_step","lot_country_of_origin","beneficial_ownership","founder_approval"),1):
                eid=f"{cid}-EV-{i}"; refs.append(eid); ext=".step" if kind=="manufacturer_step" else ".pdf"
                f=root/"evidence"/f"{eid}{ext}"; f.write_bytes(f"synthetic {eid}".encode())
                ev.append({"evidence_id":eid,"subject_id":cid,"evidence_type":kind,"issuer":"PUI89 TEST FIXTURE","document_number":eid,"document_revision":"A","document_date":"2026-01-01","document_path":f"evidence/{f.name}","sha256":sha(f),"review_status":"TEST_FIXTURE_ONLY","reviewer":"TEST FIXTURE ONLY","review_date":"2026-01-02","claim_scope":"Synthetic fixture only","source_url":f"https://example.invalid/{eid}","manufacturer":"TEST MANUFACTURER","mpn":mpn,"country_of_origin":"Thailand" if kind=="lot_country_of_origin" else "","manufacturing_site":"Test Factory, Thailand" if kind=="lot_country_of_origin" else "","lot_or_serial":f"TEST-LOT-{cid}" if kind=="lot_country_of_origin" else "","legal_entity":"TEST MANUFACTURER" if kind=="beneficial_ownership" else "","beneficial_owner_chain_json":json.dumps(["TEST HOLDCO — Japan","TEST OPERATING CO — Thailand"]) if kind=="beneficial_ownership" else "","subtier_provenance_chain_json":json.dumps(["TEST MATERIAL SOURCE — Thailand"]) if kind=="beneficial_ownership" else "","as_of_date":"2026-01-01" if kind=="beneficial_ownership" else "","approved_by":"PUI89 TEST FIXTURE" if kind=="founder_approval" else "","approval_reference":"TEST-ONLY-NOT-A-FOUNDER-APPROVAL" if kind=="founder_approval" else "","approved_at_utc":"2026-01-02T00:00:00Z" if kind=="founder_approval" else "","test_fixture_only":"true"})
            comps.append({"component_id":cid,"part_id":cid,"description":"Synthetic fixture","manufacturer":"TEST MANUFACTURER","manufacturer_part_number":mpn,"manufacturer_revision":"A","quantity_per_robot":"1","mass_each_g":"100","dimensions_xyz_mm_json":json.dumps({"x":10,"y":20,"z":30}),"datum_reference":"TEST","actual_country_of_origin":"Thailand","manufacturing_site":"Test Factory, Thailand","ownership_control_result":"NON_CHINA_VERIFIED","subtier_provenance_result":"NON_CHINA_VERIFIED","native_cad_path":"cad/native/part.FCStd","native_cad_sha256":sha(native),"step_path":"cad/neutral/part.step","step_sha256":sha(step),"datasheet_path":"evidence/datasheet.pdf","datasheet_sha256":sha(datasheet),"evidence_ids":";".join(refs),"status":"SUBMITTED_FOR_REVIEW"})
        f=root/"evidence/interface.pdf"; f.write_bytes(b"test interface")
        ev.append({"evidence_id":"IF-EV-001","subject_id":"IF-001","evidence_type":"interface_control","issuer":"PUI89 TEST FIXTURE","document_number":"TEST-IF","document_revision":"A","document_date":"2026-01-01","document_path":"evidence/interface.pdf","sha256":sha(f),"review_status":"TEST_FIXTURE_ONLY","reviewer":"TEST FIXTURE ONLY","review_date":"2026-01-02","claim_scope":"Synthetic interface only","source_url":"https://example.invalid/interface","manufacturer":"","mpn":"","country_of_origin":"","manufacturing_site":"","lot_or_serial":"","legal_entity":"","beneficial_owner_chain_json":"","subtier_provenance_chain_json":"","as_of_date":"","approved_by":"","approval_reference":"","approved_at_utc":"","test_fixture_only":"true"})
        write_csv(root/"component_register.csv",comps); write_csv(root/"evidence_register.csv",ev)
        write_csv(root/"interface_register.csv",[{"interface_id":"IF-001","component_a_id":"CMP-001","component_b_id":"CMP-002","interface_type":"TEST","datum_definition":"TEST","dimensions_tolerance_json":json.dumps({"pitch_mm":10,"tolerance_mm":0.1}),"evidence_ids":"IF-EV-001","status":"SUBMITTED_FOR_REVIEW"}])
    def audit_fixture(self,root): return VALIDATOR.audit(root,allow_test_fixtures=True)
    def test_complete_fixture_groups_are_review_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); self.make_package(root); r=self.audit_fixture(root)
            self.assertEqual(r["status"],"READY_FOR_INDEPENDENT_ENGINEERING_REVIEW",r["blockers"])
            self.assertEqual(r["provenance_required_evidence_groups"],5); self.assertEqual(r["provenance_complete_component_count"],2)
            self.assertFalse(json.loads((root/"manifest.json").read_text())["release_authorization"])
    def test_fixtures_rejected_in_production_mode(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); self.make_package(root); r=VALIDATOR.audit(root)
            self.assertEqual(r["status"],"HOLD"); self.assertTrue(any("TEST_FIXTURE_ONLY evidence cannot enter production" in x for x in r["blockers"]))
    def test_founder_approval_required(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); self.make_package(root); rows=read_csv(root/"component_register.csv")
            rows[0]["evidence_ids"]=";".join(x for x in rows[0]["evidence_ids"].split(";") if not x.endswith("-5")); write_csv(root/"component_register.csv",rows)
            self.assertTrue(any("requires exactly one founder_approval record; found 0" in x for x in self.audit_fixture(root)["blockers"]))
    def test_founder_cannot_be_impersonated(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); self.make_package(root); rows=read_csv(root/"evidence_register.csv")
            next(x for x in rows if x["evidence_type"]=="founder_approval")["approved_by"]="Other Person"; write_csv(root/"evidence_register.csv",rows)
            self.assertTrue(any("test fixture must not impersonate Founder approval" in x for x in self.audit_fixture(root)["blockers"]))
    def test_exact_mpn_must_match(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); self.make_package(root); rows=read_csv(root/"evidence_register.csv")
            next(x for x in rows if x["evidence_type"]=="manufacturer_datasheet")["mpn"]="WRONG"; write_csv(root/"evidence_register.csv",rows)
            self.assertTrue(any("exact MPN mismatch" in x for x in self.audit_fixture(root)["blockers"]))
    def test_lot_site_and_country_required(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); self.make_package(root); rows=read_csv(root/"evidence_register.csv")
            next(x for x in rows if x["evidence_type"]=="lot_country_of_origin")["lot_or_serial"]=""; write_csv(root/"evidence_register.csv",rows)
            self.assertTrue(any("lot_or_serial required" in x for x in self.audit_fixture(root)["blockers"]))
    def test_beneficial_owner_chain_screened(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); self.make_package(root); rows=read_csv(root/"evidence_register.csv")
            next(x for x in rows if x["evidence_type"]=="beneficial_ownership")["beneficial_owner_chain_json"]=json.dumps(["PRC-controlled parent"]); write_csv(root/"evidence_register.csv",rows)
            self.assertTrue(any("China/Hong Kong/Macao ownership/control detected" in x for x in self.audit_fixture(root)["blockers"]))
    def test_subtier_chain_screened(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); self.make_package(root); rows=read_csv(root/"evidence_register.csv")
            next(x for x in rows if x["evidence_type"]=="beneficial_ownership")["subtier_provenance_chain_json"]=json.dumps(["HK-controlled supplier"]); write_csv(root/"evidence_register.csv",rows)
            self.assertTrue(any("China/Hong Kong/Macao sub-tier provenance detected" in x for x in self.audit_fixture(root)["blockers"]))
    def test_chinese_adjectival_ownership_is_blocked(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); self.make_package(root); rows=read_csv(root/"evidence_register.csv")
            next(x for x in rows if x["evidence_type"]=="beneficial_ownership")["beneficial_owner_chain_json"]=json.dumps(["Chinese-controlled parent"]); write_csv(root/"evidence_register.csv",rows)
            self.assertTrue(any("China/Hong Kong/Macao ownership/control detected" in x for x in self.audit_fixture(root)["blockers"]))
    def test_chinese_adjectival_subtier_is_blocked(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); self.make_package(root); rows=read_csv(root/"evidence_register.csv")
            next(x for x in rows if x["evidence_type"]=="beneficial_ownership")["subtier_provenance_chain_json"]=json.dumps(["Chinese-owned supplier"]); write_csv(root/"evidence_register.csv",rows)
            self.assertTrue(any("China/Hong Kong/Macao sub-tier provenance detected" in x for x in self.audit_fixture(root)["blockers"]))
    def test_approval_requires_utc(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); self.make_package(root); rows=read_csv(root/"evidence_register.csv")
            next(x for x in rows if x["evidence_type"]=="founder_approval")["approved_at_utc"]="2026-01-02T07:00:00+07:00"; write_csv(root/"evidence_register.csv",rows)
            self.assertTrue(any("explicit UTC timezone" in x for x in self.audit_fixture(root)["blockers"]))
    def test_evidence_hash_recomputed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); self.make_package(root); rows=read_csv(root/"evidence_register.csv")
            rows[0]["sha256"]="0"*64; write_csv(root/"evidence_register.csv",rows)
            self.assertTrue(any("evidence SHA-256 mismatch" in x for x in self.audit_fixture(root)["blockers"]))
    def test_https_sources_required(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); self.make_package(root); rows=read_csv(root/"evidence_register.csv")
            rows[0]["source_url"]="http://example.invalid"; write_csv(root/"evidence_register.csv",rows)
            self.assertTrue(any("HTTPS source URL required" in x for x in self.audit_fixture(root)["blockers"]))
if __name__=="__main__": unittest.main(verbosity=2)
