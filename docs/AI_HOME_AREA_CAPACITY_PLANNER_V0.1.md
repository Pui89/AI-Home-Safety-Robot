# AI HOME — Area Capacity Planner v0.1

**Status:** Preliminary planning arithmetic only; not validated product capability or customer guarantee.  
**Policy:** 1 floor / 1 robot.  
**Planning reference:** 150 m² per robot assigned to one accessible indoor floor; this remains an unvalidated design-and-validation target.

## Purpose

The companion Python tool converts floor areas into a preliminary robot assignment count. It calculates each floor independently and rounds up:

    robots_for_floor = ceil(floor_area_m2 / 150)

Examples:
- One floor of 100 m² → 1 robot.
- Two floors of 100 m² each → 2 robots total, one assigned to each floor.
- One floor of 300 m² → 2 robots assigned to that floor.

The rule is calculated independently for each floor using `ceil(floor_area_m2 / 150)`. One robot is never counted across multiple floors; floors larger than 150 m² may need multiple robots.

## Run

Requires Python 3 standard library only; no network, API, package installation or cloud service.

    python tools/area_capacity_planner.py 120
    python tools/area_capacity_planner.py 80 80
    python tools/area_capacity_planner.py 310
    python -m unittest tests/test_area_capacity_planner.py -v

Optional planning target override:

    python tools/area_capacity_planner.py --target 100 120 80

## Interpretation and limitations

The output is a unit-assignment estimate, not a prediction that the robot can navigate, patrol, observe, or protect the stated area. It does not account for inaccessible rooms, obstacles, map quality, patrol frequency, sensor occlusion, battery runtime, charging downtime, uptime, or layout complexity. Do not use it for a sales promise, quote, safety case, or final fleet-sizing decision.

Prototype validation remains required at 50, 100 and 150 m² representative layouts, with documented accessible/patrolled/observed area and battery/docking results. Certified life-safety devices remain independent primary protections.

## Revision and controlled baseline notice

This v0.1 document is retained for revision history. Its original shorthand policy **1 floor / 1 robot** is superseded by the precise v0.2 allocation rule: one robot is assigned to one floor only; a floor may require multiple robots. The 150 m² value remains an unvalidated planning target. See [Planner v0.2](AI_HOME_AREA_CAPACITY_PLANNER_V0.2.md) and the [controlled dimensions and area-capacity baseline](AI_HOME_CONTROLLED_PRODUCT_DIMENSIONS_AND_AREA_CAPACITY_BASELINE_V1.0.md).
