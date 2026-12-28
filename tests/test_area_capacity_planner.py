import math
import unittest
from tools.area_capacity_planner import plan_floor, plan_building

class AreaCapacityPlannerTests(unittest.TestCase):
    def test_under_target(self): self.assertEqual(plan_floor(120)["robots_for_floor"], 1)
    def test_exact_target(self): self.assertEqual(plan_floor(150)["robots_for_floor"], 1)
    def test_above_target_rounds_up(self): self.assertEqual(plan_floor(150.01)["robots_for_floor"], 2)
    def test_large_single_floor_can_have_multiple_robots(self):
        result = plan_floor(310)
        self.assertEqual(result["robots_for_floor"], 3)
        self.assertEqual(len(result["robot_assignments"]), 3)
        self.assertTrue(all(x["floor_area_allocation_m2"] <= 150 for x in result["robot_assignments"]))
    def test_each_robot_assigned_to_one_floor(self):
        result = plan_building([80, 310])
        self.assertEqual([x["robots_for_floor"] for x in result["floors"]], [1, 3])
        self.assertEqual(result["total_robots_for_planning"], 4)
        self.assertIn("NO_ROBOT_ASSIGNED_TO_MORE_THAN_ONE_FLOOR", result["rule"])
    def test_custom_target(self): self.assertEqual(plan_floor(201, 100)["robots_for_floor"], 3)
    def test_rejects_zero_negative_nan_infinity_and_bool(self):
        for value in (0, -1, math.nan, math.inf, -math.inf, True, 10**10000):
            with self.subTest(value=value), self.assertRaises(ValueError): plan_floor(value)
    def test_rejects_invalid_target(self):
        for value in (0, -1, math.nan, math.inf, True, 10**10000):
            with self.subTest(value=value), self.assertRaises(ValueError): plan_floor(100, value)
    def test_empty_building(self):
        with self.assertRaises(ValueError): plan_building([])
    def test_generator_input(self):
        self.assertEqual(plan_building(x for x in (50, 150, 151))["total_robots_for_planning"], 4)

if __name__ == "__main__": unittest.main()
