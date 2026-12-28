# PUI89 AI HOME — Factory Engineering Specification & Verification Plan

**Document ID:** AIH-FES-001  
**Revision:** 1.0  
**Date:** 2026-12-28  
**Status:** CONTROLLED DESIGN INPUT / FACTORY RFQ BASELINE — NOT A PRODUCTION RELEASE, NOT CERTIFIED  
**Product:** PUI89 AI HOME Safety Robot  
**Approved product decisions:** Hybrid area-care model · Single-storey and multi-storey buildings · Thailand and export markets  
**Related authority:** [Integrated System Architecture & Export Engineering Baseline](AI_HOME_SYSTEM_ARCHITECTURE_EXPORT_BASELINE_V1.0.md) · [Area Coverage Requirement](AI_HOME_AREA_COVERAGE_REQUIREMENT_V1.0.md)

> This specification defines what the factory must design, quote, build and prove. Values marked TARGET or PROVISIONAL are engineering targets for feasibility and qualification, not achieved product performance. Factory shall identify deviations and supply evidence; it shall not silently substitute parts or downgrade requirements.

## 1. Product definition and selected operating concept

AI HOME is an indoor mobile home-safety awareness robot. It is not a CCTV replacement, fire alarm, certified life-safety system, medical device, security guard or guaranteed emergency-response service. It provides mobile sensing, event detection, local alerts and user-authorised patrol.

### 1.1 Hybrid area-care model — mandatory

The product shall combine:
- **Zone watch:** user-designated important zones (e.g. entry, corridor, kitchen boundary, selected room approaches) receive scheduled or event-triggered observation when the robot is physically present and sensor visibility is available.
- **Autonomous patrol:** repeatable, map-based patrol route covering accessible zones, with route schedule, revisit interval, dwell policy and mission completion log.
- **Event response:** on a qualified event, pause/modify patrol, orient/reposition only when safe, collect corroborating sensor evidence, and notify the user. It shall not chase, touch, restrain or physically intervene with a person.
- **Return and recovery:** low-battery return/docking if dock is fitted; safe stop and user notification when route, localization, sensor or docking confidence is inadequate.
- **User control:** pause, stop, privacy mode, patrol schedule, zone exclusions, alert acknowledgement and data deletion.

The robot shall explicitly label areas not visited, occluded, out of sensor range, temporarily blocked or not qualified. It shall never report a floor as fully watched merely because a patrol mission completed.

### 1.2 Single-storey and multi-storey deployment

- One robot is qualified per floor as the initial deployment model. A multi-storey property uses a separately mapped and commissioned robot on each floor.
- The baseline robot shall **not** climb stairs, use lifts, cross stair edges, or autonomously transfer between floors. Floor-to-floor transfer is a human-handled operation unless a separately engineered and certified transport system is developed.
- Each robot/map/dock is assigned a unique floor identity. The app/dashboard shall prevent accidental mixing of maps, zone labels and event histories between floors.
- Every floor requires its own map, patrol plan, coverage qualification, radio survey and commissioning record. Shared household networking does not make floors one qualified coverage area.
- Target usable patrol area: **100 m² baseline qualification scenario; 150 m² design target per robot per floor**, subject to floorplan geometry, clutter, thresholds, furniture, radio conditions, battery endurance and test pass. Do not promise 150 m² before qualification.
- Multi-storey deployment acceptance is the sum of independently qualified floors; it is not a claim of simultaneous observation across floors.

## 2. Product envelope and physical design constraints

| Parameter | Requirement / target | Verification |
|---|---|---|
| Width | 250–280 mm; Rev A reference 270 mm | Controlled CAD + physical measurement |
| Depth | 300–330 mm; Rev A reference 320 mm | Controlled CAD + physical measurement |
| Height | 300–350 mm; Rev A reference 304 mm | Controlled CAD + physical measurement |
| Mass | 4–6 kg target; 10 kg absolute design ceiling, not target | Calibrated scale; production configuration |
| Mobility | Four-wheel indoor mobile base; floor-safe tyres | Traction, turning, stopping and floor-finish tests |
| Clearance | Rev A reference 33.5 mm; final value from CAD and obstacle tests | CAD + physical gauge |
| Payload | TBD by verified stability, braking, thermal and structural margins | Load/stability test; no assumed payload |
| Service | Replaceable wear parts and accessible service points | Timed service demonstration |

