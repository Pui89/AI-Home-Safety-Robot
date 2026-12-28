# PUI89 Master Completeness Register — AI HOME Safety Robot

**Status:** CONTROL REGISTER INITIALISED; baseline item-level reconciliation pending  
**Revision:** 1.0 · **Date:** 2026-12-28  
**Branch:** feat/master-completeness-control-20261228  
**Portfolio standard:** [Shared AI Core master completeness control](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/feat/master-completeness-control-20261228/PUI89_MASTER_COMPLETENESS_CONTROL_V1.md)

## 1. Scope and evidence rule

This register governs AI HOME Safety Robot. Every applicable requirement, module, interface, document, CAD part, drawing, BOM line, origin/control check, calculation, risk, test, threshold, evidence item, dependency, licence, revision and approval must have its own stable ID and status. No omission is acceptable. Do not mark PASS/complete/validated without direct evidence. Unknown or missing evidence is HOLD / NOT VERIFIED. This register's creation does not mean product implementation or testing is complete.

## 2. Product-level completeness dimensions

Track individually:
1. PRS, stakeholder needs, use cases, operating envelope and measurable acceptance criteria.
2. System architecture, subsystem decomposition, interfaces, data/control flows and failure states.
3. 360° perception and detection: azimuth/elevation coverage, blind spots, overlap, occlusion, range, environmental limits, sensor placement, calibration, time synchronisation, fusion, sensor health and degraded/unknown handling.
4. Perception and intelligence: detection, classification, segmentation, depth/range, 3D localisation, tracking, scene understanding, spatial mapping, temporal prediction, world model, anomaly/OOD, uncertainty, abstention, diagnostics, bounded recovery, predictive maintenance and signal/communications health.
5. Product-specific Shared AI Core adapter: implementation, interface contract, configuration, fault isolation, safety boundary, integration tests and evidence. Core test results alone do not count as product tests.
6. Mechanical CAD, native source files, STEP/STL exports where appropriate, drawings, tolerances, material specs, structural/thermal calculations and service access.
7. Electrical architecture, schematics, PCB, wiring, connectors, power, grounding, EMC/ESD and component datasheets.
8. Embedded software, firmware, AI runtime, versioning, update/rollback, cybersecurity and diagnostics.
9. Complete BOM, manufacturer/PN, datasheet, quantity, COO, production site, ownership/control, upstream provenance, licence, lifecycle, price/source/date and alternatives for every line.
10. Safety engineering: hazard analysis, FMEA/FMECA, fault trees where appropriate, safe state, emergency stop/stop conditions, misuse, human factors, cybersecurity and privacy.
11. Data/model governance: asset-level rights, provenance, SHA-256, synthetic data, deterministic Auto-GT, leakage audit, model/data lineage and reproducibility.
12. Verification: unit, contract, integration, system, simulation, performance, robustness, security, fault injection, environmental, durability, usability and physical tests as applicable.
13. Manufacturing/service: process, assembly sequence, tooling, inspection, calibration, repair, spare parts, maintenance, packaging and end-of-life.
14. Documentation/release: 15 engineering document groups, diagrams, figures, citations, bilingual parity where required, revision history, approvals and release manifest.

## 3. Mandatory engineering document groups

D01 PRS; D02 system architecture; D03 detailed engineering design; D04 mechanical CAD; D05 manufacturing drawings; D06 electrical/electronics; D07 hardware specifications; D08 embedded software/AI; D09 complete BOM; D10 COO/supply-chain/ownership; D11 structural/material calculations; D12 safety/risk analysis; D13 cybersecurity/functional safety; D14 assembly/manufacturing/service instructions; D15 V&V and prototype test plan/report. Decompose each into files and reviewable sub-items.

## 4. Product-specific scope guardrails

No face identification. Do not replace certified safety devices or permit unsupervised physical intervention.





## 5. Supply-chain and toolchain gate

Apply Zero-China-Origin and Zero-China-Control to every hardware/material/subassembly, manufacturing input, software/firmware/SDK/library/binary/model/weight, cloud/API/compute/hosting provider, factory/assembly/testing/warehousing and critical service. Verify beneficial ownership/control, production site, COO and upstream provenance. Unknown = HOLD. Keep asset-level media rights separate; media rights do not authorise China-origin software, models, hardware or infrastructure.

## 6. Register row format

For each item record: stable ID; requirement/source; subsystem; owner; status; revision; implementation path; interface/dependencies; test ID; numeric acceptance threshold approved before test; raw evidence path and SHA-256; origin/rights evidence; risk; approval gate; blocker; next action; reviewer; verification date.

Allowed statuses: NOT_STARTED, SPECIFIED, IN_PROGRESS, IMPLEMENTED_UNTESTED, TESTED_PASS, TESTED_FAIL, VALIDATED, HOLD, NOT_APPLICABLE_WITH_RATIONALE. N/A requires documented rationale and approval.

## 7. Gate model

L1 requirements baselined → L2 design reviewed → L3 engineering verified → L4 manufacturing package released → L5 physical prototype and agreed tests → L6 production readiness. L4 is not certification. A software test cannot establish physical performance, safety, regulatory conformity or manufacturing readiness.

## 8. Baseline and next actions

Initial status is **NOT YET AUDITED ITEM-BY-ITEM**. Populate rows by reconciling the entire repository tree, existing requirements and engineering documents, Core capability registry, product adapter code, tests, BOM and evidence. Prioritise missing implementation and tests, not cosmetic documentation. Record failures and unresolved items; never erase history. Do not trigger paid services, paid compute, or unnecessary Actions runs. No physical actuation or factory release is authorised by this register.

**100% completion rule:** every applicable item must have direct evidence and approved acceptance criteria; every N/A must have approved rationale; no unresolved blocker or untracked required item may remain.

## 9. Area coverage requirement — factory design input

**Requirement ID:** AIH-REQ-COV-001 · **Source:** docs/AI_HOME_AREA_COVERAGE_REQUIREMENT_V1.0.md

