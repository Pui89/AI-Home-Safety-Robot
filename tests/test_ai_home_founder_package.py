"""Unit tests for the AI HOME Founder package consistency gate."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "validate_ai_home_founder_package",
    ROOT / "tools" / "validate_ai_home_founder_package.py",
)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def make_fixture(root: Path):
    for rel in MODULE.REQUIRED_FILES:
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        if rel.endswith(".json"):
            if "power_thermal" in rel:
                path.write_text(
                    '{"status":"TEMPLATE_HOLD","battery":{"nominal_voltage_v":null,"capacity_ah":null,"maximum_continuous_power_w":null}}',
                    encoding="utf-8",
                )
            else:
                path.write_text("{}", encoding="utf-8")
        elif "12_DOMAIN" in rel:
            rows = "".join(
                f"| AIH-Q-{n:02d} | Domain | NOT TESTED | evidence | gate |\n"
                for n in range(1, 13)
            )
            rows = rows.replace("| AIH-Q-03 | Domain | NOT TESTED |", "| AIH-Q-03 | Drive | FAIL |")
            path.write_text(rows, encoding="utf-8")
        else:
            path.write_text("# fixture\n", encoding="utf-8")
    prs = root / "docs/AI_HOME_FOUNDER_PRODUCT_REQUIREMENTS_SPEC_REV_A.md"
    prs.parent.mkdir(parents=True, exist_ok=True)
    ids = []
    for prefix, count in (("HOME-REQ", 13), ("HOME-SAF", 9), ("HOME-CYB", 10)):
        ids.extend(f"| {prefix}-{n:03d} | requirement | evidence | P0 | owner |\n" for n in range(1, count + 1))
    prs.write_text("".join(ids), encoding="utf-8")


class FounderPackageValidatorTests(unittest.TestCase):
    def test_complete_structural_fixture_passes(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            make_fixture(root)
            report = MODULE.validate(root)
            self.assertEqual(report["status"], "PASS_STRUCTURAL_CHECK")
            self.assertEqual(report["qualification_domain_count"], 12)
            self.assertEqual(report["requirement_counts"], {"product": 13, "safety": 9, "cybersecurity": 10})

    def test_missing_source_file_fails(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            make_fixture(root)
            (root / MODULE.REQUIRED_FILES[0]).unlink()
            report = MODULE.validate(root)
            self.assertIn("MISSING_FILE:docs/PRODUCT_REQUIREMENTS.md", report["findings"])

    def test_duplicate_requirement_id_fails(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            make_fixture(root)
            prs = root / "docs/AI_HOME_FOUNDER_PRODUCT_REQUIREMENTS_SPEC_REV_A.md"
            prs.write_text(prs.read_text(encoding="utf-8") + "| HOME-REQ-001 | duplicate | evidence | P0 | owner |\n", encoding="utf-8")
            report = MODULE.validate(root)
            self.assertIn("DUPLICATE_PRODUCT_REQUIREMENT_ID", report["findings"])

    def test_critical_drive_failure_must_remain_visible(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            make_fixture(root)
            matrix = root / "docs/AI_HOME_12_DOMAIN_QUALIFICATION_RELEASE_MATRIX_V1.0.md"
            matrix.write_text(matrix.read_text(encoding="utf-8").replace("| AIH-Q-03 | Drive | FAIL |", "| AIH-Q-03 | Drive | NOT TESTED |"), encoding="utf-8")
            report = MODULE.validate(root)
            self.assertIn("CRITICAL_DRIVE_STOPPING_FAILURE_NOT_RETAINED", report["findings"])

    def test_power_inputs_cannot_be_silently_filled(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            make_fixture(root)
            power = root / "config/ai_home_power_thermal_budget_v1.json"
            power.write_text('{"status":"TEMPLATE_HOLD","battery":{"nominal_voltage_v":24,"capacity_ah":null,"maximum_continuous_power_w":null}}', encoding="utf-8")
            report = MODULE.validate(root)
            self.assertIn("POWER_INPUTS_CHANGED_REQUIRES_EVIDENCE_REVIEW", report["findings"])


if __name__ == "__main__":
    unittest.main()
