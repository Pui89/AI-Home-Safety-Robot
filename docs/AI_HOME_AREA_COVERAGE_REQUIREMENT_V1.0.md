# AI HOME Area Coverage Requirement — Factory Design Input

**Document ID:** AIH-REQ-COV-001  
**Revision:** 1.0  
**Date:** 2026-12-28  
**Status:** DESIGN TARGET — NOT YET PROVEN OR RELEASED FOR MANUFACTURING  
**Applies to:** PUI89 AI HOME Safety Robot, one unit, one indoor floor

## 1. Requirement

Design one AI HOME unit to autonomously patrol and provide mobile environmental-awareness coverage for an indoor floor area with a **target area of 150 m² per unit**.

The requirement applies to residential and small/medium office environments. The robot shall use a planned patrol route, detect and report relevant environmental events within its validated sensor envelope, navigate around obstacles, identify inaccessible/occluded zones, and return to its charging dock if automatic docking is implemented.

**150 m² is a design target, not a currently demonstrated or guaranteed capability.** It must not be used as a verified marketing claim or contractual factory acceptance claim until the prescribed validation is passed and approved.

## 2. Coverage terminology — mandatory distinction

- **Patrol coverage:** the robot physically visits designated zones over a defined patrol cycle. This is the baseline operating concept.
- **Sensing coverage:** a sensor can detect a specified target at a specified range, field of view, environment and confidence threshold. This is sensor- and target-specific.
- **Continuous simultaneous surveillance:** every zone is observed at the same time. This is **not** implied by a mobile robot patrolling the floor and is not claimed by this requirement.
- **Usable floor area:** the mapped indoor area within the agreed test boundary, excluding permanently inaccessible/unsafe areas as declared in the test plan. Temporary obstacles and occlusions must still be represented in test scenarios.

A 10 m or 20 m sensor range does not establish 150 m² coverage. Walls, closed doors, furniture, people, lighting, surface properties, sensor height/FOV, localization error, route access and battery endurance affect real coverage.

## 3. Factory design constraints

1. Retain the current compact external design target unless a documented engineering change is approved:
   - Width: 25–28 cm
   - Depth: 30–33 cm
   - Height: 30–35 cm
   - Complete robot mass target: 4–6 kg; 10 kg is the design ceiling, not the target.
   - Existing Rev A reference envelope: approximately 27 × 32 × 30.4 cm; verify against controlled CAD before tooling.
2. Do not increase the external envelope or mass solely to claim a larger area. Any proposed change requires trade-off analysis, CAD update, mass/power/thermal assessment and approval.
3. Propose a sensor and navigation architecture that supports 360° environmental awareness, safe obstacle avoidance, mapping/localization, zone-based patrol, event reporting and degraded-mode handling.
4. Specify sensor range separately for each modality and target. Do not represent one nominal range as universal 360° detection or object-identification range.
5. Provide a charging/docking and battery-endurance concept sized for the defined patrol schedule. State assumptions, duty cycle, recharge time and usable reserve.
6. Report blind spots, occluded zones, unreachable areas and environmental limitations to the user; never silently count them as covered.
7. Preserve the product's no-face-identification baseline and privacy-by-design boundary.
8. All proposed parts, materials, software, firmware, models, tooling and manufacturing inputs remain subject to PUI89 Zero-China-Origin and Zero-China-Control verification. Unknown provenance = HOLD.

## 4. Required factory deliverables

The factory/engineering partner shall provide, for review before design freeze:

- Floor-plan assumptions and the precise definition of the 150 m² test area.
- Navigation and patrol concept, including zone definitions, route planning, localization and recovery behaviour.
- Sensor list with manufacturer, exact part number, datasheet, field of view, range by target, update rate, environmental limits, calibration needs, power, thermal load, lifecycle and origin/ownership evidence.
- Sensor placement drawings showing azimuth/elevation coverage, overlap, blind spots and occlusion analysis.
- Battery capacity, power budget, runtime model, charging/docking design and reserve assumptions.
- Mass, envelope, thermal and serviceability budgets.
- Failure-mode analysis for localization loss, blocked routes, sensor failure, low battery, docking failure and communication loss.
- Test floor plans, scenario matrix, raw logs, route traces, coverage maps, videos where permitted, issue list and signed test report.
- Complete BOM and upstream provenance evidence for every line item.

No substitution of a component is permitted without renewed technical, safety, licensing and origin/control review.

## 5. Verification and acceptance plan

Run controlled tests on at least two representative layouts: a residential layout and an office layout. Include open-plan and multi-room arrangements, furniture, narrow passages, people moving through the route, changed obstacles, low-light conditions where relevant, closed doors, reflective/transparent surfaces where relevant, localization interruptions and low-battery return-to-dock behaviour.

Test stages:
- **100 m² floor:** baseline validation scenario.
- **150 m² floor:** target-area validation scenario.
- **150 m² with realistic partitions/occlusions:** robustness scenario; document every inaccessible or blind zone.
- **Repeated patrol cycles:** assess repeatability, missed zones, route completion, battery reserve, docking and recovery.

Record at minimum: floor-plan dimensions and ground truth; accessible and inaccessible area; zone visitation; route completion time; localization error; obstacle contacts/collisions; missed/false detections for each defined event; sensor availability; battery consumption and reserve; docking success; recovery events; and all failures.

PUI89 must approve numerical pass/fail thresholds for each metric before formal qualification testing. A test run without pre-approved thresholds and retained evidence is exploratory, not a PASS.