| Register ID | Item | Status | Acceptance evidence required | Next action |
|---|---|---|---|---|
| AIH-COV-001 | One AI HOME unit patrol-coverage design target of 150 m² per indoor floor | SPECIFIED | Approved floor-plan definition, zone map, route trace and 150 m² qualification report | Factory/engineering partner to propose architecture and test layout |
| AIH-COV-002 | 100 m² baseline area validation scenario | SPECIFIED | Pre-approved criteria and retained test evidence | Define metrics and thresholds before qualification |
| AIH-COV-003 | Distinguish patrol coverage from simultaneous continuous surveillance | SPECIFIED | Product wording, UI/status model and test evidence accurately distinguish the two | Keep patrol as baseline; do not claim all-room simultaneous observation |
| AIH-COV-004 | Sensor-specific range, FOV, overlap, occlusion and blind-spot analysis | NOT_STARTED | Exact sensor PN/datasheet, placement drawings, coverage maps and physical verification | Select provenance-verified sensors; unknown origin/control = HOLD |
| AIH-COV-005 | Battery endurance, patrol duty cycle and docking for 150 m² target | NOT_STARTED | Power budget, runtime test, reserve and docking/recovery evidence | Produce energy model and test protocol |
| AIH-COV-006 | Preserve compact envelope and mass target while meeting coverage | SPECIFIED | Controlled CAD envelope, complete mass ledger, thermal/power analysis and change approval if needed | Verify against current CAD; no unapproved enlargement |
| AIH-COV-007 | Physical qualification at 100 m² and 150 m² | NOT_STARTED | Pre-approved numeric thresholds, floor-plan ground truth, route logs, coverage maps, failure log and signed report | Execute only after prototype and test setup exist |

**Coverage claim control:** 150 m² is a design target only. It is not validated, guaranteed or authorised for marketing/manufacturing acceptance until the 150 m² qualification test passes PUI89-approved criteria. Passing 100 m² alone permits, at most, a validated 100 m² claim. Sensor range is not equivalent to floor-area coverage. See the linked requirement document for definitions and test protocol.


## 10. Camera architecture and multi-floor deployment register

| Register ID | Item | Status | Acceptance evidence required | Next action |
|---|---|---|---|---|
| AIH-CAM-001 | Evaluate four perimeter wide-angle RGB cameras plus one forward RGB-D/depth camera | SPECIFIED — PROPOSED ONLY | Approved camera architecture trade study, exact part numbers and validated CAD placement | Factory to price and assess feasibility; do not freeze BOM yet |
| AIH-CAM-002 | 360° azimuth/elevation FOV, overlap and occlusion | NOT_STARTED | Measured datasheet FOV, CAD ray/occlusion study and physical coverage map at multiple heights/ranges | Define target sizes/ranges and verify all blind zones |
| AIH-CAM-003 | Camera sync, compute, bandwidth, thermal and power budget | NOT_STARTED | Timing budget, throughput calculation, measured resource and thermal tests | Engineer camera pipeline and compute platform |
| AIH-CAM-004 | Compare four-camera perimeter layout with dual-fisheye alternative | NOT_STARTED | Resolution, distortion, seam, redundancy, cost and provenance comparison | Produce documented trade study |
| AIH-CAM-005 | Privacy and no-face-identification boundary | SPECIFIED | Architecture/code review confirms no biometric templates or face identification | Keep non-biometric person detection/tracking only |
| AIH-DEP-001 | One unit per floor as deployment planning rule | SPECIFIED | Site survey and per-floor coverage qualification | Two floors: plan two units; three floors: plan three units |
| AIH-DEP-002 | Floors over 150 m² or segmented/inaccessible layouts | HOLD FOR SITE SURVEY | Validated floor plan and additional-unit or expanded-envelope test | Do not extrapolate beyond validated area |

**Important:** camera count is not proof of 360° perception, detection range or 150 m² coverage. The proposed five-camera arrangement is an engineering candidate only; exact components, image performance, integration, origin and tests remain unverified.


## 11. Integrated system / export-readiness completeness register

| Register ID | Work item | Status | Required evidence / acceptance | Next action |
|---|---|---|---|---|
| AIH-EXP-001 | Integrated architecture and interface-control baseline | SPECIFIED | Approved system architecture, ICD and traceability matrix | Factory engineering review |
| AIH-EXP-002 | Camera layout, optical performance, synchronization and blind spots | CANDIDATE / NOT VERIFIED | Exact PNs, FOV/overlap/occlusion maps, bench and physical tests | Trade study and CAD placement |
| AIH-EXP-003 | Non-camera sensing and ranging | NOT_STARTED | Sensor selection, datasheets, calibration, target-specific performance and provenance | Define safety/perception needs and select candidates |
| AIH-EXP-004 | Internal signals and external radio/connectivity | NOT_STARTED | ICD, timing, electrical interfaces, RF/EMC evidence and threat model | Interface and radio architecture |
| AIH-EXP-005 | AI/perception/autonomy task coverage | PARTIAL / AUDIT REQUIRED | Per-capability product-level tests, metrics, logs and model lineage | Map implementation to AIH-AI-001…020 |
| AIH-EXP-006 | Patrol/task state machines and recovery | NOT_STARTED | Task-level state transition tests and fault-injection evidence | Implement and test mission catalogue |
| AIH-EXP-007 | Safety engineering and functional safety | NOT_STARTED | Hazard analysis, safety requirements, verification and physical test reports | Conduct risk assessment before detailed design freeze |
| AIH-EXP-008 | Cybersecurity / CRA lifecycle readiness | NOT_STARTED | Threat model, SBOM, secure update, vulnerability process and support period | Create secure product lifecycle plan |
| AIH-EXP-009 | Privacy / GDPR readiness | NOT_STARTED | Data-flow map, privacy assessment, retention/deletion and user controls | Keep no-face-ID baseline; assess camera/audio processing |
| AIH-EXP-010 | Battery, charging, electrical and thermal design | NOT_STARTED | Schematics, BMS evidence, transport docs, runtime and thermal tests | Build power/thermal budgets and battery compliance file |
| AIH-EXP-011 | Mechanical robustness and serviceability | NOT_STARTED | Controlled CAD, drawings, structural/stability/ingress/service tests | Complete mechanical verification |
| AIH-EXP-012 | EU-first legal and standards applicability | SCREENING ONLY | Specialist-approved applicability matrix, current standards editions and conformity route | Confirm intended use, classification and market obligations |
| AIH-EXP-013 | Factory manufacturing and end-of-line quality | NOT_STARTED | Process plan, calibration, EOL test, serialisation and traceability | Prepare manufacturing quality package |
| AIH-EXP-014 | 150 m² floor patrol qualification | NOT TESTED | Pre-approved metrics, representative floor plans, route/coverage/battery evidence | Execute 100 m² baseline then 150 m² qualification |
| AIH-EXP-015 | Zero-China-Origin / Zero-China-Control evidence | HOLD / NOT VERIFIED | Supplier ownership, COO, upstream BOM, software/model lineage and hashes | Screen every candidate before approval |
| AIH-EXP-016 | Export-market release dossier | NOT_STARTED | Market-specific technical file, test reports, declarations, registrations, labels and instructions | Build destination-country matrix; EU first |

