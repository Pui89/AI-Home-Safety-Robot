# PUI89 AI Home Assistant Robot — Product Requirements

**Document status:** Proposed requirements baseline  
**Project stage:** Software foundation and concept; requirements are not proof of implementation.  
**Owner:** PUI89  
**Review rule:** Every requirement remains **PROPOSED / NOT VERIFIED** until linked to implementation and repeatable evidence.

## 1. Product purpose

An indoor, four-wheel assistant concept that helps residents notice relevant changes in the home, understand the available evidence and decide when human attention is needed. It is not a certified alarm, emergency service, medical device, building inspector or autonomous home-protection system.

## 2. Users and operating context

- Primary user: a resident or authorised household operator.
- Environment: indoor residential floors and corridors; exact floor types, thresholds, lighting, clutter and connectivity limits must be established through testing.
- Operation: supervised and low speed if mobility is developed.
- Privacy: local-first where feasible, collect the minimum data needed, and provide clear control over capture, access, retention and deletion.

## 3. Scope

**In scope for research:** water/moisture indicators, temperature and humidity, environmental change, permitted non-invasive electrical indicators, visual obstacle/context proposals, evidence reporting and human-reviewed recommendations.

**Out of scope:** replacing certified smoke/fire/CO/electrical protection; diagnosing mould, structural damage, electrical faults or fire cause; operating locks, breakers, valves, appliances or emergency systems; unsupervised navigation; autonomous intervention.

Only modalities supported by an identified, lawful, tested sensor or dataset may be presented as available.

## 4. Product requirements

| ID | Requirement | Acceptance evidence | Status |
|---|---|---|---|
| HOME-REQ-001 | Every observation records source/sensor ID, timestamp, units, zone, quality and provenance. | Schema tests reject missing or malformed required fields. | PROPOSED |
| HOME-REQ-002 | Stale, missing, noisy, conflicting or unhealthy inputs remain explicitly uncertain. | Synthetic fault tests prove the system does not label them safe. | PROPOSED |
| HOME-REQ-003 | Reports distinguish measured observation, inference, prediction and recommendation. | Report tests verify each claim links to its evidence and uncertainty. | PROPOSED |
| HOME-REQ-004 | Recommendations require human review; no model output directly controls an actuator. | Interface and API tests show no direct model-to-actuator path. | PROPOSED |
| HOME-REQ-005 | Loss of localisation, obstacle confidence, communications or safe battery state results in a defined safe stop/hold. | Simulation and supervised bench tests with recorded outcomes. | PROPOSED |
| HOME-REQ-006 | Certified life-safety devices operate independently of AI HOME. | Architecture review and physical integration inspection; no alarm disable/control path. | PROPOSED |
| HOME-REQ-007 | Personal data is minimised and access, retention and deletion are documented before capture. | Data-flow review and privacy test record. | PROPOSED |
| HOME-REQ-008 | Software, models and dependencies are traceable to exact versions and licences. | Reproducible inventory with provenance and licence review. | PROPOSED |
| HOME-REQ-009 | Each supported sensing function has a documented validation method and known limitations. | Test plan, ground truth, calibration record and results. | PROPOSED |
| HOME-REQ-010 | The product can report failures and recover without silently discarding evidence. | Failure injection and recovery tests. | PROPOSED |
| HOME-REQ-011 | Provide a manually operated opaque sliding camera-lens cover. The owner must move it directly by hand; no motor, servo, solenoid or software/remote/voice/AI command may move or open it. Include a mechanically linked visible OPEN/CLOSED marker, tactile end positions and an independent hardware camera inhibit; uncertain shutter state must disable capture and report UNKNOWN. | Physical inspection, repeated manual-cycle test, power-rail test, sensor fault injection and attempted powered/remote override rejection test. | PROPOSED |
| HOME-REQ-012 | Default to no persistent indoor image/video recording; any visual analysis must be explicitly enabled, local-first and transient where feasible, with no routine frame persistence in caches, logs, crash reports or backups. | Data-flow inspection and filesystem/cache/log/crash-dump tests. | PROPOSED |
| HOME-REQ-013 | Camera privacy and microphone mute are separate controls and states; the camera shutter must never be presented as muting audio. | Hardware and UI inspection plus independent camera/audio input tests. | PROPOSED |

## 5. Physical design targets

- Mobility concept: four wheels, indoor use, supervised movement.
- Complete robot mass: **4–6 kg target**, with a **10 kg maximum design ceiling**, including battery and all installed parts. The 10 kg ceiling is a design limit, not a target operating mass or measured prototype result.
- External dimensions: **25–28 cm W × 30–33 cm D × 30–35 cm H** as a provisional complete assembled envelope including wheels and fixed sensor housing; not measured.
- Payload: **TBD**, separate from robot mass; define only after structural, traction, braking and stability calculations and controlled tests.
- Centre of gravity, turning radius, speed, stopping distance, threshold-crossing ability, floor loading, runtime and charging time: **TBD**. Do not publish invented values.
- Use the [preliminary internal layout and mass-budget plan](AI_HOME_INTERNAL_LAYOUT_AND_MASS_BUDGET.md) for planning only; allocations are not measured component masses or selected hardware.
- Protection against water ingress, heat and fire: define from a documented hazard analysis and verified component/material ratings. Do not describe the robot as waterproof or fireproof without applicable test evidence.