Envelope changes require documented trade study covering stability, turning, sensor sightlines, thermal dissipation, battery, serviceability, doorway/threshold negotiation and mass. Do not increase the envelope simply to fit an unverified camera count.

## 3. System requirements

### 3.1 Mechanical, mobility and docking

- MCH-001: CAD shall include complete assemblies, fasteners, cable routing, service clearances, sensor apertures, battery restraint, bumpers and dock interfaces.
- MCH-002: No accessible sharp edges, pinch/shear points or hazardous exposed moving parts during intended use and foreseeable misuse.
- MCH-003: Centre of gravity and wheel loads shall be documented for empty, nominal and maximum approved configurations.
- MCH-004: Robot shall stop safely on loss of localization, motor-control fault, obstacle sensor fault, watchdog timeout or emergency stop.
- MCH-005: Docking is optional until a compatible charger/dock, contact protection, alignment tolerance, thermal protection and failed-docking recovery are validated.
- MCH-006: Stairs and unprotected drops are prohibited operating areas; detect/avoid with independent edge/drop sensing and conservative stop margin.

### 3.2 Camera and perception subsystem

Candidate architecture only: four directional wide-angle RGB views (front/rear/left/right) plus one forward RGB-D/depth module. This is not a frozen BOM. Factory shall compare a five-module arrangement with lower-camera-count fisheye alternatives using measured coverage, compute, bandwidth, thermal and cost.

- CAM-001: Camera FOV, distortion, resolution, frame rate, low-light performance, dynamic range, focus, rolling/global shutter, spectral response and operating temperature shall be specified by exact manufacturer part number.
- CAM-002: Produce a measured azimuth/elevation coverage map at relevant robot heights; include overlap, seams, blind zones, floor/near-field gaps and occlusions caused by bodywork.
- CAM-003: Calibrate intrinsic/extrinsic parameters and retain calibration version, date, method and residual error.
- CAM-004: Timestamp camera frames against a common monotonic timebase; quantify inter-camera skew and dropped-frame behaviour.
- CAM-005: RGB-D range accuracy and invalid-depth handling shall be characterised over distance, surface reflectivity, ambient light and target angle.
- CAM-006: Person detection/tracking shall be privacy-preserving; **no face recognition, face identification, biometric identity matching or demographic inference**. Use anonymous, short-lived track IDs only where needed.
- CAM-007: Privacy shutter/disable state (if fitted) and camera-off indication shall be observable to the user; privacy mode shall not falsely imply active visual monitoring.
- CAM-008: Camera obstruction, dirt, disconnection, saturation, darkness and calibration drift shall be detected or conservatively surfaced as degraded/unknown.

### 3.3 Non-camera sensors

The factory shall propose exact part numbers and interface details for:
- 2D/3D LiDAR or equivalent ranging sensor, if selected;
- independent cliff/drop sensors;
- short-range proximity sensors and contact bumper;
- IMU and wheel encoders;
- motor current/temperature and battery-management telemetry;
- optional microphone/audio-event sensor with physical mute and local processing policy;
- optional temperature, humidity, smoke/air-quality sensors only where sensor-specific claims, calibration and limitations are defined.

No smoke, gas, fire, medical or life-safety detection claim is allowed without suitable sensor selection, calibration, applicable standard assessment and validation. Audio recording must be off by default unless a separately approved privacy design specifies otherwise.

### 3.4 Signal, connectivity and interfaces

- SIG-001: Publish an interface control document (ICD) for every camera, sensor, motor, battery, dock, radio and user interface: electrical levels, connector, pinout, protocol, baud/data rate, timing, power, grounding, shielding, EMC and failure behaviour.
- SIG-002: Internal sensor and control traffic shall use documented, versioned schemas; reject malformed, stale, out-of-order or unauthenticated safety-relevant messages.
- SIG-003: Wi-Fi/Bluetooth (if fitted) exact radio modules, bands, antenna, transmit power, firmware, country settings and approvals shall be documented. Radio must be region-configurable and locked to legal destination settings.
- SIG-004: Safety-critical navigation and stop functions shall remain locally available without internet/cloud connectivity.
- SIG-005: Network loss shall cause bounded offline behaviour, local event buffering and clear user notification; no unsafe motion while waiting for cloud response.
- SIG-006: Measure antenna efficiency, RSSI/SNR, packet loss, latency, roaming/reconnection, coexistence and recovery in representative homes, including multi-floor construction.
- SIG-007: No China-origin/control radio, firmware, SDK, cloud or network dependency. Unknown provenance is HOLD.