No item above is PASS merely because this register exists. Each requires its own objective evidence, review and approval.


## 8. Factory & export specification control — Rev 1.0

**Authority:** [AI HOME Factory & Export Engineering Specification](docs/AI_HOME_FACTORY_EXPORT_ENGINEERING_SPEC_REV1.0.md)  
**Selected decisions:** hybrid area-care; single- and multi-storey deployment; Thailand and export markets.  
**Status:** specification committed; requirements verification, design implementation and physical qualification remain open. The document is a factory RFQ/design input, not production release or certification.

| Register ID | Controlled item | Owner/workstream | Acceptance evidence required | Status |
|---|---|---|---|---|
| AIH-FES-001 | Hybrid zone-watch + autonomous patrol requirements | Systems | approved PRS, mission state machine, route/dwell/revisit tests | SPECIFIED / NOT VERIFIED |
| AIH-FES-002 | Single-storey deployment and per-floor commissioning | Systems/Navigation | floor identity, map isolation, commissioning records | SPECIFIED / NOT VERIFIED |
| AIH-FES-003 | Multi-storey deployment; no autonomous stair/lift transfer | Safety/Systems | hazard analysis, floor-to-robot association tests | SPECIFIED / NOT VERIFIED |
| AIH-FES-004 | Thailand and destination-market compliance matrix | Regulatory | country-specific signed applicability matrix and evidence | OPEN |
| AIH-FES-005 | Factory mechanical envelope and mass | Mechanical/CAD | released drawings, measured prototype, stability evidence | TARGET / NOT VERIFIED |
| AIH-FES-006 | Camera architecture and coverage | Perception/Optics | part-level datasheets, FOV/occlusion/calibration reports | CANDIDATE / NOT VERIFIED |
| AIH-FES-007 | Non-camera sensors and independent safety sensing | Electrical/Safety | exact BOM, fault injection and edge/obstacle tests | OPEN |
| AIH-FES-008 | Signal/radio/antenna and offline operation | Electrical/Connectivity | ICD, radio approvals, RF survey, offline test | OPEN |
| AIH-FES-009 | AIH-AI-001…020 product-level implementation | AI/Software | code, model hashes, product-level DVP&R per capability | SPECIFIED / IMPLEMENTATION AUDIT REQUIRED |
| AIH-FES-010 | Hybrid mission task catalogue | Firmware/Systems | mission logs and end-to-end task tests | SPECIFIED / NOT VERIFIED |
| AIH-FES-011 | Power, battery, charging and thermal | Electrical | verified pack BOM, safety reports, runtime/thermal test | OPEN |
| AIH-FES-012 | Provisional qualification thresholds Q-001…Q-022 | V&V | approved DVP&R, raw data, calibrated instruments, signed review | PROVISIONAL / NOT APPROVED |
| AIH-FES-013 | DVP&R, FAT, SAT and endurance campaign | Quality/V&V | completed traceable test reports and NCR closure | OPEN |
| AIH-FES-014 | Thailand compliance addendum | Regulatory | NBTC/TISI/product-scope assessment, labels/manuals | OPEN |
| AIH-FES-015 | EU/export compliance addenda | Regulatory | market-specific technical file, conformity evidence and declarations | OPEN |
| AIH-FES-016 | Zero-China-Origin / Zero-China-Control provenance | Supply Chain | upstream COO/site/ownership/software lineage evidence for each BOM/dependency | HOLD UNTIL VERIFIED |
| AIH-FES-017 | Configuration, serial traceability and change control | Quality/Manufacturing | released configuration index, ECO and production records | OPEN |
| AIH-FES-018 | Factory approval gates G0–G6 | PUI89 Design Authority/Factory | signed gate reviews and evidence package | OPEN |

No row may move to PASS solely because the specification exists. Link each subsequent drawing, CAD item, BOM line, test case, raw evidence and approval to its own stable register entry. Decompose these parent controls into item-level child IDs during detailed design; this table is not a substitute for the complete BOM/test-level register.


## 9. Capability source audit — 28 December 2026

**Audit:** [AI HOME Capability Implementation Audit & Test Backlog Rev 1.0](docs/AI_HOME_CAPABILITY_IMPLEMENTATION_AUDIT_AND_TEST_BACKLOG_V1.0.md)  
**Scope:** static inspection of listed repository files only. Tests were not executed in this audit. No hardware, model inference, simulation or physical tests were run. No AI capability is PASS.

