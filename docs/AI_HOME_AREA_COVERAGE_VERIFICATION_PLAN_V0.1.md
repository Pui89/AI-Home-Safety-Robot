# AI HOME — Area Coverage Verification Plan v0.1

**Status:** Planned; all trials NOT RUN.

**Capacity rule: 1 floor / 1 robot assignment.** Each robot is assigned to exactly one accessible floor and must not be counted as serving another floor. A floor may require multiple robots when its area exceeds the planning target. The 150 m² target is per robot, per accessible floor.

| Layout | Role | Required result |
|---:|---|---|
| 50 m² | Small-home baseline | Repeatable patrol and gap report |
| 100 m² | Intermediate | Repeatable patrol, battery and dock report |
| 150 m² | Standard target gate | Repeatable end-to-end validation against approved thresholds |
| 200 m² | Stretch only | Characterise limits; not first-release promise |

For each size test multiple layouts and repeated trials: open plan/multi-room; narrow passages/turns; doors and furniture changes; temporary obstacles; sensor occlusion; map drift/localisation recovery; sensor dropout/stale data; network loss; patrol scheduling; battery reserve and return-to-dock. Preserve floor-plan ground truth, accessible/patrolled/observed/unknown region masks, routes, timestamps, sensor health, energy logs, failure cases and configuration hashes.

Acceptance thresholds for coverage fraction, patrol time, battery reserve, localisation error and return-to-dock reliability remain TBD until product ODD, sensors, battery and test apparatus are frozen. A test pass applies only to the recorded configuration and layout class.

## Controlled product context

The nominal size target is **270 × 320 × 304 mm (W × D × H)**, complete mass target 4–6 kg, maximum design ceiling 10 kg, payload TBD. These are not measured prototype values. Rev X2 exported STL is 42 mm below the nominal height target and must be corrected before design freeze.

Capacity allocation is one robot per assigned floor; a floor may need multiple robots. The 150 m² per robot per floor target remains unvalidated. See [controlled baseline](AI_HOME_CONTROLLED_PRODUCT_DIMENSIONS_AND_AREA_CAPACITY_BASELINE_V1.0.md).

## Controlled floor allocation rule — 150 m² per robot per floor

Allocate one robot to one accessible indoor floor for a 150 m² planning target. Calculate independently for every floor using `ceil(floor_area_m2 / 150)`. Examples: 100 m² on one floor → 1 robot; two floors of 100 m² each → 2 robots total (one per floor); 300 m² on one floor → 2 robots on that floor. Never pool one robot across floors. A floor above 150 m² may need multiple robots.

**Status:** PLANNING TARGET ONLY / NOT PHYSICALLY VALIDATED. 50/100/150 m² trials are NOT RUN. This rule does not establish actual coverage, guaranteed detection, safety performance or certified capacity. Validate accessible mapped area, room access, obstacles, sensor visibility, patrol duty cycle, battery reserve, docking and uptime in representative physical trials. Sales and public communications must disclose this unvalidated status and must not say “guaranteed” or “proven 150 m² coverage.”