### 3.5 AI, autonomy and task behaviour

All AI functions shall expose confidence/uncertainty, health, latency, model/version/hash, resource use and degraded-state behaviour. AI may propose perception or navigation outputs; independent deterministic safety controls retain authority over motor stop and limits.

| Capability ID | Required capability | Minimum product-level verification |
|---|---|---|
| AIH-AI-001 | Sensor ingestion and health | disconnect, stale, corrupt, saturation injection |
| AIH-AI-002 | Calibration and time synchronisation | calibration residual and timestamp-skew tests |
| AIH-AI-003 | Multi-direction environment perception | measured coverage grid, occlusion and blind-zone test |
| AIH-AI-004 | Person detection | varied height, clothing, pose, lighting and partial occlusion |
| AIH-AI-005 | Anonymous tracking | continuity, ID expiry, no biometric identity |
| AIH-AI-006 | Object detection/classification | household clutter, novel objects, false-alert audit |
| AIH-AI-007 | Depth and spatial estimation | ground-truth range/position error |
| AIH-AI-008 | Localization and mapping | repeatability, drift, map recovery |
| AIH-AI-009 | Traversability and path planning | obstacles, narrow passages, dead ends, safe reroute |
| AIH-AI-010 | Dynamic-object prediction | moving people/pets and conservative yielding |
| AIH-AI-011 | Audio event analysis (optional) | mute, privacy, false-positive/negative test |
| AIH-AI-012 | Environmental anomaly analysis (optional) | sensor-specific calibration and limits |
| AIH-AI-013 | Sensor fusion and risk scoring | conflicting sensor and uncertainty tests |
| AIH-AI-014 | Hybrid patrol scheduler | zone dwell, route completion, revisit-time log |
| AIH-AI-015 | Alerts and event reporting | event-to-alert latency, deduplication, audit trail |
| AIH-AI-016 | Diagnostics and health monitoring | fault detection, fault code, service log |
| AIH-AI-017 | Degraded mode and safe stop | fault injection; no unsafe motion |
| AIH-AI-018 | Recovery and docking | failed route/dock recovery; user intervention |
| AIH-AI-019 | Model lifecycle and provenance | model hash, licence, origin, rollback |
| AIH-AI-020 | Performance/resource monitoring | CPU/GPU/RAM/storage/thermal/power profiling |

### 3.6 Hybrid mission/task catalogue

- TASK-001: secure boot and self-test before enabling motion.
- TASK-002: discover sensors and validate calibration/health.
- TASK-003: create/import floor map and assign floor identity.
- TASK-004: define no-go zones, watch zones and accessible patrol zones.
- TASK-005: execute scheduled patrol with route, dwell and revisit logs.
- TASK-006: detect qualified event, corroborate, classify uncertainty and alert.
- TASK-007: yield/stop for people, pets, obstacles and unsafe conditions.
- TASK-008: user pause, emergency stop, privacy mode and manual recovery.
- TASK-009: low-battery return/dock or safe stop with notification.
- TASK-010: fault logging, maintenance reminders and service mode.
- TASK-011: authenticated software/model update with rollback.
- TASK-012: export user data, erase data and factory reset with confirmation.

## 4. Electrical, battery, compute and thermal

- ELE-001: Complete power tree, peak/continuous current, fuse/protection, wire gauge, connector rating, creepage/clearance, grounding and reverse-polarity protection shall be documented.
- ELE-002: Battery chemistry, cell manufacturer, cell model, pack topology, BMS, protection thresholds, charger, connector, enclosure, thermal sensors and service procedure shall be frozen only after evidence review.
- ELE-003: No charging while battery/charger temperatures or cell voltages are outside manufacturer-approved limits.
- ELE-004: Validate short circuit, overcurrent, overcharge/overdischarge protection, cell imbalance, temperature fault, connector fault and abnormal charging.
- ELE-005: Runtime shall be measured for patrol, zone-watch, alert-heavy, idle, Wi-Fi degraded and end-of-life battery scenarios. No runtime claim before test.
- ELE-006: Compute selection shall meet worst-case perception latency and memory budgets without thermal throttling in the declared ambient range.
- ELE-007: Provide measured thermal maps for processor, motor drivers, battery, charger and enclosure under worst-case duty cycle.
- ELE-008: Battery transport evidence, including UN 38.3 test summary where applicable, shall be part of shipment documentation.