| Capability | Audit status | Required next evidence |
|---|---|---|
| AIH-AI-001 Sensor ingestion/health | PARTIAL | physical adapters, health manager, fault tests |
| AIH-AI-002 Calibration/synchronization | SPECIFICATION ONLY | calibration and time-sync implementation + measured residual/skew |
| AIH-AI-003 360° environment | NOT IMPLEMENTED | calibrated sensor coverage map + physical sweep |
| AIH-AI-004 Person detection | PARTIAL | pinned/licensed model, dataset metrics and inference evidence |
| AIH-AI-005 Anonymous tracking | NOT IMPLEMENTED | ephemeral multi-frame tracker and privacy tests |
| AIH-AI-006 Object/obstacle detection | PARTIAL | approved ontology, range and product-level metrics |
| AIH-AI-007 Depth/spatial | PARTIAL | metric range calibration and uncertainty validation |
| AIH-AI-008 Localization/mapping | NOT IMPLEMENTED | SLAM/map/pose implementation and drift tests |
| AIH-AI-009 Traversability/path planning | NOT IMPLEMENTED | planner, costmap and route tests |
| AIH-AI-010 Dynamic prediction | NOT IMPLEMENTED | temporal prediction and conservative-yield tests |
| AIH-AI-011 Audio event | NOT IMPLEMENTED / OPTIONAL | if retained: hardware, mute/privacy and acoustic tests |
| AIH-AI-012 Environmental anomaly | SPECIFICATION ONLY | selected calibrated sensors and anomaly tests |
| AIH-AI-013 Event fusion/risk | PARTIAL | time-aligned fusion, uncertainty and conflict tests |
| AIH-AI-014 Patrol/zone coverage | NOT IMPLEMENTED | mission scheduler and 100/150 m² per-floor qualification |
| AIH-AI-015 Alerts | PARTIAL | local notification pipeline, acknowledgement and latency tests |
| AIH-AI-016 Self-diagnostics | NOT IMPLEMENTED | system health collector and injected-fault tests |
| AIH-AI-017 Degraded mode | PARTIAL | system-wide mode manager and independent interlocks |
| AIH-AI-018 Recovery/docking | NOT IMPLEMENTED | dock controller and failed-dock tests |
| AIH-AI-019 Model lifecycle/provenance | PARTIAL | pinned hashes, licence/origin enforcement and rollback |
| AIH-AI-020 Performance monitoring | NOT IMPLEMENTED | runtime metrics and resource/thermal profiling |

**Test inventory:** 31 test methods found by static inspection across five test files; execution status in this audit is NOT RUN. Do not convert this count into a test-pass claim.

**CAD finding:** inspected envelope generator creates only a single 260 × 315 × 334 mm reference box. It does not contain chassis or components and cannot prove camera placement, FOV, blind spots, fit, mass, stability or manufacturability.

**Release decision:** HOLD — not ready for factory production release or EU market placement. See audit report for source paths, per-capability findings and 18 proposed integration tests.


## 10. Sensor/Signal ICD, camera placement, input hardening & power model — 28 December 2026

**Implementation package:** [Sensor/Signal ICD & Camera Placement Baseline](docs/AI_HOME_SENSOR_SIGNAL_ICD_AND_CAMERA_PLACEMENT_V1.0.md)  
**Machine-readable registers:** `config/ai_home_sensor_signal_icd_v1.json` (28 device/function records); `config/ai_home_camera_sensor_placement_v1.json`; `config/ai_home_power_thermal_budget_v1.json`.  
**Tools:** `tools/validate_ai_home_interfaces.py`; `tools/calc_ai_home_power_thermal.py`.

| Register ID | Work item | Evidence now present | Status |
|---|---|---|---|
| AIH-ICD-001 | Sensor/Signal ICD device register | 28 records; device-class-specific mandatory fields; origin/control/rights evidence fields | TEMPLATE IMPLEMENTED / DEVICE HOLD |
| AIH-ICD-002 | Five-camera candidate topology | Front/rear/left/right RGB + front depth candidate records | CANDIDATE ONLY |
| AIH-ICD-003 | Camera/sensor placement coordinate baseline | Right-handed X-forward/Y-left/Z-up frame; candidate yaw directions | PARTIAL / NOT DIMENSIONED |
| AIH-ICD-004 | FOV and blind-zone analysis | Required analysis workflow recorded | NOT RUN; lens and CAD geometry absent |
| AIH-ICD-005 | Power/runtime budget | Explicit-input calculator and null-valued input template | IMPLEMENTED / NO PRODUCT RESULT |
| AIH-ICD-006 | Compute thermal budget | One-node steady-state estimate tool | IMPLEMENTED / NOT PHYSICAL VALIDATION |
| AIH-ICD-007 | Malformed sensor input hardening | Strict numeric/frame checks in indoor perception | IMPLEMENTED / TESTS NOT RUN IN REPO |
| AIH-ICD-008 | Safety-gate type hardening | Non-boolean evidence/action flags fail closed | IMPLEMENTED / TESTS NOT RUN IN REPO |
| AIH-ICD-009 | New software regression tests | 18 methods across 3 new test files | AUTHORED / NOT RUN IN REPO |

**Current test inventory:** 31 pre-existing methods + 18 newly authored methods = 49 source-level test methods. This is a count, not a pass result. No repository-wide test runner was executed; no Actions workflow was triggered.

**Isolated calculation check:** 5 Python unit checks against the calculator equations/fixtures were executed in an isolated harness: 5 passed, 0 failed. This does not constitute execution of the committed repository test files or product validation.

**Critical open gates:** exact devices and part numbers; verified datasheets and firmware; electrical rails/pinouts/bus rates; origin and ownership/control; calibration; physical mounting transforms; component-level CAD; camera intrinsics/FOV; occlusion and blind-zone ray tracing; battery and thermal measurements; simulation and hardware/physical tests.

**Release remains HOLD.** No 360° coverage, runtime, thermal, safety, non-China BOM, CE or production-readiness claim is supported by this implementation package.


## 11. Autonomy stack implementation — 28 December 2026

**Authority:** [AI HOME Autonomy Software Stack Rev 1.0](docs/AI_HOME_AUTONOMY_SOFTWARE_STACK_V1.0.md)  
**Code:** `src/pui89_home/autonomy.py`  
**Tests:** `tests/test_ai_home_autonomy.py` (24 methods authored)

