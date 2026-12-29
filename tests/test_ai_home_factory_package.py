import csv
import tempfile
import unittest
from pathlib import Path

from tools.validate_ai_home_factory_package import audit, FILES, ROOT


class FactoryPackageGateTests(unittest.TestCase):
    def copy_fixture(self, target: Path):
        for key, source in FILES.items():
            dest = target / source.relative_to(ROOT)
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(source.read_bytes())

    def test_current_package_is_structurally_complete_but_held(self):
        result = audit(ROOT)
        self.assertEqual(result["status"], "STRUCTURE_PASS_RELEASE_HOLD")
        self.assertFalse(result["release_authorized"])
        self.assertEqual(result["counts"]["requirements"], 32)
        self.assertEqual(result["counts"]["dvp_tests"], 58)

    def test_duplicate_requirement_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.copy_fixture(root)
            path = root / "docs/factory/AI_HOME_REQUIREMENT_TO_TEST_TRACEABILITY_REV_A.csv"
            rows = list(csv.DictReader(path.open(encoding="utf-8", newline="")))
            rows[-1]["requirement_id"] = rows[0]["requirement_id"]
            with path.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=rows[0].keys())
                writer.writeheader()
                writer.writerows(rows)
            self.assertEqual(audit(root)["status"], "STRUCTURE_FAIL")

    def test_unknown_test_reference_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.copy_fixture(root)
            path = root / "docs/factory/AI_HOME_REQUIREMENT_TO_TEST_TRACEABILITY_REV_A.csv"
            rows = list(csv.DictReader(path.open(encoding="utf-8", newline="")))
            rows[0]["verification_test_ids"] = "T-DOES-NOT-EXIST"
            with path.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=rows[0].keys())
                writer.writeheader()
                writer.writerows(rows)
            self.assertEqual(audit(root)["status"], "STRUCTURE_FAIL")

    def test_fake_test_pass_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.copy_fixture(root)
            path = root / "docs/factory/AI_HOME_DESIGN_VERIFICATION_PLAN_DVP_R_REV_A.csv"
            rows = list(csv.DictReader(path.open(encoding="utf-8", newline="")))
            rows[0]["status"] = "PASS"
            with path.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=rows[0].keys())
                writer.writeheader()
                writer.writerows(rows)
            self.assertEqual(audit(root)["status"], "STRUCTURE_FAIL")

    def test_missing_cad_input_register_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.copy_fixture(root)
            (root / "cad/ai_home_v0_2/CAD_INPUT_CLOSURE_REGISTER.csv").unlink()
            self.assertEqual(audit(root)["status"], "STRUCTURE_FAIL")


    def test_supplier_cannot_be_marked_approved_without_review(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.copy_fixture(root)
            path = root / "docs/factory/AI_HOME_SUPPLIER_ORIGIN_SCREENING_REGISTER_REV_A.csv"
            rows = list(csv.DictReader(path.open(encoding="utf-8", newline="")))
            rows[0]["status"] = "APPROVED"
            with path.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=rows[0].keys())
                writer.writeheader()
                writer.writerows(rows)
            self.assertEqual(audit(root)["status"], "STRUCTURE_FAIL")

    def test_hazard_rating_cannot_be_fabricated(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.copy_fixture(root)
            path = root / "docs/factory/AI_HOME_PRELIMINARY_HAZARD_RISK_REGISTER_REV_A.csv"
            rows = list(csv.DictReader(path.open(encoding="utf-8", newline="")))
            rows[0]["risk_rating"] = "LOW"
            with path.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=rows[0].keys())
                writer.writeheader()
                writer.writerows(rows)
            self.assertEqual(audit(root)["status"], "STRUCTURE_FAIL")


if __name__ == "__main__":
    unittest.main()
