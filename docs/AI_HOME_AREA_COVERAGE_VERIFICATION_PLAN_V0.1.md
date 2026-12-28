# AI HOME — Area Coverage Verification Plan v0.1

**Status:** Planned; all trials NOT RUN.

**Capacity rule: 1 floor / 1 robot.** The 150 m² target applies to one robot serving one accessible indoor floor only. It does not mean one robot covers multiple floors.

| Layout | Role | Required result |
|---:|---|---|
| 50 m² | Small-home baseline | Repeatable patrol and gap report |
| 100 m² | Intermediate | Repeatable patrol, battery and dock report |
| 150 m² | Standard target gate | Repeatable end-to-end validation against approved thresholds |
| 200 m² | Stretch only | Characterise limits; not first-release promise |

For each size test multiple layouts and repeated trials: open plan/multi-room; narrow passages/turns; doors and furniture changes; temporary obstacles; sensor occlusion; map drift/localisation recovery; sensor dropout/stale data; network loss; patrol scheduling; battery reserve and return-to-dock. Preserve floor-plan ground truth, accessible/patrolled/observed/unknown region masks, routes, timestamps, sensor health, energy logs, failure cases and configuration hashes.

Acceptance thresholds for coverage fraction, patrol time, battery reserve, localisation error and return-to-dock reliability remain TBD until product ODD, sensors, battery and test apparatus are frozen. A test pass applies only to the recorded configuration and layout class.