| Register ID | Capability | Implemented software scope | Evidence status |
|---|---|---|---|
| AIH-AUTO-001 | Anonymous tracking | Ephemeral IoU association, TTL expiry, no identity/face fields | CODE IMPLEMENTED / TESTS AUTHORED |
| AIH-AUTO-002 | SLAM/Mapping | 2-D log-odds occupancy mapping from externally supplied pose + range rays | MAPPING ONLY; SLAM NOT IMPLEMENTED |
| AIH-AUTO-003 | Path planning | A* over known-free cells; unknown space blocked by default; diagonal corner-cutting blocked | CODE IMPLEMENTED / TESTS AUTHORED |
| AIH-AUTO-004 | Dynamic prediction | Bounded constant-velocity short-horizon predictor | CODE IMPLEMENTED / TESTS AUTHORED |
| AIH-AUTO-005 | Patrol scheduling | Priority and revisit-age waypoint scheduler | CODE IMPLEMENTED / TESTS AUTHORED |
| AIH-AUTO-006 | Self-diagnostics | Sensor, battery telemetry, compute temperature, motor-fault and watchdog status | LOGIC IMPLEMENTED / REAL TELEMETRY ABSENT |
| AIH-AUTO-007 | Docking | Beacon/alignment/contact/charge-current state machine | PROPOSAL LOGIC ONLY / HARDWARE ABSENT |
| AIH-AUTO-008 | Performance monitoring | Bounded rolling metrics summary | LOGIC IMPLEMENTED / COLLECTORS ABSENT |
| AIH-AUTO-009 | 360° azimuth analysis | Idealized horizontal FOV union and angular blind-gap computation | SOFTWARE ANALYSIS ONLY / PHYSICAL NOT TESTED |
| AIH-AUTO-010 | 150 m² scenario | 15 × 10 m waypoint lattice and nominal route length | SCENARIO ONLY / AREA COVERAGE NOT PROVEN |

**Safety correction:** A* now blocks unknown occupancy cells by default and disallows diagonal corner cutting through blocked cells. The 150 m² scenario explicitly returns `coverage_fraction: null`; a waypoint lattice must not be mislabeled as measured area coverage.

**Test inventory:** 49 prior source-level methods + 24 autonomy methods = 73 test methods. Repository suite remains NOT RUN. No GitHub Actions workflow was triggered.

**Not yet implemented as product capability:** sensor/camera drivers; clock synchronization; visual/LiDAR-inertial SLAM, scan matching, loop closure and drift correction; dynamic costmaps and robot-footprint inflation; obstacle-aware mission execution; object world-coordinate tracking; prediction uncertainty; ROS 2 runtime; actuator controller; safety-rated interlocks; real diagnostics collectors; dock beacon/contacts/charger driver; CPU/GPU/RAM/latency/thermal collectors.

**Release:** factory production HOLD; EU/CE HOLD; physical 360° NOT TESTED; 150 m² per-floor NOT TESTED; non-China BOM NOT VERIFIED.


## 12. AI HOME-specific physical and end-to-end qualification plan

**Procedure:** [AI HOME Physical & End-to-End Qualification Plan Rev 1.0](docs/AI_HOME_PHYSICAL_END_TO_END_QUALIFICATION_PLAN_V1.0.md).  
**Purpose:** bind physical 360° sweeps, surveyed 15 × 10 m floor trials, SLAM ground-truth, tracking/prediction, hardware fault injection, docking, performance, runtime and thermal endurance to the actual AI HOME prototype serial/configuration.  
**Status:** PROCEDURE DOCUMENTED / NO PHYSICAL TEST RESULTS. A planned 150 m² waypoint grid is not a coverage result.

**Expanded test source count before sensor-contract tests:** 73 methods across eight test files by static source inspection. With 16 additional sensor-contract test methods, the current authored source count is 116 methods across 12 test files; this is not an execution result. This is not a test execution result. No repository-wide test suite has been run in this environment.


## 2026-12-28 — Mission orchestration implementation
- `src/pui89_home/mission.py`: actuator-free deterministic mission state machine for patrol, zone-watch, interrupt/resume, return-to-dock, waypoint progress, cancellation and latched SAFE_HOLD.
- `tests/test_ai_home_mission.py`: 12 test methods authored; execution status NOT RUN.
- `docs/AI_HOME_MISSION_ORCHESTRATION_V1.0.md`: scope, limitations and qualification requirements.
- Safety boundary: every snapshot reports `actuator_authority=false`; waypoint and docking events are assumed inputs, not sensor-verified facts.
- Not implemented/verified: ROS 2 integration, route execution, localization/SLAM, persistent mission state, authenticated remote commands, physical E-stop, motor/charger actuation, HIL and physical tests.
- Repository-wide tests and simulation: NOT RUN in this environment. Test methods authored are not test passes.


## 13. Sensor event contract and fail-closed input validation — 29 December 2026

**Specification:** [AI HOME Sensor Event Contracts V1.0](docs/AI_HOME_SENSOR_EVENT_CONTRACTS_V1.0.md)  
**Implementation:** `src/pui89_home/sensor_contracts.py`  
**Tests authored:** `tests/test_ai_home_sensor_contracts.py` — 17 methods; NOT RUN.

| Register ID | Control | Implemented software behavior | Evidence status |
|---|---|---|---|
| AIH-SENS-VAL-001 | Source allow-list | Only explicitly configured source IDs accepted | CODE IMPLEMENTED / DEVICE COMMISSIONING HOLD |
| AIH-SENS-VAL-002 | Coordinate frame | Only configured frame IDs accepted | CODE IMPLEMENTED / TRANSFORM CALIBRATION HOLD |
| AIH-SENS-VAL-003 | Schema and numeric integrity | Sequence, finite timestamp/coordinates, confidence and validity flag checks | CODE IMPLEMENTED / TESTS NOT RUN |
| AIH-SENS-VAL-004 | Freshness and clock bounds | Maximum age and future timestamp tolerance | CODE IMPLEMENTED / CLOCK SYNC NOT VERIFIED |
| AIH-SENS-VAL-005 | Replay/order protection | Per-source increasing sequence and non-regressing timestamp | CODE IMPLEMENTED / PERSISTENCE AND DEVICE COUNTERS NOT VERIFIED |
| AIH-SENS-VAL-006 | Fail-closed result | Invalid input returns HOLD; accepted result has no actuator authority | CODE IMPLEMENTED / SYSTEM INTEGRATION NOT TESTED |