## 6. Human factors

- Show what was observed, when, where, by which sensor and with what quality.
- Explain why a recommendation was generated and what remains unknown.
- Provide a clear way to dismiss, acknowledge or escalate a recommendation.
- Avoid alarming language where evidence is weak; never delay emergency action.
- Make the camera's physical shutter position obvious at a glance; do not rely only on app text, an LED or a software toggle.
- If the shutter is jammed or its state cannot be verified, clearly report **CAMERA STATE UNKNOWN — CAMERA DISABLED**.

## 7. Requirement change control

Record each change with ID, reason, author, date, affected tests and evidence. A requirement is not complete because it appears in a document. Update its status only after review of the implementation and test record.

## 8. Related documents

- [System architecture](SYSTEM_ARCHITECTURE.md)
- [Safety and cybersecurity requirements](SAFETY_AND_CYBERSECURITY_REQUIREMENTS.md)
- [Physical Privacy Protection Requirements](PHYSICAL_PRIVACY_PROTECTION_REQUIREMENTS.md)
- [Verification and validation plan](VERIFICATION_AND_VALIDATION_PLAN.md)
- [Hardware specification and selection criteria](HARDWARE_SPECIFICATION.md)
- [Security threat model](SECURITY_THREAT_MODEL.md)


## 9. Multi-floor product configuration — AI HOME Household Network

**Status: PROPOSED / NOT VERIFIED.** Each AI HOME robot is assigned to exactly one serviced floor and has one dedicated charging dock. Each serviced floor requires at least one robot; a floor above the 150 m² planning target may require multiple robots. Calculate the total as the sum of `ceil(floor area / 150 m²)` independently for every floor. Three floors each up to 150 m² therefore require at least three robots and three docks.

Each unit is assigned to a floor/zone and owns its local sensing, alerts, status and event history. The proposed Household Network coordinates device health, floor assignment, timestamped event summaries, severity, uncertainty, acknowledgement, cross-floor correlation and household-level status.

Requirements:
- Do not assume stair climbing, lift use or autonomous floor transfer.
- Preserve local alerts and basic recovery during network/internet loss; clearly mark household coordination unavailable.
- Share minimum necessary event metadata by default; raw audio/video is not distributed between units by default.
- Preserve source identity and original event records; handle duplicates, delayed messages, clock drift and conflicting reports explicitly.
- Assign one dedicated dock per unit; charging compatibility, alignment, electrical and battery safeguards require verification.
- Do not treat an offline floor as monitored or safe. Consequential alerts require human verification.
- The quantity rule supports package planning only; it is not a final price, installation promise or coverage guarantee.

Acceptance evidence must include repeatable 1-, 2- and 3-unit tests for registration, floor assignment, event delivery, duplicate handling, offline behaviour, network recovery, privacy boundaries, alert history and dock fault handling. All requirements remain PROPOSED / NOT VERIFIED until evidence is reviewed.

## Controlled physical size and area allocation baseline — 2026-12-29

Nominal dimensions: **270 × 320 × 304 mm (W × D × H)**. Complete mass target: 4–6 kg including battery and installed hardware; maximum design ceiling: 10 kg; payload TBD. These are targets, not measured prototype specifications. Rev X2 exported STL measures **270 × 320 × 262 mm**, 42 mm below nominal height; CAD closure remains HOLD.

Area planning target: **150 m² per robot per accessible indoor floor**. Calculate each floor independently using `ceil(floor_area_m2 / 150)`. One robot is assigned to one floor only; a large floor may require multiple robots. This is unvalidated planning arithmetic, not a customer guarantee. Physical 50/100/150 m² trials are NOT RUN. Retain the existing acceptance requirement for repeatable 1-, 2- and 3-unit network tests; all remain PROPOSED / NOT VERIFIED.


## 10. Prototype 1 scope control — Phase 1 baseline

Prototype 1 is limited to the three core functions in [AI HOME Phase 1 Zero-Cost Preparation & Prototype 1 Scope](engineering/AI_HOME_PHASE1_ZERO_COST_PREPARATION_AND_PROTOTYPE1_SCOPE_20261231.md):
1. Local home activity and appliance-state estimation.
2. Hazard indication and sensor-health/fault detection.
3. Local dashboard, alerts, offline operation and manual override.

Prototype 1 is camera-independent by default; no camera or face recognition is required. Visual obstacle/context proposals remain research scope and are not a P1 release function. If any camera is later installed, its dedicated manual opaque physical shutter and independent hardware capture-inhibit path remain mandatory. P1 does not directly switch mains appliances, breakers, valves, locks or certified alarms. This scope limit does not relax mechanical, electrical, battery or safety quality.
