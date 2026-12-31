import hashlib,tempfile,unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'cad'/'ai_home_rev_x1_cad_v0_2'))
from component_provenance_gate import ProvenanceGateError,verify_component_evidence,prohibited_origin

class ComponentProvenanceGateTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(); self.root=Path(self.temp.name)
        self.part={"id":"C-001","manufacturer":"Example Motors Ltd","mpn":"EM-42","country_of_origin":"Japan"}
        self.part.update(self.records())
    def tearDown(self): self.temp.cleanup()
    def record(self,name,kind):
        p=self.root/name; p.write_text("test fixture bytes",encoding="utf-8")
        return {"file":name,"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),
          "source_url":"https://example.invalid/"+name,"issuer":"PUI89 TEST FIXTURE","evidence_type":kind,
          "document_date":"2099-01-01","manufacturer":self.part["manufacturer"],"mpn":self.part["mpn"],
          "subject":"TEST_FIXTURE_ONLY","test_fixture_only":True}
    def records(self):
        return {"datasheet_evidence":self.record("ds.txt","manufacturer_datasheet"),
          "step_evidence":self.record("step-source.txt","manufacturer_step"),
          "origin_evidence":[self.record("coo.txt","lot_country_of_origin")],
          "ownership_evidence":self.record("owner.txt","beneficial_ownership"),
          "approval_evidence":self.record("approval.txt","founder_approval")}
    def test_fixture_records_blocked_by_production_default(self):
        with self.assertRaisesRegex(ProvenanceGateError,"TEST_FIXTURE_ONLY"): verify_component_evidence(self.part,self.root)
    def test_explicit_test_only_mode_accepts_fixture(self):
        result=verify_component_evidence(self.part,self.root,allow_test_fixtures=True)
        self.assertEqual(result["datasheet_evidence"]["evidence_type"],"manufacturer_datasheet")
    def test_missing_founder_approval_blocks(self):
        del self.part["approval_evidence"]
        with self.assertRaisesRegex(ProvenanceGateError,"approval_evidence"): verify_component_evidence(self.part,self.root,True)
    def test_exact_mpn_mismatch_blocks(self):
        self.part["datasheet_evidence"]["mpn"]="EM-43"
        with self.assertRaisesRegex(ProvenanceGateError,"exact MPN mismatch"): verify_component_evidence(self.part,self.root,True)
    def test_evidence_type_mismatch_blocks(self):
        self.part["step_evidence"]["evidence_type"]="manufacturer_datasheet"
        with self.assertRaisesRegex(ProvenanceGateError,"wrong evidence type"): verify_component_evidence(self.part,self.root,True)
    def test_tampered_evidence_hash_blocks(self):
        (self.root/"coo.txt").write_text("tampered",encoding="utf-8")
        with self.assertRaisesRegex(ProvenanceGateError,"SHA-256 mismatch"): verify_component_evidence(self.part,self.root,True)
    def test_china_and_prc_controlled_territories_are_rejected(self):
        for value in ("China","PRC","CN","CHN","Hong Kong","HKG","Macau","Macao","MO","MAC"):
            with self.subTest(value=value): self.assertTrue(prohibited_origin(value))
    def test_non_prohibited_countries_are_not_rejected(self):
        for value in ("Japan","Germany","Thailand","Taiwan"):
            with self.subTest(value=value): self.assertFalse(prohibited_origin(value))

if __name__=="__main__": unittest.main(verbosity=2)