**Important limits:** this layer does not authenticate devices, prove sensor provenance, synchronize clocks, calibrate transforms, detect spoofing, fuse sensors, or provide a safety-rated function. The allow-lists and numeric bounds are software configuration inputs, not product-qualified values. Rejected events do not advance in-memory sequence state; restart persistence/replay behavior is not implemented. No real sensor driver or HIL test is claimed.

**Current authored test source inventory:** 90 methods across nine test files by static inspection. Repository tests are NOT RUN; no GitHub Actions workflow was triggered. No test-pass claim is made.

**Release impact:** software input-contract layer implemented; product sensor integration remains HOLD. Mechanical, CG, drive/stop distance, battery/BMS, electrical safety, electronics, AI performance, Wi-Fi/RF, sensor performance, durability, manufacturing/QC and regulatory qualification remain separate open gates. Product/EVT/production release remains HOLD.


## 14. Twelve-domain qualification and release gates — 29 December 2026

**Controlled matrix:** [AI HOME 12-Domain Qualification & Release Gate Matrix V1.0](docs/AI_HOME_12_DOMAIN_QUALIFICATION_RELEASE_MATRIX_V1.0.md)

The supplied baseline remains: mechanical strength NOT TESTED; stability/CG WAITING FOR DATA; drive/collision distance FAIL; battery/BMS NOT TESTED; electrical safety NOT TESTED; electronics NOT TESTED; AI NOT TESTED; Wi-Fi/RF NOT TESTED; sensors NOT TESTED; durability NOT TESTED; manufacturing/QC WAITING FOR DATA; regulations PENDING ASSESSMENT.

| Gate ID | Domain group | Current controlling blocker | Release consequence |
|---|---|---|---|
| AIH-Q-01 | Mechanical strength | No physical strength test evidence | EVT acceptance HOLD |
| AIH-Q-02 | Stability / CG | Complete mass and measured CG data absent | Powered mobility envelope HOLD |
| AIH-Q-03 | Drive / stopping distance | FAIL; root cause and repeatable retest required | Critical stop-ship/stop-test blocker |
| AIH-Q-04 | Battery / BMS | Pack/BMS and protection qualification absent | Energised prototype HOLD |
| AIH-Q-05 | Electrical safety | Pre-power safety evidence absent | Energisation HOLD |
| AIH-Q-06 | Electronics | Verified hardware and fault-test evidence absent | EVT electronics HOLD |
| AIH-Q-07 | AI | Task-specific metrics/robustness evidence absent | AI performance claim HOLD |
| AIH-Q-08 | Wi-Fi / RF | Exact radio/antenna and RF compliance evidence absent | RF/market gate HOLD |
| AIH-Q-09 | Sensors | Exact devices, calibration, sync and physical sweep absent | Perception integration HOLD |
| AIH-Q-10 | Durability | Endurance/environmental tests absent | DVT HOLD |
| AIH-Q-11 | Manufacturing / QC | Prime contractor and controlled QC evidence absent | Factory release HOLD |
| AIH-Q-12 | Regulations | Target-market applicability and technical file assessment pending | Market release HOLD |

A release date is intentionally not assigned. Engineering Preview (software/docs only) is distinct from EVT, DVT, production and market release. No physical or regulatory status is inferred from software implementation. Drive/stopping FAIL remains the immediate critical blocker.


## 15. Mission checkpoint and restart recovery — 29 December 2026

**Specification:** [AI HOME Mission Checkpoint & Restart Recovery V1.0](docs/AI_HOME_MISSION_CHECKPOINT_RECOVERY_V1.0.md)  
**Implementation:** `src/pui89_home/mission_checkpoint.py`  
**Tests authored:** `tests/test_ai_home_mission_checkpoint.py` — 14 methods; NOT RUN.

| Register ID | Control | Implemented software behavior | Evidence status |
|---|---|---|---|
| AIH-MCP-001 | Versioned checkpoint | Canonical JSON envelope with schema version and SHA-256 corruption check | CODE IMPLEMENTED / TESTS NOT RUN |
| AIH-MCP-002 | Plan binding | Checkpoint binds to allowed-zone and waypoint-plan fingerprint | CODE IMPLEMENTED / MAP MIGRATION NOT QUALIFIED |
| AIH-MCP-003 | Semantic validation | Duplicate keys, schema, timestamps, zones and waypoint progress validated | CODE IMPLEMENTED / TESTS NOT RUN |
| AIH-MCP-004 | Restart behavior | Successful restore always enters latched SAFE_HOLD; never auto-resumes | CODE IMPLEMENTED / RESTART/HIL NOT TESTED |
| AIH-MCP-005 | Invalid state handling | Corrupt, stale, future or incompatible checkpoint latches SAFE_HOLD | CODE IMPLEMENTED / FAULT INJECTION NOT RUN |

**Security boundary:** SHA-256 is an unkeyed integrity digest, not authentication. Secure storage, MAC/signatures, atomic persistence, access control, rollback protection and target-device restart tests remain absent. Explicit safety clear resets the mission; a new mission is required.

**Current static test inventory:** 114 `test_*` methods across 12 Python test files, counted from the branch test directory. This is source inventory only. The sensor-contract logic had 17 isolated mirror checks pass; the committed sensor test file, mission checkpoint tests and repository-wide suite remain NOT RUN.


## 12. Follow-on implementation — canonical sensor gateway

**Implementation record:** `src/pui89_home/sensor_gateway.py`; test inventory: `tests/test_ai_home_sensor_gateway.py`; specification: `docs/AI_HOME_CANONICAL_SENSOR_GATEWAY_V1.0.md`.

