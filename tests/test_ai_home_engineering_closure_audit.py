from __future__ import annotations

import sys
import unittest
from pathlib import Path

CLOSURE_DIR = Path(__file__).resolve().parents[1] / "engineering" / "prototype-1" / "closure"
sys.path.insert(0, str(CLOSURE_DIR))

from audit_engineering_closure import audit


class EngineeringClosureAuditTests(unittest.TestCase):
    def test_current_repository_is_structurally_valid_but_remains_hold(self):
        report = audit()
        self.assertEqual(report["structural_status"], "PASS", report)
        self.assertEqual(report["status"], "HOLD", report)
        self.assertFalse(report["manufacturing_release_authorized"])
        self.assertEqual(report["scope"]["new_function_count"], 95)
        self.assertEqual(report["scope"]["p1_subitem_count"], 31)
        self.assertTrue(report["scope"]["p1_subitem_ids_unique"])
        self.assertEqual(report["scope"]["legacy_function_count"], 0)
        self.assertEqual(report["scope"]["legacy_source_status"], "HOLD_SOURCE_NOT_RECOVERED")
        self.assertEqual(report["interfaces"]["row_count"], 7)
        self.assertEqual(report["bom"]["provenance_intake_rows"], 0)
        self.assertEqual(report["bom"]["placeholder_rows"], 10)
        self.assertEqual(report["physical_evt"]["test_count"], 10)
        self.assertEqual(report["physical_verification_37"]["test_count"], 37)
        self.assertEqual(report["physical_verification_37"]["status_counts"], {"HOLD": 10, "NOT RUN": 27})
        self.assertEqual(report["physical_evt"]["status"], "NOT_RUN")
        self.assertGreater(report["physical_evt"]["linked_pv_reference_count"], 0)
        self.assertGreater(report["physical_evt"]["unique_linked_pv_count"], 0)
        self.assertGreater(report["physical_evt"]["unlinked_source_pv_count"], 0)
        self.assertEqual(report["physical_evt"]["bidirectional_link_integrity"], "PASS")
        self.assertEqual(report["physical_evt"]["bidirectional_link_error_count"], 0)
        self.assertEqual(report["integrated_gates"]["gate_count"], 13)
        self.assertEqual(report["integrated_gates"]["closed_gate_count"], 0)
        self.assertEqual(report["deliverables"]["deliverable_count"], 30)
        self.assertEqual(report["deliverables"]["required_deliverable_count"], 30)
        self.assertEqual(report["deliverables"]["status"], "HOLD")
        self.assertTrue(report["architecture_decision"]["architecture_a_selected_for_development"])
        self.assertTrue(report["architecture_decision"]["architecture_b_retained_as_backup"])
        self.assertFalse(report["architecture_decision"]["production_design_frozen"])
        self.assertEqual(report["architecture_decision"]["wheel_position_ids"], ["WHL-FL", "WHL-FR", "WHL-RL", "WHL-RR"])
        self.assertEqual(report["global_compliance"]["matrix_row_count"], 126)
        self.assertEqual(report["global_compliance"]["market_count"], 9)
        self.assertEqual(report["global_compliance"]["not_assessed_row_count"], 126)
        self.assertEqual(report["global_compliance"]["released_row_count"], 0)
        self.assertFalse(report["global_compliance"]["market_release_authorized"])
        self.assertTrue(report["r04_reference_geometry"]["topology_consistent"])
        self.assertEqual(report["r04_reference_geometry"]["wheel_count"], 4)
        self.assertEqual(report["r04_reference_geometry"]["powered_fixed_wheel_count"], 2)
        self.assertEqual(report["r04_reference_geometry"]["passive_caster_wheel_count"], 2)
        self.assertEqual(report["r04_reference_geometry"]["drive_motor_reference_count"], 2)
        self.assertEqual(report["r04_reference_geometry"]["passive_caster_mount_reference_count"], 2)
        self.assertEqual(report["r04_reference_geometry"]["status"], "REFERENCE_TOPOLOGY_PASS_NOT_PRODUCT_VALIDATION")

    def test_missing_legacy_source_is_a_blocker_not_an_invented_scope(self):
        report = audit()
        self.assertIn(
            "Authoritative Legacy 40 source is not recovered; do not invent or infer its entries.",
            report["blockers"],
        )

    def test_physical_tests_are_not_promoted_to_pass(self):
        report = audit()
        self.assertEqual(report["physical_evt"]["status_counts"], {"NOT_RUN": 10})


if __name__ == "__main__":
    unittest.main()
