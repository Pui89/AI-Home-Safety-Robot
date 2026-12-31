import math
import unittest
from tools.area_capacity_planner import plan_floor, plan_building


class AreaCapacityPlannerTests(unittest.TestCase):
    def test_under_target(self):
        self.assertEqual(plan_floor(120)["robots_for_floor"], 1)

    def test_exact_target(self):
        self.assertEqual(plan_floor(150)["robots_for_floor"], 1)

    def test_above_target_rounds_up(self):
        self.assertEqual(plan_floor(150.01)["robots_for_floor"], 2)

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

    def test_custom_target(self):
        self.assertEqual(plan_floor(201, 100)["robots_for_floor"], 3)

    def test_decimal_ratio_avoids_float_underflow(self):
        self.assertEqual(plan_floor(1e-308, 1e308)["robots_for_floor"], 1)

    def test_extreme_ratio_fails_closed_before_large_allocation(self):
        with self.assertRaisesRegex(ValueError, "safety limit"):
            plan_floor(1e308, 1e-308)

    def test_rejects_zero_negative_nan_infinity_bool_and_huge_integer_area(self):
        cases = (("zero", 0), ("negative", -1), ("nan", math.nan),
                 ("positive infinity", math.inf), ("negative infinity", -math.inf),
                 ("boolean", True), ("huge integer", 10**10000))
        for label, value in cases:
            with self.subTest(value=label), self.assertRaises(ValueError):
                plan_floor(value)

    def test_rejects_invalid_targets(self):
        cases = (("zero", 0), ("negative", -1), ("nan", math.nan),
                 ("positive infinity", math.inf), ("boolean", True),
                 ("huge integer", 10**10000))
        for label, value in cases:
            with self.subTest(value=label), self.assertRaises(ValueError):
                plan_floor(100, value)

    def test_empty_building(self):
        with self.assertRaises(ValueError):
            plan_building([])

    def test_generator_input(self):
        self.assertEqual(plan_building(x for x in (50, 150, 151))["total_robots_for_planning"], 4)

    def test_founder_examples(self):
        self.assertEqual(plan_building([100])["total_robots_for_planning"], 1)
        self.assertEqual(plan_building([100, 100])["total_robots_for_planning"], 2)
        self.assertEqual(plan_building([300])["total_robots_for_planning"], 2)


if __name__ == "__main__":
    unittest.main()
