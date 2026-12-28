import sys
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from pui89_home.coverage import CoverageVisit, evaluate_floor_coverage


class FloorCoverageTests(unittest.TestCase):
    def areas(self):
        return {"c1": 1.0, "c2": 2.0, "c3": 1.0}

    def visit(self, cell="c1", **changes):
        data = dict(mission_id="mission-1", floor_id="floor-1", cell_id=cell, timestamp_s=10.0,
                    localization_confidence=0.9, pose_valid=True)
        data.update(changes)
        return CoverageVisit(**data)

    def test_all_cells_covered(self):
        report = evaluate_floor_coverage("mission-1", "floor-1", self.areas(),
            [self.visit("c1"), self.visit("c2"), self.visit("c3")], now_s=10.1)
        self.assertEqual(report.status, "COMPLETE")
        self.assertEqual(report.coverage_fraction, 1.0)

    def test_partial_coverage_area_weighted(self):
        report = evaluate_floor_coverage("floor-1", self.areas(),
            [self.visit("c2")], now_s=10.1)
        self.assertEqual(report.coverage_fraction, 0.5)
        self.assertEqual(report.missed_cells, ("c1", "c3"))

    def test_no_coverage(self):
        report = evaluate_floor_coverage("floor-1", self.areas(), [], now_s=10.1)
        self.assertEqual(report.status, "NOT_COVERED")

    def test_wrong_mission_rejected(self):
        report = evaluate_floor_coverage("mission-1", "floor-1", self.areas(),
            [self.visit(mission_id="mission-2")], now_s=10.1)
        self.assertIn("MISSION_ID_MISMATCH", report.rejected_visits[0])

    def test_wrong_floor_rejected(self):
        report = evaluate_floor_coverage("floor-1", self.areas(),
            [self.visit(floor_id="floor-2")], now_s=10.1)
        self.assertIn("FLOOR_ID_MISMATCH", report.rejected_visits[0])

    def test_unknown_cell_rejected(self):
        report = evaluate_floor_coverage("floor-1", self.areas(),
            [self.visit("c99")], now_s=10.1)
        self.assertIn("UNKNOWN_CELL", report.rejected_visits[0])

    def test_invalid_pose_rejected(self):
        report = evaluate_floor_coverage("floor-1", self.areas(),
            [self.visit(pose_valid=False)], now_s=10.1)
        self.assertIn("POSE_NOT_VALID", report.rejected_visits[0])

    def test_stale_visit_rejected(self):
        report = evaluate_floor_coverage("floor-1", self.areas(),
            [self.visit(timestamp_s=1)], now_s=10.1)
        self.assertIn("VISIT_STALE_OR_FUTURE", report.rejected_visits[0])

    def test_future_visit_rejected(self):
        report = evaluate_floor_coverage("floor-1", self.areas(),
            [self.visit(timestamp_s=11)], now_s=10.1)
        self.assertIn("VISIT_STALE_OR_FUTURE", report.rejected_visits[0])

    def test_low_localization_confidence_rejected(self):
        report = evaluate_floor_coverage("floor-1", self.areas(),
            [self.visit(localization_confidence=0.2)], now_s=10.1)
        self.assertIn("LOCALIZATION_NOT_QUALIFIED", report.rejected_visits[0])

    def test_boolean_confidence_rejected(self):
        report = evaluate_floor_coverage("floor-1", self.areas(),
            [self.visit(localization_confidence=True)], now_s=10.1)
        self.assertIn("LOCALIZATION_NOT_QUALIFIED", report.rejected_visits[0])

    def test_boolean_timestamp_rejected(self):
        report = evaluate_floor_coverage("floor-1", self.areas(),
            [self.visit(timestamp_s=True)], now_s=10.1)
        self.assertIn("INVALID_TIMESTAMP", report.rejected_visits[0])

    def test_invalid_cell_area_raises(self):
        with self.assertRaises(ValueError):
            evaluate_floor_coverage("floor-1", {"c1": -1}, [], now_s=10.1)

    def test_fraction_never_claims_unvisited_cells(self):
        report = evaluate_floor_coverage("floor-1", self.areas(),
            [self.visit("c1"), self.visit("c1")], now_s=10.1)
        self.assertEqual(report.coverage_fraction, 0.25)
        self.assertIn("c2", report.missed_cells)

    def test_actuator_authority_false(self):
        report = evaluate_floor_coverage("floor-1", self.areas(), [], now_s=10.1)
        self.assertFalse(report.actuator_authority)


if __name__ == "__main__":
    unittest.main()
