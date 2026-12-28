# AI HOME — Area Capacity Planner v0.2

**Status:** preliminary assignment arithmetic only; not validated robot performance, not a safety claim, and not a customer guarantee.

## Capacity rule (unambiguous interpretation)

**1 floor / 1 robot assignment:** each individual robot is assigned to one floor only and must not be counted as covering another floor. This does **not** cap a floor at one robot. A floor larger than the 150 m² planning target may require multiple robots assigned to that same floor.

- 120 m² on one floor → 1 robot assigned to that floor.
- 80 m² on each of two floors → 2 robots total; one per floor.
- 310 m² on one floor → 3 robots assigned to that floor in this preliminary arithmetic.

The **150 m² per robot per accessible floor** value is an engineering design-and-validation target only. No AI HOME prototype has demonstrated this capability.

## Run

Python 3 standard library only:

```bash
python tools/area_capacity_planner.py 120
python tools/area_capacity_planner.py 80 80
python tools/area_capacity_planner.py 310
python -m unittest tests/test_area_capacity_planner.py -v
```

## Scope and limitations

The planner applies `ceil(floor_area / target)` independently to each floor. It does not predict navigability, patrol completion, sensor observation, hazard detection, uptime, battery endurance or docking success. It does not account for inaccessible rooms, doors, thresholds, furniture, obstacles, sensor occlusion, map drift, patrol schedule or charging downtime. It must not be used as a sales promise, safety case, quotation basis or final fleet-sizing decision.

Before any customer-facing performance claim, validate representative 50, 100 and 150 m² floor plans with repeatable measurements of accessible, patrolled and observed area, route completion, missed regions, patrol duration, battery energy, return-to-dock reliability and fault handling. A 200 m² case remains a stretch test. Certified life-safety devices remain independent primary protections.

## Controlled physical product context

The nominal external size target is **270 × 320 × 304 mm (W × D × H)**; complete mass target **4–6 kg**, maximum design ceiling **10 kg**, payload TBD. These are not measured prototype values. Rev X2 exported STL is currently 270 × 320 × 262 mm and does not yet meet the target height. See [controlled baseline](AI_HOME_CONTROLLED_PRODUCT_DIMENSIONS_AND_AREA_CAPACITY_BASELINE_V1.0.md).


## Controlled floor allocation rule — 150 m² per robot per floor

Allocate one robot to one accessible indoor floor for a 150 m² planning target. Calculate independently for every floor using `ceil(floor_area_m2 / 150)`. Examples: 100 m² on one floor → 1 robot; two floors of 100 m² each → 2 robots total (one per floor); 300 m² on one floor → 2 robots on that floor. Never pool one robot across floors. A floor above 150 m² may need multiple robots.

**Status:** PLANNING TARGET ONLY / NOT PHYSICALLY VALIDATED. 50/100/150 m² trials are NOT RUN. This rule does not establish actual coverage, guaranteed detection, safety performance or certified capacity. Validate accessible mapped area, room access, obstacles, sensor visibility, patrol duty cycle, battery reserve, docking and uptime in representative physical trials. Sales and public communications must disclose this unvalidated status and must not say “guaranteed” or “proven 150 m² coverage.”
