import hashlib, json, tempfile, unittest
from pathlib import Path
import cadquery as cq
from cadquery import importers
from build_ai_home_rev_x1_cad import OUT, build_reference_envelope, build_assembly, validate_component, GateError

ROOT=Path(__file__).resolve().parent

def attach_verified_test_evidence(item,root):
    datasheet=root/"test-datasheet.pdf"; datasheet.write_bytes(b"synthetic datasheet fixture")
    origin=root/"test-origin.pdf"; origin.write_bytes(b"synthetic COO evidence fixture")
    item.update({
        "manufacturer_control_country":"Japan",
        "coo_verified":True,
        "ownership_control_verified":True,
        "datasheet":datasheet.name,
        "datasheet_sha256":hashlib.sha256(datasheet.read_bytes()).hexdigest(),
        "origin_evidence":[{"file":origin.name,"sha256":hashlib.sha256(origin.read_bytes()).hexdigest()}],
    })
    return item

class AIHomeRevX1AssemblyTests(unittest.TestCase):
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
                  "datasheet":"placeholder","datasheet_sha256":"placeholder","origin_evidence":[],"manufacturer_control_country":"Japan","coo_verified":True,"ownership_control_verified":True,
                  "release_status":"APPROVED_FOR_CAD_ASSEMBLY",
                  "transform_mm_deg":{"x":0,"y":0,"z":5,"rx":0,"ry":0,"rz":0}}
            attach_verified_test_evidence(item,root)
            p=root/"manifest.json"; p.write_text(json.dumps({"schema_version":1,"components":[item]}))
            r=build_assembly(p)
            self.assertEqual(r["actual_component_count"],1)
            self.assertEqual(r["components"][0]["id"],"TEST_FIXTURE_ONLY")

    def test_reject_china_origin(self):
        item={"id":"x","manufacturer":"M","mpn":"P","country_of_origin":"China","step_file":"x.step","step_sha256":"0"*64,
              "datasheet":"d","origin_evidence":["e"],"manufacturer_control_country":"Japan","coo_verified":True,"ownership_control_verified":True,"datasheet_sha256":"0"*64,"release_status":"APPROVED_FOR_CAD_ASSEMBLY",
              "transform_mm_deg":{"x":0,"y":0,"z":0,"rx":0,"ry":0,"rz":0}}
        with tempfile.TemporaryDirectory() as td:
            item["manufacturer_control_country"]="Japan"
            with self.assertRaisesRegex(GateError,"China-origin"): validate_component(item,Path(td))

    def test_reject_unapproved_part(self):
        item={"id":"x","manufacturer":"M","mpn":"P","country_of_origin":"Japan","step_file":"x.step","step_sha256":"0"*64,
              "datasheet":"d","origin_evidence":["e"],"release_status":"HOLD",
              "transform_mm_deg":{"x":0,"y":0,"z":0,"rx":0,"ry":0,"rz":0}}
        with tempfile.TemporaryDirectory() as td, self.assertRaisesRegex(GateError,"not approved"): validate_component(item,Path(td))

    def test_reject_missing_mpn(self):
        item={"id":"x","manufacturer":"M","country_of_origin":"Japan","manufacturer_control_country":"Japan","step_file":"x.step","step_sha256":"0"*64,
              "datasheet":"d","origin_evidence":["e"],"release_status":"APPROVED_FOR_CAD_ASSEMBLY",
              "transform_mm_deg":{"x":0,"y":0,"z":0,"rx":0,"ry":0,"rz":0}}
        with tempfile.TemporaryDirectory() as td, self.assertRaisesRegex(GateError,"mpn"): validate_component(item,Path(td))

    def test_reject_hash_mismatch(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); f=root/"part.step"; cq.exporters.export(cq.Workplane("XY").box(10,10,10),str(f))
            item={"id":"x","manufacturer":"M","mpn":"P","country_of_origin":"Japan","step_file":"part.step","step_sha256":"0"*64,
                  "datasheet":"d","origin_evidence":["e"],"release_status":"APPROVED_FOR_CAD_ASSEMBLY",
                  "transform_mm_deg":{"x":0,"y":0,"z":5,"rx":0,"ry":0,"rz":0}}
            attach_verified_test_evidence(item,root)
            with self.assertRaisesRegex(GateError,"STEP SHA-256 mismatch"): validate_component(item,root)

    def test_reject_out_of_envelope(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); f=root/"part.step"; cq.exporters.export(cq.Workplane("XY").box(20,20,20),str(f))
            item={"id":"x","manufacturer":"M","mpn":"P","country_of_origin":"Japan","step_file":"part.step",
                  "step_sha256":hashlib.sha256(f.read_bytes()).hexdigest(),"datasheet":"d","origin_evidence":["e"],
                  "release_status":"APPROVED_FOR_CAD_ASSEMBLY",
                  "transform_mm_deg":{"x":140,"y":0,"z":10,"rx":0,"ry":0,"rz":0}}
            attach_verified_test_evidence(item,root)
            p=root/"manifest.json"; p.write_text(json.dumps({"schema_version":1,"components":[item]}))
            with self.assertRaisesRegex(GateError,"exceeds owner target envelope"): build_assembly(p)

    def _verified_component_record(self,root,control="Japan"):
        step=root/"verified.step"; cq.exporters.export(cq.Workplane("XY").box(10,10,10),str(step))
        item={"id":"FIXTURE_ONLY","manufacturer":"TEST","mpn":"TEST-ONLY","country_of_origin":"Japan",
              "manufacturer_control_country":control,"coo_verified":True,"ownership_control_verified":True,
              "step_file":step.name,"step_sha256":hashlib.sha256(step.read_bytes()).hexdigest(),
              "datasheet":"datasheet.pdf","datasheet_sha256":"","origin_evidence":[],
              "release_status":"APPROVED_FOR_CAD_ASSEMBLY",
              "transform_mm_deg":{"x":0,"y":0,"z":5,"rx":0,"ry":0,"rz":0}}
        attach_verified_test_evidence(item,root)
        item["manufacturer_control_country"]=control
        return item

    def test_reject_china_controlled_manufacturer(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); item=self._verified_component_record(root,control="China")
            with self.assertRaisesRegex(GateError,"China-controlled"): validate_component(item,root)

    def test_reject_datasheet_hash_mismatch(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); item=self._verified_component_record(root)
            item["datasheet_sha256"]="0"*64
            with self.assertRaisesRegex(GateError,"datasheet: SHA-256 mismatch"): validate_component(item,root)

    def test_reject_origin_evidence_path_traversal(self):
        with tempfile.TemporaryDirectory() as td, tempfile.TemporaryDirectory() as outside:
            root=Path(td); item=self._verified_component_record(root)
            proof=Path(outside)/"external.pdf"; proof.write_bytes(b"external")
            item["origin_evidence"]=[{"file":str(proof),"sha256":hashlib.sha256(proof.read_bytes()).hexdigest()}]
            with self.assertRaisesRegex(GateError,"escapes manifest directory"): validate_component(item,root)

    def test_reject_boolean_transform_value(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); item=self._verified_component_record(root)
            item["transform_mm_deg"]["x"]=True
            with self.assertRaisesRegex(GateError,"finite numbers"): validate_component(item,root)

    def test_freecad_macro_has_origin_and_hash_gates(self):
        s=(ROOT.parent/"ai_home_rev_x1_freecad"/"AI_HOME_REV_X1_NATIVE_FOUNDATION.FCMacro").read_text()
        self.assertIn("APPROVED_FOR_CAD_ASSEMBLY",s); self.assertIn("STEP hash mismatch",s)
        self.assertIn("CountryOfOrigin",s); self.assertIn("saveAs(fcstd_path)",s)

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