## 5. Preliminary measurable qualification targets

These are proposed factory qualification thresholds. Factory shall report actual results and uncertainty; any change requires PUI89 written approval before testing.

| ID | Test metric | Provisional acceptance target |
|---|---|---|
| Q-001 | Envelope | within approved CAD drawing tolerances |
| Q-002 | Mass | 4–6 kg target; never exceed approved 10 kg ceiling |
| Q-003 | Patrol area | 100 m² baseline scenario passes; 150 m² target scenario reported separately |
| Q-004 | Patrol completion | ≥95% planned accessible waypoint completion over 20 repeat runs; blocked zones explicitly reported |
| Q-005 | Coverage disclosure | 100% of deliberately occluded/unvisited test zones identified as not covered |
| Q-006 | Camera coverage | measured full azimuth/elevation map; no unreported blind zone; critical zone detection tested at defined heights/ranges |
| Q-007 | Localization | ≤100 mm RMS position error in declared indoor qualification course; investigate any excursion >200 mm |
| Q-008 | Obstacle response | no contact with human/pet surrogate in defined approach tests; stop distance recorded at each speed/surface |
| Q-009 | Cliff/drop | 100/100 approaches per tested edge geometry stop before drop line; no wheel crosses safety boundary |
| Q-010 | Emergency stop | motion command removed within 250 ms of E-stop input; measured stopping distance separately bounded by speed/surface |
| Q-011 | Event detection | precision ≥95% and recall ≥90% on a locked, representative test set for each marketed event class; publish confusion matrix |
| Q-012 | False alerts | ≤1 false alert per 8 robot-hours in the declared test environment; category-specific |
| Q-013 | Alert latency | event-to-local-alert P95 ≤5 s for locally processed events |
| Q-014 | Offline autonomy | core patrol, obstacle response and stop functions operate without internet |
| Q-015 | Radio | destination-country compliance plus declared home-network range/reconnect tests |
| Q-016 | Runtime | ≥2 h continuous mixed-duty patrol as provisional target; final target requires battery/thermal feasibility review |
| Q-017 | Thermal | all components remain within manufacturer limits at declared max ambient and worst-case duty |
| Q-018 | Reliability | 100 h cumulative endurance test with no safety-critical failure; all other failures logged |
| Q-019 | Update security | authenticated update, integrity verification, rollback and power-loss recovery pass |
| Q-020 | Data deletion | user-requested deletion verified across local stores, exports and reset paths; document backup limitations |
| Q-021 | Floor identity | 100% correct floor/map/event association across single- and multi-floor commissioning tests |
| Q-022 | Multi-floor independence | each floor passes its own 100/150 m² scenario; no assumption of stair/lift transfer |

**Important:** These are initial engineering targets, not statutory limits, certified performance or achieved results. Thresholds must be confirmed by hazard analysis, intended-use definition, test capability and design review before Design Verification Test (DVT).

## 6. Test method and evidence package

Every test record shall include: requirement ID, test ID, revision, sample serial number, hardware BOM revision, firmware/software/model hashes, fixture and instrument IDs/calibration status, environment, setup diagram, procedure, raw data, video/logs where appropriate, deviations, result, reviewer and date.

### 6.1 Required test campaigns