| Register ID | Item | Status | Evidence / limitation | Next action |
|---|---|---|---|---|
| AIH-SGW-001 | Canonical sensor event envelope | IMPLEMENTED_UNTESTED | Typed event includes source/receive time, sequence, frame, clock domain, calibration, firmware, provenance and quality fields | Bind to reviewed device adapters |
| AIH-SGW-002 | Source/frame/clock-domain allow-lists | IMPLEMENTED_UNTESTED | Configured identity checks; not cryptographic authentication | Verify device identity and transforms |
| AIH-SGW-003 | Freshness and receive-latency checks | IMPLEMENTED_UNTESTED | Software bounds only; requires already comparable clocks | Measure clock offset/drift and skew |
| AIH-SGW-004 | Calibration/synchronization metadata gate | IMPLEMENTED_UNTESTED | Missing/invalid calibration or unsynchronized input returns HOLD | Integrate calibrated device records |
| AIH-SGW-005 | Explicit per-device health state | IMPLEMENTED_UNTESTED | Driver-reported state; HEALTHY is not physical proof | Implement drivers, watchdog and disconnect detection |
| AIH-SGW-006 | Gateway test coverage | SPECIFIED / NOT EXECUTED | 17 test methods authored; no repository test run claimed | Execute locally when runtime is available |
| AIH-SGW-007 | Physical sensor and HIL qualification | NOT_STARTED | No physical sensor evidence | Plan bench/HIL after hardware selection |

All results retain `actuator_authority=false`. This gateway does not provide sensor fusion, cryptographic authentication, clock synchronization, calibration, ROS 2 integration or a safety-rated function. Factory and procurement remain HOLD.


## 13. Parallel implementation wave — time alignment, evidence conflict, safety review and diagnostics (29 December 2026)

**Change boundary:** software-only reference scaffolds; all runtime tests remain NOT EXECUTED; no GitHub Actions workflow was triggered.

| Register ID | Capability | Implementation | Status | Closure evidence still required |
|---|---|---|---|---|
| AIH-TIME-001 | Clock-domain identity | Evidence records bind source, clock domain and clock-sync ID | IMPLEMENTED_UNTESTED | Authenticated device mapping and measured clock discipline |
| AIH-TIME-002 | Clock-offset correction | Applies externally measured offset to a reference time | IMPLEMENTED_UNTESTED | Hardware offset/drift measurements and uncertainty calibration |
| AIH-TIME-003 | Freshness / skew | Rejects stale/future evidence and excessive cross-modal skew | IMPLEMENTED_UNTESTED | Physical timing tests under load, packet loss and clock drift |
| AIH-FUSE-001 | Semantic-key evidence grouping | Groups only explicitly matching semantic keys and units | IMPLEMENTED_UNTESTED | Approved ontology and modality-specific semantic mapping |
| AIH-FUSE-002 | Conflict / UNKNOWN handling | Preserves disagreement; unit/type/skew ambiguity returns UNKNOWN | IMPLEMENTED_UNTESTED | Ground-truth validation, false conflict and missed conflict metrics |
| AIH-FUSE-003 | Numeric tolerance | Explicit per-key tolerance; no averaging of incomparable values | IMPLEMENTED_UNTESTED | Engineering-approved tolerance and uncertainty budget per signal |
| AIH-SAFE-001 | Fusion-to-human-review bridge | Requires >=2 source IDs per key, exact agreement, no rejected evidence; restricted actions blocked | IMPLEMENTED_UNTESTED | Prove source independence, authenticated evidence, policy review and end-to-end negative tests |
| AIH-DIAG-001 | Resource diagnostics | Evaluates supplied CPU/RAM/GPU/temperature/heartbeat samples | IMPLEMENTED_UNTESTED | OS/GPU telemetry adapters, calibrated limits, long-duration profiling |
| AIH-DIAG-002 | Critical-fault latch | Requires explicit inspection acknowledgement before fresh samples can restore UNKNOWN state | IMPLEMENTED_UNTESTED | Independent hardware watchdog and fault-recovery qualification |
| AIH-DIAG-003 | Diagnostic test coverage | 13 test methods authored | NOT_EXECUTED | Execute test suite locally and retain logs |
| AIH-VERIFY-001 | New test inventory | 17 gateway + 20 time-alignment + 13 diagnostics + 10 safety-bridge = 60 new test methods | NOT_EXECUTED | Run all repository tests; static method count is not a pass count |

**Repository inventory:** the previous README static inventory reported 116 methods across 12 Python test files before this wave. Adding 60 methods across four new test files yields a documented source inventory of **176 methods across 16 test files**. This arithmetic is a source inventory only; none of these 176 tests is claimed to have passed or been executed in this change.

**Explicit limitations:** no physical clock synchronization, sensor authentication, sensor drivers, calibration service, modality-specific uncertainty model, full probabilistic fusion, ROS 2 node/runtime, OS telemetry collector, hardware watchdog, independent E-stop, actuator path, HIL or physical validation is delivered by these modules. Software HEALTHY/AGREEMENT is not physical truth or a safety claim. Factory, procurement, EVT hardware and manufacturing release remain HOLD.


## 14. Parallel implementation wave extension — model provenance, synthetic GT and floor coverage (29 December 2026)

| Register ID | Capability | Implementation | Status | Closure evidence still required |
|---|---|---|---|---|
| AIH-MODEL-001 | Model artifact SHA-256 | Verifies supplied local artifact bytes against pinned hash | IMPLEMENTED_UNTESTED | Verify actual selected weight files and retain signed artifact manifest |
| AIH-MODEL-002 | Model licence/provenance | Requires commercial, modification and product deployment permissions; legal review; source and provenance | IMPLEMENTED_UNTESTED | Independent legal review of exact licence/version and redistribution/deployment rights |
| AIH-MODEL-003 | Non-China model control | Requires ISO alpha-2 origin/developer/owner-control/hosting fields; CN rejected, unknown = HOLD | IMPLEMENTED_UNTESTED | Independently verify manufacturer/developer, beneficial control, upstream weights and hosting |
| AIH-COV-001 | Mission-scoped floor coverage | Area-weighted cell accounting with mission/floor identity | IMPLEMENTED_UNTESTED | Surveyed floor map, approved cell geometry and plan revision |
| AIH-COV-002 | Qualified visit evidence | Counts only valid poses with sufficient localization confidence; preserves historic visits within mission | IMPLEMENTED_UNTESTED | Ground-truth localization, drift, revisit and physical route evidence |
| AIH-COV-003 | Coverage metrics | Reports covered/missed cells, area fraction and rejected visits | IMPLEMENTED_UNTESTED | Repeatable 100/150 m² simulation, bench and physical trials |
| AIH-GT-001 | Synthetic sample provenance | Requires simulator/version/seed, world/sensor config hashes, payload SHA-256 and asset provenance | IMPLEMENTED_UNTESTED | Verify simulator determinism, asset rights, simulator version and reproducible outputs |
| AIH-GT-002 | Automatic label geometry | Validates instance IDs, normalized boxes, visibility/occlusion and 3D centers | IMPLEMENTED_UNTESTED | Compare labels against simulator geometry; validate masks/depth/poses and edge cases |
| AIH-GT-003 | No human/pseudo labels | Rejects human annotation, pseudo-labels and manual corrections | IMPLEMENTED_UNTESTED | Dataset pipeline audit and immutable generation logs |
| AIH-VERIFY-002 | Added test inventory | 15 model provenance + 16 floor coverage + 15 synthetic GT = 46 new methods | NOT_EXECUTED | Execute all test modules and preserve logs |

