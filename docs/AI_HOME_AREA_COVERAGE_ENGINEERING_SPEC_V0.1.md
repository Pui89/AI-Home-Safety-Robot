# AI HOME — Area Coverage Engineering Specification v0.1

**Status:** Requirement baseline; numerical performance NOT established.

**Capacity rule: 1 floor / 1 robot.** The 150 m² target applies to one robot serving one accessible indoor floor only. It does not mean one robot covers multiple floors.

## Dependencies
Navigation/localisation; map quality; drive traction and stopping; obstacle handling; sensor modality/FOV/range/occlusion; event-specific detection envelope; patrol scheduler; usable battery energy; average/peak power; charging return success; uptime and declared operating domain.

## Required metrics
- Mapped area (m²)
- Accessible area (m²)
- Patrolled area (m²) within defined time window
- Observed area (m²) per sensor modality and data-quality threshold
- Unknown/unobserved area (m²) and reason codes
- Patrol completion ratio and coverage-gap distribution
- Patrol duration, distance and energy use
- Return-to-dock success and reserve energy
- Localisation error, map drift, contacts and fault/recovery events

No coverage percentage or guaranteed detection rate is specified until a representative test protocol and thresholds are frozen. Area in square metres alone is not a sensor-performance metric.

## Controlled product context and allocation clarification

Nominal size target: **270 × 320 × 304 mm (W × D × H)**; mass target 4–6 kg complete; 10 kg maximum design ceiling; payload TBD. These are not measured hardware values. Rev X2 exported STL remains 42 mm below target height.

Allocation rule: **one robot is assigned to one accessible floor only; one floor may require multiple robots.** Planning target 150 m² per robot per floor remains unvalidated. See [controlled baseline](AI_HOME_CONTROLLED_PRODUCT_DIMENSIONS_AND_AREA_CAPACITY_BASELINE_V1.0.md).


## Controlled floor allocation rule — 150 m² per robot per floor

Allocate one robot to one accessible indoor floor for a 150 m² planning target. Calculate independently for every floor using `ceil(floor_area_m2 / 150)`. Examples: 100 m² on one floor → 1 robot; two floors of 100 m² each → 2 robots total (one per floor); 300 m² on one floor → 2 robots on that floor. Never pool one robot across floors. A floor above 150 m² may need multiple robots.

**Status:** PLANNING TARGET ONLY / NOT PHYSICALLY VALIDATED. 50/100/150 m² trials are NOT RUN. This rule does not establish actual coverage, guaranteed detection, safety performance or certified capacity. Validate accessible mapped area, room access, obstacles, sensor visibility, patrol duty cycle, battery reserve, docking and uptime in representative physical trials. Sales and public communications must disclose this unvalidated status and must not say “guaranteed” or “proven 150 m² coverage.”
