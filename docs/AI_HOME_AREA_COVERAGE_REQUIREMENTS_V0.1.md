# AI HOME — Indoor Area Coverage Requirement v0.1

**Document status:** Proposed product-planning/design target; NOT validated performance, not a customer guarantee, and not a marketing claim.  
**Date:** 29 December 2026  
**Applies to:** AI HOME, one robot operating on one accessible floor.

## 1. Proposed product target

**Capacity rule: 1 floor / 1 robot assignment.** Each robot is assigned to exactly one accessible floor and must not be counted as serving another floor. A floor may require multiple robots when its area exceeds the planning target. The 150 m² target is per robot, per accessible floor.


Set **150 m² per robot, per accessible floor** as the initial standard design-and-validation target. This is a planning target for engineering and prototype test design only. No current AI HOME prototype has demonstrated reliable coverage of 150 m².

| Planning tier | Floor area per robot | Intended use |
|---|---:|---|
| Small | 50–80 m² | Compact apartment / small home test profile |
| Standard | 80–150 m² | Primary product design and validation target |
| Large | 150–200 m² | Stretch target, only after battery, navigation and patrol tests |
| XL | Above 200 m² | Do not promise single-unit coverage; assess zones, patrol schedule or multiple units after validation |

## 2. Definition of "area covered"

Floor area in square metres is not equivalent to 100% observation. The effective service area is limited to accessible, mapped and tested floor regions. Closed rooms, blocked corridors, inaccessible thresholds, stairs, clutter, occluded sensor fields, reflective/absorptive surfaces, temporary obstacles and charging downtime reduce effective coverage.

The product must distinguish:
- **Mapped area:** area represented in the validated map.
- **Accessible area:** mapped area the robot can physically enter under the defined operating domain.
- **Patrolled area:** accessible area visited within a stated patrol window.
- **Observed area:** area in which the relevant sensor modality had validated coverage and acceptable data quality.
- **Unobserved/unknown area:** inaccessible, stale, occluded, sensor-faulted or not visited; must never be labelled safe or monitored.

## 3. Operating assumptions

- One level only; no stair climbing or lift use.
- Supervised residential indoor use in a defined operating domain.
- Patrol schedule, map quality, furniture layout, door state and battery/charging cycle are declared in each test.
- Safety functions remain local and independent of cloud connectivity.
- No claim of guaranteed detection of every hazard or event.
- Certified smoke, fire, CO, gas and other life-safety devices remain independent primary protections.

## 4. Required validation matrix

Test at minimum 50, 100 and 150 m² layouts. A 200 m² layout is a stretch test, not a release criterion for the first version unless separately approved.

For each layout, run multiple representative floor plans and repeat trials covering:
1. Open-plan and multi-room layouts.
2. Narrow passages, turns, dead ends and thresholds within the declared mobility limit.
3. Furniture changes, temporary obstacles and closed doors.
4. Sensor occlusion, low-texture/reflective surfaces and lighting variation where applicable.
5. Patrol completion, missed regions, map drift and localisation recovery.
6. Battery runtime, reserve margin, return-to-dock success and charging downtime.
7. Sensor health, stale/invalid data, network loss and safe handling of unknown regions.

Record floor-plan area and ground truth, accessible/patrolled/observed area, route completion, coverage gaps, patrol duration, travel distance, battery energy, return-to-dock outcome, localisation errors, obstacle contacts, sensor health, fault events and repeatability. Define numeric acceptance thresholds only after the product operating domain and test method are frozen.

## 5. Customer-facing wording control

Allowed internal wording:
> Designed toward a 150 m² per-floor indoor coverage target, subject to floor-plan layout, accessibility, patrol schedule, sensor visibility and validated battery runtime.

Do not publish "covers 150 m²", "protects 150 m²", "100% coverage", or equivalent as a proven capability until representative prototype testing supports the exact claim. Website wording must say **design target / not yet validated**.

## 6. Engineering dependencies

Area target depends on navigation/localisation, wheel traction and stopping, sensor field-of-view and placement, map resolution, patrol scheduling, battery usable energy, average/peak power, charging reliability, obstacle handling, service uptime and the definition of an observation event. The area figure cannot be used alone to size battery, choose sensors or guarantee detection.

## 7. Verification status

| Evidence | Status |
|---|---|
| 50 m² prototype test | NOT RUN |
| 100 m² prototype test | NOT RUN |
| 150 m² prototype test | NOT RUN |
| 200 m² stretch test | NOT RUN |
| Patrol completion / coverage metric | Not yet baselined |
| Battery/runtime and return-to-dock | NOT verified |
| Customer performance claim | NOT approved |

**Release rule:** keep 150 m² as a design-and-validation target only. Convert it into a public performance claim only after reproducible tests, defined acceptance thresholds, documented limitations and product configuration control.

## Controlled physical baseline cross-reference

Nominal size target: **270 × 320 × 304 mm (W × D × H)**; complete mass target 4–6 kg; 10 kg maximum design ceiling; payload TBD. These are not measured prototype values. Rev X2 exported STL currently measures 270 × 320 × 262 mm and remains 42 mm below target height.

Allocation rule: **one robot is assigned to one accessible floor only; a floor may require multiple robots.** The 150 m² per robot per floor figure is a design-and-validation target only. See [controlled baseline](AI_HOME_CONTROLLED_PRODUCT_DIMENSIONS_AND_AREA_CAPACITY_BASELINE_V1.0.md).

## Controlled floor allocation rule — 150 m² per robot per floor

Allocate one robot to one accessible indoor floor for a 150 m² planning target. Calculate independently for every floor using `ceil(floor_area_m2 / 150)`. Examples: 100 m² on one floor → 1 robot; two floors of 100 m² each → 2 robots total (one per floor); 300 m² on one floor → 2 robots on that floor. Never pool one robot across floors. A floor above 150 m² may need multiple robots.

**Status:** PLANNING TARGET ONLY / NOT PHYSICALLY VALIDATED. 50/100/150 m² trials are NOT RUN. This rule does not establish actual coverage, guaranteed detection, safety performance or certified capacity. Validate accessible mapped area, room access, obstacles, sensor visibility, patrol duty cycle, battery reserve, docking and uptime in representative physical trials. Sales and public communications must disclose this unvalidated status and must not say “guaranteed” or “proven 150 m² coverage.”
