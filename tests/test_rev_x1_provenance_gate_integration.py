import json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class ProvenanceGateIntegrationTests(unittest.TestCase):
    def test_cadquery_and_freecad_share_gate(self):
        cq=(ROOT/"cad/ai_home_rev_x1_cad_v0_2/build_ai_home_rev_x1_cad.py").read_text()
        fc=(ROOT/"cad/ai_home_rev_x1_freecad/AI_HOME_REV_X1_NATIVE_FOUNDATION.FCMacro").read_text()
        self.assertIn("verify_component_evidence",cq); self.assertIn("verify_component_evidence",fc)
        self.assertIn("allow_test_fixtures=False",fc)
    def test_founder_approval_is_required(self):
        gate=(ROOT/"cad/ai_home_rev_x1_cad_v0_2/component_provenance_gate.py").read_text()
        self.assertIn("PUI89 Founder",gate); self.assertIn("approval_reference",gate)
    def test_empty_manifest_is_preserved(self):
        data=json.loads((ROOT/"cad/ai_home_rev_x1_cad_v0_2/assembly_manifest.json").read_text())
        self.assertEqual(data["components"],[])
if __name__=="__main__": unittest.main(verbosity=2)