**Claim rule:**
- Claim “designed for 150 m² per unit per floor” only as a design target until validated.
- Claim “validated for 150 m² per unit per floor” only after the 150 m² qualification scenario passes all approved criteria.
- If only the 100 m² scenario passes, limit the validated claim to 100 m² and retain 150 m² as an unachieved design target.
- Never claim simultaneous continuous surveillance of the entire floor based only on patrol testing.

## 6. Current status and release gate

| Item | Status |
|---|---|
| 150 m² per unit per floor design target | SPECIFIED |
| 100 m² baseline test scenario | SPECIFIED |
| 150 m² target test scenario | SPECIFIED |
| Sensor architecture and exact parts | NOT VERIFIED |
| CAD placement / FOV / occlusion analysis | NOT VERIFIED |
| Battery/runtime and docking evidence | NOT VERIFIED |
| Physical navigation and area tests | NOT RUN / NOT VERIFIED |
| Factory acceptance / manufacturing release | NOT AUTHORISED |

This document is a design input for factory discussion. It is not a purchase order, manufacturing authorization, certification, validated performance statement or production release.


## 7. Camera and optical-sensor architecture — preliminary factory proposal

**Recommended baseline to evaluate:** four perimeter wide-angle RGB cameras plus one forward-facing RGB-D/depth camera (five optical camera modules total), subject to packaging, compute, thermal, power, privacy, cost and provenance validation. This is a design proposal for factory feasibility review, not a frozen BOM or proven coverage result.

- **C1–C4 perimeter RGB:** place around the upper body at approximately front, rear, left and right orientations. Each camera must have a measured horizontal field of view greater than 90 degrees with deliberate overlap to tolerate calibration error and near-field blind zones. Exact lens/FOV and mounting angles must be selected from datasheets and CAD ray/occlusion analysis.
- **C5 forward RGB-D/depth:** provide near-to-mid-range depth for navigation, obstacle geometry and closer event inspection. Its actual range, minimum range, sunlight/lighting limits, material failure modes and field of view must be stated separately. It does not replace the perimeter cameras.
- **360° coverage verification:** demonstrate azimuth coverage at multiple heights and distances, including floor-level obstacles, human-height targets, near-body zones, seams between cameras, sensor-housing occlusion and partially open/closed doors. No camera count alone guarantees 360° coverage.
- **Non-camera ranging:** evaluate a 360° ranging sensor (e.g., LiDAR) and/or suitable radar as a separate subsystem for navigation/range redundancy. Do not count it as a camera or assume it sees through walls or all transparent/reflective objects.
- **Alternative architecture to price:** four RGB cameras plus separate depth and 360° ranging sensor versus two opposing fisheye RGB cameras plus depth and 360° ranging. Compare usable resolution at the edge, overlap, distortion, compute bandwidth, calibration burden, failure tolerance, cost and supply-chain provenance. Two fisheye cameras are not automatically sufficient; seams, distortion and body occlusion must be proven.
- **Privacy:** no face identification or persistent biometric templates. Prefer on-device processing, minimal retention and privacy masking/controls.
- **Supply chain:** exact manufacturer, model, production site, beneficial ownership/control, COO, upstream provenance, firmware/SDK and licence must pass PUI89 Zero-China-Origin and Zero-China-Control review. Unknown = HOLD.

The factory shall submit camera placement drawings, measured FOV, overlap maps, blind-spot maps, target-specific range/resolution tests, synchronized multi-camera bandwidth/compute budget, thermal and power budget, calibration procedure, failure/degraded-mode behaviour, complete BOM and provenance evidence before design freeze.

## 8. Multi-floor deployment rule

The planning assumption is **one AI HOME unit per floor**: a two-floor building uses two units; a three-floor building uses three units, provided each floor is within the validated per-unit area and layout envelope. Each unit patrols only its assigned floor. Do not assume it can use stairs or cover other floors. Shared monitoring may combine reports from units, but cross-floor aggregation does not mean continuous simultaneous visual coverage. If a floor exceeds 150 m² or contains inaccessible/segmented zones, perform a site survey and either validate a larger coverage envelope or allocate additional units.

## 9. Camera architecture status

| Item | Status |
|---|---|
| Four perimeter RGB + one forward RGB-D candidate architecture | PROPOSED — NOT VERIFIED |
| Exact camera manufacturer / part numbers | NOT SELECTED |
| Optical FOV / overlap / occlusion in CAD | NOT VERIFIED |
| Image quality and target detection at defined ranges | NOT TESTED |
| Compute, bandwidth, power and thermal budget | NOT VERIFIED |
| 360° camera coverage on physical unit | NOT TESTED |
| Per-floor unit allocation | SPECIFIED AS PLANNING RULE; site validation required |


## 11. Integrated all-system / export engineering baseline

The controlling integrated specification is [AI HOME Integrated System Architecture & Export Engineering Baseline](AI_HOME_SYSTEM_ARCHITECTURE_EXPORT_BASELINE_V1.0.md). It governs camera/sensor selection, all signal interfaces, AI/perception/autonomy tasks, safety, cybersecurity, privacy, power/thermal, battery, maintenance, factory evidence and EU-first regulatory screening. The five-camera arrangement remains a candidate only. One robot per floor is a deployment planning rule, subject to per-floor qualification. No CE, certification, market conformity, 150 m² validation or manufacturing release is claimed.
