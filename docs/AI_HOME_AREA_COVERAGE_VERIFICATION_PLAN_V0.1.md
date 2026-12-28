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