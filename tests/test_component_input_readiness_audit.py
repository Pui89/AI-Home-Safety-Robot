"""Tests for actionable component-input readiness reporting."""
from __future__ import annotations

import csv
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "cad/ai_home_v0_3_component_input/audit_component_input_readiness.py"
SPEC = importlib.util.spec_from_file_location("component_input_readiness_audit", MODULE)
AUDIT = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(AUDIT)


class ComponentInputReadinessAuditTests(unittest.TestCase):
    def test_current_empty_controlled_package_is_hold_and_not_release_authorized(self):
        result = AUDIT.report(MODULE.parent)
        self.assertEqual(result["schema"], "pui89.ai-home.component-input-readiness-report.v1")
        self.assertEqual(result["status"], "HOLD")
        self.assertFalse(result["review_readiness_only"])
        self.assertFalse(result["manufacturing_release_authorized"])
        self.assertEqual(result["component_rows"], 0)
        self.assertEqual(result["interface_rows"], 0)
        self.assertEqual(result["evidence_rows"], 0)
        self.assertGreater(result["blocker_count"], 0)
        self.assertTrue(result["work_queue"])

    def test_empty_fixture_reports_all_missing_register_groups(self):
        with tempfile.TemporaryDirectory() as tmp:
            package = Path(tmp)
            (package / "manifest.json").write_text(json.dumps({
                "package_id": "PUI89-AIHOME-COMPONENT-INPUT",
                "package_revision": "test",
                "units": {"length": "mm", "mass": "g", "angle": "deg"},
                "release_authorization": False,
            }), encoding="utf-8")
            headers = {
                "component_register.csv": "component_id,part_id,description,manufacturer,manufacturer_part_number,manufacturer_revision,quantity_per_robot,mass_each_g,dimensions_xyz_mm_json,datum_reference,actual_country_of_origin,manufacturing_site,ownership_control_result,subtier_provenance_result,native_cad_path,native_cad_sha256,step_path,step_sha256,datasheet_path,datasheet_sha256,evidence_ids,status\n",
                "interface_register.csv": "interface_id,component_a_id,component_b_id,interface_type,datum_definition,dimensions_tolerance_json,evidence_ids,status\n",
                "evidence_register.csv": "evidence_id,subject_id,evidence_type,issuer,document_number,document_revision,document_date,document_path,sha256,review_status,reviewer,review_date,claim_scope,source_url,manufacturer,mpn,country_of_origin,manufacturing_site,lot_or_serial,legal_entity,beneficial_owner_chain_json,subtier_provenance_chain_json,as_of_date,approved_by,approval_reference,approved_at_utc,test_fixture_only\n",
            }
            for name, value in headers.items():
                (package / name).write_text(value, encoding="utf-8")
            result = AUDIT.report(package)
        self.assertEqual(result["status"], "HOLD")
        self.assertEqual(result["component_rows"], 0)
        self.assertEqual(result["interface_rows"], 0)
        self.assertEqual(result["evidence_rows"], 0)
        categories = {item["workstream"] for item in result["work_queue"]}
        self.assertIn("PRIMARY_EVIDENCE_AND_PROVENANCE", categories)

    def test_blockers_are_grouped_with_actionable_next_steps(self):
        group = AUDIT.classify("Component CMP-1 provenance gate: missing evidence")
        self.assertEqual(group, "PRIMARY_EVIDENCE_AND_PROVENANCE")
        action = AUDIT.next_action(group)
        self.assertIn("beneficial ownership", action)
        self.assertIn("Founder approval", action)

    def test_test_fixture_or_empty_package_never_authorizes_manufacturing(self):
        result = AUDIT.report(MODULE.parent)
        self.assertFalse(result["manufacturing_release_authorized"])
        self.assertTrue(any("does not authenticate" in item for item in result["limitations"]))


if __name__ == "__main__":
    unittest.main()
