import hashlib, json, tempfile, unittest
from pathlib import Path
import cadquery as cq
from cadquery import importers
from build_ai_home_rev_x1_cad import OUT, build_reference_envelope, build_assembly, validate_component, GateError

ROOT=Path(__file__).resolve().parent

class AIHomeRevX1AssemblyTests(unittest.TestCase):
    def evidence_records(self,root,manufacturer="TEST_FIXTURE",mpn="TEST-ONLY"):
        def make(name,content,evidence_type):
            p=root/name; p.write_text(content,encoding="utf-8")
            return {"file":name,"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),
                    "source_url":"https://example.invalid/"+name,"issuer":"PUI89 TEST FIXTURE",
                    "evidence_type":evidence_type,"document_date":"2099-01-01",
                    "manufacturer":manufacturer,"mpn":mpn,"subject":"TEST_FIXTURE_ONLY",
                    "test_fixture_only":True}
        return {
            "datasheet_evidence":make("fixture-datasheet.txt","TEST FIXTURE ONLY","manufacturer_datasheet"),
            "step_evidence":make("fixture-step-evidence.txt","TEST FIXTURE ONLY","manufacturer_step"),
            "origin_evidence":[make("fixture-coo.txt","TEST FIXTURE ONLY","lot_country_of_origin")],
            "ownership_evidence":make("fixture-ownership.txt","TEST FIXTURE ONLY","beneficial_ownership"),
            "approval_evidence":make("fixture-approval.txt","TEST FIXTURE ONLY","founder_approval"),
        }

    @classmethod
    def setUpClass(cls):
        build_reference_envelope()
        cls.step=importers.importStep(str(OUT/"AI_HOME_REV_X1_OWNER_TARGET_ENVELOPE_REFERENCE_ONLY.step"))
        cls.solids=cls.step.solids().vals()

    def test_envelope_one_valid_solid(self):
        self.assertEqual(len(self.solids),1); self.assertTrue(self.solids[0].isValid())

    def test_envelope_exact_dimensions(self):
        bb=self.solids[0].BoundingBox()
        self.assertEqual((bb.xlen,bb.ylen,bb.zlen),(270.0,320.0,304.0))

    def test_global_datums(self):
        bb=self.solids[0].BoundingBox()
        self.assertEqual((bb.xmin,bb.ymin,bb.zmin),(-135.0,-160.0,0.0))

    def test_exact_volume(self):
        self.assertAlmostEqual(self.solids[0].Volume(),270*320*304,places=3)

    def test_step_sha256(self):
        p=OUT/"AI_HOME_REV_X1_OWNER_TARGET_ENVELOPE_REFERENCE_ONLY.step"
        self.assertEqual(len(hashlib.sha256(p.read_bytes()).hexdigest()),64)

    def test_empty_manifest_exports_envelope_only_and_hold(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"manifest.json"; p.write_text(json.dumps({"schema_version":1,"components":[]}))
            r=build_assembly(p)
            self.assertEqual(r["actual_component_count"],0)
            self.assertEqual(r["status"],"ENVELOPE_ONLY_NO_COMPONENTS")
            self.assertEqual(r["release"],"HOLD_NOT_FOR_MANUFACTURE")

    def test_positive_import_test_fixture_only(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); f=root/"fixture.step"
            cq.exporters.export(cq.Workplane("XY").box(10,10,10),str(f))
            item={"id":"TEST_FIXTURE_ONLY","manufacturer":"TEST_FIXTURE","mpn":"TEST-ONLY","country_of_origin":"Japan",
                  "step_file":"fixture.step","step_sha256":hashlib.sha256(f.read_bytes()).hexdigest(),
                  "datasheet":"TEST FIXTURE — NOT A REAL DATASHEET","origin_evidence":["TEST FIXTURE — NOT COO EVIDENCE"],
                  "release_status":"APPROVED_FOR_CAD_ASSEMBLY",
                  "transform_mm_deg":{"x":0,"y":0,"z":5,"rx":0,"ry":0,"rz":0}}
            item.update(self.evidence_records(root,item["manufacturer"],item["mpn"]))
            p=root/"manifest.json"; p.write_text(json.dumps({"schema_version":1,"components":[item]}))
            r=build_assembly(p,allow_test_fixtures=True)
            self.assertEqual(r["actual_component_count"],1)
            self.assertEqual(r["components"][0]["id"],"TEST_FIXTURE_ONLY")

    def test_reject_china_origin(self):
        item={"id":"x","manufacturer":"M","mpn":"P","country_of_origin":"China","step_file":"x.step","step_sha256":"0"*64,
              "datasheet":"d","origin_evidence":["e"],"release_status":"APPROVED_FOR_CAD_ASSEMBLY",
              "transform_mm_deg":{"x":0,"y":0,"z":0,"rx":0,"ry":0,"rz":0}}
        with tempfile.TemporaryDirectory() as td, self.assertRaisesRegex(GateError,"China-origin"): validate_component(item,Path(td),allow_test_fixtures=True)

    def test_reject_china_origin_iso_alpha3_code(self):
        item={"id":"x","manufacturer":"M","mpn":"P","country_of_origin":"CHN","step_file":"x.step","step_sha256":"0"*64,
              "datasheet":"d","origin_evidence":["e"],"release_status":"APPROVED_FOR_CAD_ASSEMBLY",
              "transform_mm_deg":{"x":0,"y":0,"z":0,"rx":0,"ry":0,"rz":0}}
        with tempfile.TemporaryDirectory() as td, self.assertRaisesRegex(GateError,"China-origin"):
            validate_component(item,Path(td))

    def test_reject_hong_kong_and_macao_origin_variants(self):
        for origin in ("HK","HKG","Hong Kong","Hong Kong SAR","MO","MAC","Macao","Macau"):
            item={"id":"x","manufacturer":"M","mpn":"P","country_of_origin":origin,"step_file":"x.step","step_sha256":"0"*64,
                  "datasheet":"d","origin_evidence":["e"],"release_status":"APPROVED_FOR_CAD_ASSEMBLY",
                  "transform_mm_deg":{"x":0,"y":0,"z":0,"rx":0,"ry":0,"rz":0}}
            with self.subTest(origin=origin), tempfile.TemporaryDirectory() as td, self.assertRaisesRegex(GateError,"China-origin"):
                validate_component(item,Path(td))

    def test_reject_china_origin_variants(self):
        item={"id":"x","manufacturer":"M","mpn":"P","country_of_origin":"Made in China","step_file":"x.step","step_sha256":"0"*64,
              "datasheet":"d","origin_evidence":["e"],"release_status":"APPROVED_FOR_CAD_ASSEMBLY",
              "transform_mm_deg":{"x":0,"y":0,"z":0,"rx":0,"ry":0,"rz":0}}
        with tempfile.TemporaryDirectory() as td, self.assertRaisesRegex(GateError,"China-origin"):
            validate_component(item,Path(td))

    def test_reject_step_path_traversal(self):
        item={"id":"x","manufacturer":"M","mpn":"P","country_of_origin":"Japan","step_file":"../outside.step","step_sha256":"0"*64,
              "datasheet":"d","origin_evidence":["e"],"release_status":"APPROVED_FOR_CAD_ASSEMBLY",
              "transform_mm_deg":{"x":0,"y":0,"z":0,"rx":0,"ry":0,"rz":0}}
        with tempfile.TemporaryDirectory() as td, self.assertRaisesRegex(GateError,"path must remain") as ctx:
            item.update(self.evidence_records(Path(td),item["manufacturer"],item["mpn"]))
            validate_component(item,Path(td),allow_test_fixtures=True)

    def test_reject_malformed_transform(self):
        item={"id":"x","manufacturer":"M","mpn":"P","country_of_origin":"Japan","step_file":"x.step","step_sha256":"0"*64,
              "datasheet":"d","origin_evidence":["e"],"release_status":"APPROVED_FOR_CAD_ASSEMBLY",
              "transform_mm_deg":"not-a-map"}
        with tempfile.TemporaryDirectory() as td, self.assertRaisesRegex(GateError,"transform keys"):
            validate_component(item,Path(td),allow_test_fixtures=True)

    def test_reject_duplicate_component_ids(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"manifest.json"
            p.write_text(json.dumps({"schema_version":1,"components":[{"id":"DUP"},{"id":"DUP"}]}))
            with self.assertRaisesRegex(GateError,"Duplicate component id"):
                build_assembly(p)

    def test_reject_unapproved_part(self):
        item={"id":"x","manufacturer":"M","mpn":"P","country_of_origin":"Japan","step_file":"x.step","step_sha256":"0"*64,
              "datasheet":"d","origin_evidence":["e"],"release_status":"HOLD",
              "transform_mm_deg":{"x":0,"y":0,"z":0,"rx":0,"ry":0,"rz":0}}
        with tempfile.TemporaryDirectory() as td, self.assertRaisesRegex(GateError,"not approved"): validate_component(item,Path(td))

    def test_reject_missing_mpn(self):
        item={"id":"x","manufacturer":"M","country_of_origin":"Japan","step_file":"x.step","step_sha256":"0"*64,
              "datasheet":"d","origin_evidence":["e"],"release_status":"APPROVED_FOR_CAD_ASSEMBLY",
              "transform_mm_deg":{"x":0,"y":0,"z":0,"rx":0,"ry":0,"rz":0}}
        with tempfile.TemporaryDirectory() as td, self.assertRaisesRegex(GateError,"mpn"): validate_component(item,Path(td))

    def test_reject_hash_mismatch(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); f=root/"part.step"; cq.exporters.export(cq.Workplane("XY").box(10,10,10),str(f))
            item={"id":"x","manufacturer":"M","mpn":"P","country_of_origin":"Japan","step_file":"part.step","step_sha256":"0"*64,
                  "datasheet":"d","origin_evidence":["e"],"release_status":"APPROVED_FOR_CAD_ASSEMBLY",
                  "transform_mm_deg":{"x":0,"y":0,"z":5,"rx":0,"ry":0,"rz":0}}
            item.update(self.evidence_records(root,item["manufacturer"],item["mpn"]))
            with self.assertRaisesRegex(GateError,"STEP SHA-256 mismatch"): validate_component(item,root,allow_test_fixtures=True)

    def test_reject_tampered_supplier_evidence(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); f=root/"part.step"
            cq.exporters.export(cq.Workplane("XY").box(10,10,10),str(f))
            item={"id":"x","manufacturer":"M","mpn":"P","country_of_origin":"Japan","step_file":"part.step",
                  "step_sha256":hashlib.sha256(f.read_bytes()).hexdigest(),"release_status":"APPROVED_FOR_CAD_ASSEMBLY",
                  "transform_mm_deg":{"x":0,"y":0,"z":5,"rx":0,"ry":0,"rz":0}}
            item.update(self.evidence_records(root,item["manufacturer"],item["mpn"]))
            (root/"fixture-coo.txt").write_text("ALTERED AFTER HASHING",encoding="utf-8")
            with self.assertRaisesRegex(GateError,"evidence SHA-256 mismatch"):
                validate_component(item,root,allow_test_fixtures=True)

    def test_reject_out_of_envelope(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); f=root/"part.step"; cq.exporters.export(cq.Workplane("XY").box(20,20,20),str(f))
            item={"id":"x","manufacturer":"M","mpn":"P","country_of_origin":"Japan","step_file":"part.step",
                  "step_sha256":hashlib.sha256(f.read_bytes()).hexdigest(),"datasheet":"d","origin_evidence":["e"],
                  "release_status":"APPROVED_FOR_CAD_ASSEMBLY",
                  "transform_mm_deg":{"x":140,"y":0,"z":10,"rx":0,"ry":0,"rz":0}}
            item.update(self.evidence_records(root,item["manufacturer"],item["mpn"]))
            p=root/"manifest.json"; p.write_text(json.dumps({"schema_version":1,"components":[item]}))
            with self.assertRaisesRegex(GateError,"exceeds owner target envelope"): build_assembly(p,allow_test_fixtures=True)

    def test_freecad_macro_uses_shared_provenance_gate(self):
        s=(ROOT.parent/"ai_home_rev_x1_freecad"/"AI_HOME_REV_X1_NATIVE_FOUNDATION.FCMacro").read_text()
        gate=(ROOT.parent/"ai_home_rev_x1_cad_v0_2"/"component_provenance_gate.py").read_text()
        self.assertIn("APPROVED_FOR_CAD_ASSEMBLY",s); self.assertIn("STEP hash mismatch",s)
        self.assertIn("CountryOfOrigin",s); self.assertIn("saveAs(fcstd_path)",s)
        self.assertIn("verify_component_evidence",s)
        self.assertIn("beneficial_ownership",gate); self.assertIn("PUI89 Founder",gate)

    def test_shared_gate_rejects_prc_controlled_territory_codes(self):
        s=(ROOT.parent/"ai_home_rev_x1_cad_v0_2"/"component_provenance_gate.py").read_text()
        for token in ('["hkg"]','["hk"]','["mo"]','["mac"]',
                      '"hong" in n and "kong" in n','"macao" in n or "macau" in n','"chn" in n'):
            with self.subTest(token=token): self.assertIn(token,s)

    def test_freecad_macro_keeps_hold(self):
        s=(ROOT.parent/"ai_home_rev_x1_freecad"/"AI_HOME_REV_X1_NATIVE_FOUNDATION.FCMacro").read_text()
        self.assertIn("HOLD_NOT_FOR_MANUFACTURE",s); self.assertIn("manufacturing_approved",s)

    def test_report_does_not_claim_native_fcstd(self):
        r=build_reference_envelope()
        self.assertEqual(r["native_fcstd"],"NOT_GENERATED")

    def test_report_keeps_reference_scope(self):
        r=build_reference_envelope()
        self.assertEqual(r["status"],"REFERENCE_ENVELOPE_ONLY")

if __name__=="__main__": unittest.main(verbosity=2)