1. **Incoming inspection:** identity, part number, manufacturer, country of origin, production site, ownership/control, datasheet, lot/serial, licence and counterfeit screening.
2. **Bench electrical:** power sequencing, current draw, protection, connector retention, ESD/EMC pre-compliance and thermal.
3. **Sensor bench:** camera calibration, range accuracy, FOV, synchronization, dropped frames, LiDAR/proximity/cliff detection.
4. **Perception dataset:** locked train/validation/test separation, representative lighting/clutter/occlusion, per-class precision/recall, uncertainty and OOD.
5. **Navigation course:** straight, turning, narrow passage, doorway, thresholds, rugs, reflective/glossy floors, low furniture, cables, pets/people surrogates and blocked routes.
6. **Safety fault injection:** sensor unplug, frozen frame, corrupt timestamp, localization loss, motor stall, wheel lift, cliff edge, bumper, watchdog, low battery, overtemperature and communication loss.
7. **Hybrid mission:** watch-zone dwell, patrol cycle, revisit intervals, event diversion, user pause, privacy mode and resume.
8. **Floor coverage:** 100 m² baseline and 150 m² target on representative single-floor and per-floor multi-storey layouts; include furniture, occlusion and radio survey.
9. **Endurance:** mixed-duty runtime, repeated docking, 100 h cumulative endurance, wear and maintenance inspection.
10. **Cybersecurity/privacy:** threat model, SBOM, secrets, secure boot, signed update, rollback, vulnerability handling, data minimisation, access control and deletion.
11. **Environmental:** declared temperature/humidity, dust, liquid splash exposure and cleaning chemicals based on intended indoor use; do not claim IP rating without test.
12. **Production validation:** pilot build, work instructions, torque records, end-of-line functional test, traceability, yield and nonconformance closure.

### 6.2 Mandatory test reports

- DVP&R (Design Verification Plan & Report) with all requirements traced.
- Hazard analysis and risk-reduction verification.
- Camera/sensor coverage and calibration report.
- AI performance report with confusion matrices and dataset provenance.
- Navigation, mobility, stopping and cliff-sensor report.
- Battery, charger, runtime and thermal report.
- EMC/radio pre-compliance and accredited-lab reports as applicable.
- Cybersecurity assessment, SBOM and vulnerability process.
- Reliability/endurance and serviceability report.
- Factory acceptance test (FAT) and site acceptance/commissioning test (SAT).
- Nonconformance register, deviations and corrective-action closure.

## 7. Factory deliverables and approval gates

| Gate | Factory deliverable | Release decision |
|---|---|---|
| G0 Requirements | signed PRS, intended use, markets, use limits, interface assumptions | approve design input |
| G1 Feasibility | architecture, trade studies, preliminary risk, costed BOM and provenance pack | approve concept |
| G2 Design freeze | CAD/STEP/drawings, schematics/PCB, ICD, firmware/AI architecture, DFM/DFMEA | approve prototype build |
| G3 EVT | engineering prototypes, bring-up records, bench and safety tests | approve design iteration |
| G4 DVT | production-intent units, complete DVP&R, reliability, EMC/radio and regulatory evidence | approve compliance assessment |
| G5 PVT | pilot build, process controls, yield, FAT, traceability and service documents | approve controlled production |
| G6 Market release | destination-country technical file, declarations/registrations/labels/manuals, supply-chain audit | market-specific release only |

No gate is passed by document existence alone. Evidence and signed approval are mandatory. PUI89 is the design authority; the factory cannot self-approve deviations.

## 8. Thailand and export-market compliance strategy

### 8.1 Common global technical file

Maintain one controlled master technical file containing product description, intended use, risk assessment, drawings, schematics, BOM, software/model inventory, SBOM, test reports, labels, manuals, supplier declarations, battery transport records, manufacturing controls, serial traceability and change history.

### 8.2 Thailand market addendum

Before sale/import, obtain a product classification and applicable Thai requirements review. Assess at minimum:
- NBTC radio/type approval and permitted frequency/power for each wireless configuration;
- TISI mandatory standards/product scope, if any;
- electrical adapter/charger and battery safety requirements;
- Thai-language safety instructions, warnings, rating label and importer/manufacturer details;
- consumer protection, warranty, product liability, privacy and personal-data obligations;
- import/customs tariff classification and battery transport documentation.

Do not assume NBTC/TISI approval is automatic or that a component certificate covers the complete robot.

### 8.3 EU-first export addendum

Regulatory applicability must be assessed against final intended use, electrical/radio configuration, battery, software/AI safety role and date first placed on the market. Candidate screening includes:
- Machinery Regulation (EU) 2023/1230 from 20 January 2027 for machinery within scope;
- Radio Equipment Directive 2014/53/EU for radio equipment;
- EMC Directive 2014/30/EU where applicable;
- Low Voltage Directive 2014/35/EU only within its voltage scope; a low-voltage robot may be outside while its mains charger/PSU may be in scope;
- Regulation (EU) 2023/1542 on batteries;
- RoHS 2011/65/EU and WEEE 2012/19/EU;
- General Product Safety Regulation (EU) 2023/988 where applicable and not displaced by more specific rules;
- Cyber Resilience Act (EU) 2024/2847, including staged reporting and main application dates;
- AI Act (EU) 2024/1689 as amended; classify AI role and product safety function rather than assuming all AI is high-risk or exempt;
- GDPR and national data-protection rules for personal data;
- UN 38.3 battery transport requirements where applicable.

