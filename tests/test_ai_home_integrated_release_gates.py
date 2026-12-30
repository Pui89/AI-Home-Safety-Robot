import csv, importlib.util, tempfile, unittest
from pathlib import Path
MODULE=Path(__file__).parents[1]/"engineering/one-person-build/audit_integrated_release_gates.py"
spec=importlib.util.spec_from_file_location("gate_audit",MODULE); mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
FIELDS=["gate_id","workstream","required_evidence","verification_method","acceptance_rule","status","evidence_ref","release_effect"]
class IntegratedGateAuditTests(unittest.TestCase):
    def write(self,rows):
        f=tempfile.NamedTemporaryFile("w",newline="",encoding="utf-8",delete=False)
        w=csv.DictWriter(f,fieldnames=FIELDS); w.writeheader(); w.writerows(rows); f.close(); self.addCleanup(Path(f.name).unlink,missing_ok=True); return Path(f.name)
    def row(self,**kw):
        r={k:"valid" for k in FIELDS}; r.update({"gate_id":"G1","status":"HOLD","evidence_ref":""}); r.update(kw); return r
    def test_current_all_hold_matrix_fails_closed(self):
        result=mod.audit(Path(__file__).parents[1]/"engineering/one-person-build/AI_HOME_INTEGRATED_RELEASE_GATE_MATRIX.csv")
        self.assertEqual(result["status"],"HOLD"); self.assertEqual(result["gate_count"],13); self.assertGreater(result["blocker_count"],0)
    def test_pass_without_evidence_is_blocked(self):
        result=mod.audit(self.write([self.row(status="PASS",evidence_ref="")]))
        self.assertTrue(any("PASS requires evidence_ref" in x for x in result["blockers"]))
    def test_unknown_status_is_blocked(self):
        result=mod.audit(self.write([self.row(status="UNKNOWN")]))
        self.assertEqual(result["status"],"HOLD")
    def test_duplicate_gate_id_is_blocked(self):
        result=mod.audit(self.write([self.row(),self.row()]))
        self.assertTrue(any("duplicate gate_id" in x for x in result["blockers"]))
    def test_complete_evidence_reference_can_clear_register_only(self):
        result=mod.audit(self.write([self.row(status="PASS",evidence_ref="https://example.org/evidence.pdf#sha256=abc")]))
        self.assertEqual(result["status"],"PASS_MATRIX_ONLY")
if __name__=="__main__": unittest.main()