**Updated source inventory:** 116 methods in the earlier README baseline + 60 methods from the first parallel wave + 46 methods from this extension = **222 authored test methods across 19 Python test files**. This is a documented source count only. No test has been run or marked PASS by this extension.

**Limits:** the model gate verifies bytes and metadata, not the truth of legal/ownership/origin declarations; it does not download/load weights. Coverage accounting consumes externally qualified visits and a supplied surveyed-cell map; it is not SLAM, localization or route execution. The synthetic GT validator checks metadata, geometry and payload hash; it does not generate synthetic images or prove sim-to-real validity. All three workstreams remain IMPLEMENTED_UNTESTED; factory and product release remain HOLD.


## 15. Offline verification tooling

| Register ID | Tool | Status | Purpose / limits |
|---|---|---|---|
| AIH-VERIFY-003 | `tools/run_ai_home_offline_tests.py` | COMMITTED / NOT EXECUTED | Dependency-free unittest discovery and JSON summary for local execution; no GitHub Actions required |
| AIH-VERIFY-004 | `tools/count_ai_home_test_inventory.py` | COMMITTED / NOT EXECUTED | Static `test_*` method inventory; not a test runner or pass report |
| AIH-VERIFY-005 | Offline verification guide | COMMITTED | Documents local commands, evidence capture and the distinction between unit tests and physical qualification |

These tools were not executed in this session. The 222-method/19-file inventory remains a documented static source count. No Actions minutes were consumed.


## 16. Sensor calibration and frame-transform workstream

| Register ID | Capability | Implementation | Status | Closure evidence still required |
|---|---|---|---|---|
| AIH-CAL-001 | Calibration record contract | Requires calibration ID, direct parent/child frames, translation, rotation matrix, residual, validity interval, approval and evidence reference | IMPLEMENTED_UNTESTED | Exact camera/range/IMU calibration procedure and signed calibration artifacts |
| AIH-CAL-002 | Rigid transform validation | Checks finite translation, orthonormal right-handed rotation, residual and time validity | IMPLEMENTED_UNTESTED | Compare against surveyed reference fixtures and instrument uncertainty |
| AIH-CAL-003 | Direct forward/inverse transform | Applies one approved transform in either direction; no implicit transform chain | IMPLEMENTED_UNTESTED | Multi-sensor frame tree integration, TF authority and ROS 2 replay |
| AIH-CAL-004 | Calibration tests | 15 test methods authored | NOT_EXECUTED | Run local test suite and retain raw results |

**Updated inventory:** 116 baseline + 60 first wave + 46 second wave + 15 calibration = **237 authored test methods across 20 Python test files**. This remains a static source inventory; no tests have been executed. Calibration estimation, camera intrinsics, lens distortion, clock synchronization, multi-hop transform graph and physical metrology remain not implemented/not verified.


## 17. GPT-side evidence pipeline hardening and verification — 29 December 2026

| Register ID | Work item | Implementation / evidence | Status | Remaining closure |
|---|---|---|---|---|
| AIH-E2E-001 | Gateway-to-evidence source binding | Exact accepted source-set match retained | IMPLEMENTED / FOCUSED TESTED | Full repository regression and system integration |
| AIH-E2E-002 | Calibration identity binding | Timed evidence calibration ID must match the accepted source event | IMPLEMENTED / FOCUSED TESTED | Add event sequence/frame identity to the production evidence contract when modality adapters are integrated |
| AIH-E2E-003 | Clock-domain identity binding | Timed evidence clock domain must match the accepted source event | IMPLEMENTED / FOCUSED TESTED | Verify against measured device clock configuration |
| AIH-E2E-004 | Duplicate source event rejection | More than one accepted gateway event for a source in one batch fails closed | IMPLEMENTED / FOCUSED TESTED | Define multi-sample batch contract before relaxing this restriction |
| AIH-E2E-005 | Regression tests | 3 new tests; focused pipeline suite 16/16 passed in isolated GPT-side source-readback harness | PASS — FOCUSED ONLY | Run the complete 21-file repository suite from an exact checkout |
| AIH-E2E-006 | Syntax validation | Python compileall passed for reconstructed source and tests | PASS — HARNESS ONLY | Repeat from exact repository checkout |

**Current static source inventory:** 253 authored test methods across 21 Python test files (250 prior + 3 new). This count is not an execution count. The 16/16 result applies only to the focused evidence-pipeline test file in an isolated GPT-side harness built from GitHub-readback source and tests; it is not a full repository run or byte-for-byte checkout. No GitHub Actions minutes were used. No ROS 2, model inference, HIL, simulation, hardware or physical validation was run.

**Independent engineering blockers remain:** the 28-device signal ICD is still an unapproved template; nine placement candidates lack defined positions/FOV; the BOM and assembly instance registers contain ten placeholder rows each; the 13 CAD input-closure items remain HOLD; power/thermal inputs are null; the 12-domain qualification matrix retains drive/stopping distance as FAIL and the other physical qualification domains as untested or awaiting data. Hardware EVT acceptance, manufacturing release and market release remain HOLD.