Candidate engineering standards for scope review include EN ISO 12100, ISO 13482, EN ISO 13849-1 or IEC 62061, IEC 60204-1, IEC 60529, applicable EN 300/301 radio standards and relevant battery standards. These are not a blanket list of mandatory standards: verify current edition, product scope and harmonised citation in the Official Journal on the actual market-placement date. Do not apply floor-cleaning-machine standards solely because the robot moves on floors.

### 8.4 Other export destinations

For each destination country create a separate signed compliance matrix for radio spectrum, electrical safety, EMC, batteries, chemical restrictions, cybersecurity, privacy, language, labels, importer obligations, customs and conformity marks. “Export ready” is not a universal status.

## 9. Zero-China-Origin / Zero-China-Control supply-chain gate

No China-origin or China-controlled hardware, materials, subassemblies, manufacturing equipment/input, firmware, software, model weights, SDK, cloud or critical service dependency is permitted under PUI89 policy. This is a PUI89 sourcing constraint, not a general legal export rule.

For every BOM and software dependency collect legal manufacturer, exact part/model, country of origin, manufacturing site, upstream critical subcomponents, ownership/beneficial control, firmware/model lineage, licence, SBOM, hashes, distributor and evidence. Unknown, unverifiable, mixed or conflicting provenance = **HOLD / DO NOT APPROVE**. A distributor's country is not proof of origin.

## 10. Configuration and change control

Every production-intent unit shall be traceable to hardware revision, BOM, firmware, AI model, calibration files, test reports and market configuration. Any change to camera, radio, battery, motor, safety control, AI model, supplier, manufacturing site, material or firmware requires impact assessment, risk review, regression test and approval before release.

## 11. Current status and open decisions

- Selected at system level: hybrid area-care; single- and multi-storey deployment; Thailand and export market scope.
- Existing envelope retained as target; not frozen for production.
- Five-camera arrangement is a candidate only; camera part numbers and architecture comparison remain open.
- Exact sensors, radio, compute, battery, motors, charger, dock, materials and BOM remain unselected/unverified.
- 100 m² baseline and 150 m² target remain unproven pending representative physical tests.
- All provisional performance thresholds require formal design review and DVT confirmation.
- Thailand and destination-market conformity assessments, lab tests, registrations, declarations and certifications are NOT complete.
- This document is a factory design/RFQ input only; it does not authorise production, CE marking or market placement.

## 12. Approval block

| Role | Name / organisation | Signature | Date |
|---|---|---|---|
| PUI89 Design Authority | Pending | Pending | Pending |
| Factory Engineering Lead | Pending | Pending | Pending |
| Quality / Verification Lead | Pending | Pending | Pending |
| Regulatory / Compliance Lead | Pending | Pending | Pending |

## 13. Official regulatory references

- European Commission machinery legislation: https://single-market-economy.ec.europa.eu/sectors/mechanical-engineering/machinery_en
- EUR-Lex Regulation (EU) 2023/1230: https://eur-lex.europa.eu/eli/reg/2023/1230/oj
- European Commission harmonised machinery standards: https://single-market-economy.ec.europa.eu/single-market/goods/european-standards/harmonised-standards/machinery-mr_en
- European Commission AI Act overview: https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai
- EUR-Lex AI Act: https://eur-lex.europa.eu/eli/reg/2024/1689/oj
- EUR-Lex Radio Equipment Directive: https://eur-lex.europa.eu/eli/dir/2014/53/oj
- EUR-Lex EMC Directive: https://eur-lex.europa.eu/eli/dir/2014/30/oj
- EUR-Lex Batteries Regulation: https://eur-lex.europa.eu/eli/reg/2023/1542/oj
- EUR-Lex Cyber Resilience Act: https://eur-lex.europa.eu/eli/reg/2024/2847/oj
