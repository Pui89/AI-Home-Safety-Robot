#!/usr/bin/env python3
"""AI HOME preliminary floor-to-robot assignment planner (stdlib only)."""
from __future__ import annotations
import argparse, json, math
from decimal import Decimal, ROUND_CEILING
from typing import Iterable

DESIGN_TARGET_M2_PER_ROBOT_PER_FLOOR = 150.0
MAX_ROBOTS_PER_FLOOR = 10_000

def _positive_finite(value: float, name: str) -> None:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or value <= 0:
        raise ValueError(f"{name} must be a finite positive number")
    try:
        finite = math.isfinite(value)
    except OverflowError:
        finite = False
    if not finite:
        raise ValueError(f"{name} must be a finite positive number")

def plan_floor(area_m2: float, target_m2: float = DESIGN_TARGET_M2_PER_ROBOT_PER_FLOOR) -> dict:
    """Estimate robot assignments for one floor; >1 robot may serve that same floor."""
    _positive_finite(area_m2, "area_m2")
    _positive_finite(target_m2, "target_m2")
    # Decimal avoids float division overflow and underflow changing the ceil result.
    count = int((Decimal(str(area_m2)) / Decimal(str(target_m2))).to_integral_value(rounding=ROUND_CEILING))
    if count > MAX_ROBOTS_PER_FLOOR:
        raise ValueError(f"robot count exceeds safety limit of {MAX_ROBOTS_PER_FLOOR} per floor")
    return {
        "floor_area_m2": area_m2,
        "planning_target_m2_per_robot_per_floor": target_m2,
        "robots_for_floor": count,
        "assignment_rule": "Each robot is assigned to exactly one floor; a floor may require multiple robots.",
        "robot_assignments": [
            {"robot_index_on_floor": i + 1, "floor_area_allocation_m2": min(target_m2, max(0.0, area_m2 - i * target_m2))}
            for i in range(count)
        ],
        "status": "PLANNING_ESTIMATE_NOT_VALIDATED_PRODUCT_PERFORMANCE",
    }

def plan_building(floor_areas_m2: Iterable[float], target_m2: float = DESIGN_TARGET_M2_PER_ROBOT_PER_FLOOR) -> dict:
    _positive_finite(target_m2, "target_m2")
    areas = list(floor_areas_m2)
    if not areas:
        raise ValueError("provide at least one floor area")
    floors = [plan_floor(area, target_m2) for area in areas]
    return {
        "floor_count": len(floors),
        "total_floor_area_m2": sum(areas),
        "total_robots_for_planning": sum(row["robots_for_floor"] for row in floors),
        "rule": "NO_ROBOT_ASSIGNED_TO_MORE_THAN_ONE_FLOOR; MULTIPLE_ROBOTS_MAY_BE_ASSIGNED_TO_ONE_FLOOR",
        "floors": [{"floor_number": i + 1, **row} for i, row in enumerate(floors)],
        "status": "PLANNING_ESTIMATE_NOT_VALIDATED_PRODUCT_PERFORMANCE",
    }

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("floor_areas", nargs="+", type=float, metavar="FLOOR_M2")
    parser.add_argument("--target", type=float, default=DESIGN_TARGET_M2_PER_ROBOT_PER_FLOOR)
    args = parser.parse_args()
    print(json.dumps(plan_building(args.floor_areas, args.target), indent=2))

if __name__ == "__main__":
    main()
