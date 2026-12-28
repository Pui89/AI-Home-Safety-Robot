# AI HOME — Area Capacity Planner v0.1

**Status:** Preliminary planning arithmetic only; not validated product capability or customer guarantee.  
**Policy:** 1 floor / 1 robot.  
**Planning reference:** 150 m² per robot assigned to one accessible indoor floor; this remains an unvalidated design-and-validation target.

## Purpose

The companion Python tool converts floor areas into a preliminary robot assignment count. It calculates each floor independently and rounds up:

    robots_for_floor = ceil(floor_area_m2 / 150)

Examples:
- One 120 m² floor → 1 robot assigned to that floor.
- Two floors of 80 m² each → 2 robots, one assigned to each floor.
- One 310 m² floor → 3 robots in the preliminary capacity plan.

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
