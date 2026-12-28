#!/usr/bin/env python3
"""AI HOME floor/robot planning calculator; standard library only."""
from __future__ import annotations
import argparse, json, math
from typing import Iterable

DESIGN_TARGET_M2_PER_ROBOT_PER_FLOOR = 150.0

def plan_floor(area_m2: float, target_m2: float = DESIGN_TARGET_M2_PER_ROBOT_PER_FLOOR) -> dict:
    """Return a preliminary integer unit count for one accessible floor."""
    if not math.isfinite(area_m2) or area_m2 <= 0:
        raise ValueError("area_m2 must be a finite positive number")
    if not math.isfinite(target_m2) or target_m2 <= 0:
        raise ValueError("target_m2 must be a finite positive number")
    return {"floor_area_m2": area_m2, "planning_target_m2_per_robot": target_m2,
            "robots_for_floor": math.ceil(area_m2 / target_m2),
            "capacity_rule": "1 floor / 1 robot assignment; each robot is assigned to only one floor",
            "status": "PLANNING_ESTIMATE_NOT_VALIDATED_PERFORMANCE"}

def plan_building(floor_areas_m2: Iterable[float], target_m2: float = DESIGN_TARGET_M2_PER_ROBOT_PER_FLOOR) -> dict:
    areas = list(floor_areas_m2)
    if not areas:
        raise ValueError("provide at least one floor area")
    floors = [plan_floor(area, target_m2) for area in areas]
    return {"floor_count": len(floors), "total_floor_area_m2": sum(areas),
            "total_robots_for_planning": sum(row["robots_for_floor"] for row in floors),
            "floors": floors, "status": "PLANNING_ESTIMATE_NOT_VALIDATED_PERFORMANCE"}

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("floor_areas", nargs="+", type=float, metavar="FLOOR_M2")
    parser.add_argument("--target", type=float, default=DESIGN_TARGET_M2_PER_ROBOT_PER_FLOOR)
    args = parser.parse_args()
    print(json.dumps(plan_building(args.floor_areas, args.target), indent=2))

if __name__ == "__main__":
    main()
