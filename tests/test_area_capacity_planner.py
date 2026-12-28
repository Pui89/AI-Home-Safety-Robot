import unittest
from tools.area_capacity_planner import plan_floor, plan_building

class AreaCapacityPlannerTests(unittest.TestCase):
    def test_under_target(self): self.assertEqual(plan_floor(120)["robots_for_floor"], 1)
    def test_exact_target(self): self.assertEqual(plan_floor(150)["robots_for_floor"], 1)
    def test_above_target_rounds_up(self): self.assertEqual(plan_floor(150.01)["robots_for_floor"], 2)
    def test_two_floors_get_separate_robots(self):
        r = plan_building([80, 80])
        self.assertEqual(r["total_robots_for_planning"], 2)
        self.assertEqual([x["robots_for_floor"] for x in r["floors"]], [1, 1])
    def test_large_floor(self): self.assertEqual(plan_floor(310)["robots_for_floor"], 3)
    def test_invalid_area(self):
        for x in (0, -1, float("nan"), float("inf")):
            with self.subTest(x=x), self.assertRaises(ValueError): plan_floor(x)
    def test_invalid_target(self):
        with self.assertRaises(ValueError): plan_floor(100, 0)
    def test_empty_building(self):
        with self.assertRaises(ValueError): plan_building([])

if __name__ == "__main__": unittest.main()
