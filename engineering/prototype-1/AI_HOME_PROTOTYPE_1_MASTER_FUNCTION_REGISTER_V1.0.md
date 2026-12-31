# PUI89 AI HOME — Prototype 1 Master Function Register

**Document ID:** AIH-P1-MFR-001  
**Revision:** 1.2  
**Issued:** 31 December 2026 (Revision 1.2)  
**Status:** WORKING ENGINEERING REGISTER — NOT FOUNDER-FROZEN; NOT A MANUFACTURING RELEASE  
**Product:** PUI89 AI HOME — Premium Non-China Prototype 1  
**Control:** This register is subordinate to the current premium Non-China baseline, safety requirements, camera privacy requirements and founder approvals.

## 1. Binding scope rule

Prototype 1 is to implement **the greatest practical number of planned product functions before the factory design package is closed**. Three is **not** a cap on the number of functions implemented.

If a function cannot be completed for Prototype 1 after documented engineering assessment, it may be deferred only with a recorded reason and evidence. The total number of genuinely infeasible/deferred functions must be **no more than three (3)** at the final factory design-freeze review. A function must not be labelled infeasible merely because it is difficult, not yet designed, not yet sourced, or not yet tested.

The preferred outcome is zero deferred functions. No function may be removed merely to meet cost, schedule, envelope or weight targets if doing so would reduce safety, privacy, reliability, durability or the premium Non-China requirement. Where necessary, revise the architecture, schedule or physical envelope and document the trade-off.

This is a development target and closure rule, not a claim that every function is already implemented or physically feasible.

## 2. Status vocabulary

- **PLANNED — P1:** retain in the Prototype 1 engineering scope; design and test it.
- **INTEGRATION REQUIRED:** depends on another subsystem or interface; keep in scope until the dependency is resolved.
- **RESEARCH / FEASIBILITY:** investigate with documented evidence; do not claim as a product capability yet.
- **HOLD — EVIDENCE:** blocked by missing design, exact part, provenance, safety analysis or test evidence; not a deferral.
- **DEFERRED — APPROVED:** may be used only after a documented feasibility review and founder approval; counts toward the maximum of three.
- **OUT OF SCOPE / PROHIBITED:** explicitly prohibited product behaviour or regulated replacement claim; does not count as a deferred planned function because it is not a planned P1 capability.

No row may be marked IMPLEMENTED or VERIFIED until linked to the actual implementation revision and repeatable test evidence.

## 3. Function register

| ID | Function / capability | Prototype 1 target and acceptance evidence | Dependencies / safety boundary | Initial disposition |
|---|---|---|---|---|
| MFR-001 | Indoor supervised mobility | Demonstrate controlled movement on defined indoor test surfaces; recorded speed, load and test conditions | Mechanical design, drive, power, safe operating domain | PLANNED — P1 |
| MFR-002 | Differential/selected drive control | Demonstrate commanded low-speed motion using the final approved drive architecture | Exact drive architecture remains open; no assumption of omnidirectional drive | INTEGRATION REQUIRED |
| MFR-003 | Obstacle detection | Detect defined obstacle classes within a validated test envelope; log misses and false detections | Sensor placement, lighting, perception validation | PLANNED — P1 |
| MFR-004 | Obstacle avoidance | Select and execute a safe alternative path in a bounded supervised test area | Must not override stop logic; no unsupervised navigation claim | PLANNED — P1 |
| MFR-005 | Protective stop on obstacle uncertainty | Stop/hold when obstacle sensing is unavailable, stale or uncertain | Independent deterministic safety control | PLANNED — P1 |
| MFR-006 | Physical emergency stop | Physical E-stop removes/inhibits hazardous drive energy through a reviewed circuit | Hardware safety chain; independent of AI, app and network | PLANNED — P1 |
| MFR-007 | Motor disable / restart interlock | Prevent unexpected restart after E-stop, fault or power recovery; deliberate local reset required | Safety controller, drive electronics | PLANNED — P1 |
| MFR-008 | Localisation / position awareness | Report estimated position/zone with quality and uncertainty; test against ground truth | Environment and sensor feasibility; no unsupported accuracy claim | RESEARCH / FEASIBILITY |
| MFR-009 | Dock approach and alignment | Approach a dedicated dock under supervised validation and achieve repeatable electrical/mechanical alignment | Dock geometry, navigation, charging safety | INTEGRATION REQUIRED |
| MFR-010 | Automatic charging initiation | Begin charging only after valid dock/contact and electrical interlocks are confirmed | Battery/BMS/charger qualification; no purchase approved | INTEGRATION REQUIRED |
| MFR-011 | Charging completion and charge-state reporting | Report charging, complete, unavailable and fault states from validated measurements | Battery telemetry and charger interface | INTEGRATION REQUIRED |
| MFR-012 | Safe low-battery behaviour | Warn and enter a validated safe state before energy reserve is inadequate for safe stop/recovery | Battery capacity, load and reserve tests | PLANNED — P1 |
| MFR-013 | Temperature measurement | Display measured temperature, unit, sensor identity, timestamp, quality and provenance | Exact sensor and calibration method TBD | PLANNED — P1 |
| MFR-014 | Relative-humidity measurement | Display measured RH with quality, timestamp and sensor health | Sensor placement, condensation and calibration | PLANNED — P1 |
| MFR-015 | Water-leak / water-presence detection | Detect water presence at defined sensor locations and create a traceable event | Sensor coverage and installation limits must be stated | PLANNED — P1 |
| MFR-016 | Moisture trend monitoring | Track humidity/moisture trends and flag configured changes without diagnosing mould | Sensor stability, baseline and duration | PLANNED — P1 |
| MFR-017 | Abnormal temperature trend alert | Identify configured rapid/sustained temperature changes as informational warnings | Not smoke/fire detection or certified alarm replacement | PLANNED — P1 |
| MFR-018 | Environmental change detection | Compare validated environmental observations with a defined baseline and report deviations | Must disclose baseline, confidence and missing data | PLANNED — P1 |
| MFR-019 | Ambient light measurement | Report illumination level/quality where a verified sensor is included | Do not use as a substitute for camera privacy controls | RESEARCH / FEASIBILITY |
| MFR-020 | Sound-level/event awareness | If included, detect bounded non-speech sound events or levels without identifying speakers | Separate microphone mute/privacy control; local processing; lawful use review | RESEARCH / FEASIBILITY |
| MFR-021 | Odour / air-quality proxy sensing | Evaluate specific measurable gases/particles only where exact sensor and calibration evidence exist | Never claim broad “smell detection”, toxic-gas safety or certified air monitoring without proof | RESEARCH / FEASIBILITY |
| MFR-022 | Visual scene/context analysis | Optional local visual analysis only when owner explicitly enables capture and each camera is physically open | Per-camera shutter and hardware capture inhibit mandatory | INTEGRATION REQUIRED |
| MFR-023 | Camera physical privacy shutter — one per camera | Each camera has its own opaque, manually operated physical lens cover with visible state; no motorised or remote opening | Independent physical inspection and cycle testing | PLANNED — P1 |
| MFR-024 | Per-camera hardware capture inhibit | Each camera has its own hardware inhibit; CLOSED/UNKNOWN/FAULT blocks capture regardless of software, AI, network or remote command | Electrical schematic, capture-path test and fault injection | PLANNED — P1 |
| MFR-025 | Camera shutter fault / unknown-state handling | Jammed, disconnected or uncertain state disables that camera and reports CAMERA STATE UNKNOWN — CAMERA DISABLED | Fail-closed hardware and software behaviour | PLANNED — P1 |
| MFR-026 | No face recognition / resident identification | No face recognition, identity inference or resident tracking by face | Prohibited capability; test/model and data-flow review | OUT OF SCOPE / PROHIBITED |
| MFR-027 | Microphone privacy control | Audio capture has an independent physical/electrical mute state; camera shutter is never represented as audio mute | Separate audio capture chain and UI state | PLANNED — P1 if microphone hardware is included; otherwise no microphone |
| MFR-028 | No persistent indoor image/video by default | Default operation does not persist indoor frames; any exception requires explicit, documented owner enablement and privacy review | Storage/cache/log/crash-dump inspection | PLANNED — P1 |
| MFR-029 | Sensor health monitoring | Show connected, disconnected, stale, invalid, calibration-unknown and fault states | Sensor contracts and fault injection | PLANNED — P1 |
| MFR-030 | Observation provenance | Every observation includes sensor/source ID, timestamp, unit, zone, quality and provenance | Shared data schema and validation tests | PLANNED — P1 |
| MFR-031 | Uncertainty-aware event assessment | Missing, stale, conflicting or low-quality data never becomes a confident “normal/safe” result | Deterministic rules and fault-injection tests | PLANNED — P1 |
| MFR-032 | Event severity and prioritisation | Rank informational events using documented rules and preserve uncertainty | No unsupported diagnosis or emergency-service claim | PLANNED — P1 |
| MFR-033 | Evidence-linked explanations | Explain which observations support each alert and distinguish measurement from inference | Report schema and traceability tests | PLANNED — P1 |
| MFR-034 | Human-reviewed recommendations | Provide recommendations for user review; no AI output directly actuates equipment | No control of locks, breakers, valves, appliances or alarms | PLANNED — P1 |
| MFR-035 | Local event history | Store permitted event metadata locally with timestamp, source and status; provide retention/deletion controls | Privacy and storage design | PLANNED — P1 |
| MFR-036 | Alert acknowledgement / dismissal | User can acknowledge or dismiss an event without erasing its audit history | Local UI and event-state model | PLANNED — P1 |
| MFR-037 | Local status interface | Show device health, sensor state, battery/charging state, privacy state and active alerts | Display/UI hardware and offline operation | PLANNED — P1 |
| MFR-038 | Local-first/offline operation | Supported sensing, status, event recording and safe stop continue without internet; unavailable features are clearly identified | Compute, storage and local network architecture | PLANNED — P1 |
| MFR-039 | Remote companion / notifications | Evaluate secure optional notifications/status only; remote access is not required for safety or core local operation | Threat model, authentication, encryption, opt-in and data minimisation | RESEARCH / FEASIBILITY |
| MFR-040 | Multi-unit household event coordination | Evaluate sharing minimum event metadata between units assigned to separate floors; no raw media sharing by default | Network protocol, offline handling, clock and identity tests | RESEARCH / FEASIBILITY |
| MFR-041 | Fault logging and recovery | Record sensor/software/power/drive faults and recovery actions without silently discarding evidence | Watchdog, storage integrity and fault-injection tests | PLANNED — P1 |
| MFR-042 | Secure update and rollback | Define authenticated update, version traceability and safe rollback; no unverified remote update path | Software supply-chain and security review | INTEGRATION REQUIRED |
| MFR-043 | User permissions and pairing | Deliberate local pairing, owner/operator/read-only roles and revocation if companion connectivity is implemented | Security architecture; avoid account/cloud dependency | RESEARCH / FEASIBILITY |
| MFR-044 | Maintenance and diagnostics | Provide service status, fault codes, inspection guidance and exportable diagnostic summary | Serviceability and privacy review | PLANNED — P1 |
| MFR-045 | Calibration / reference status | Record calibration status and measurement uncertainty; flag unknown calibration | Reference instrument and calibration workflow | PLANNED — P1 |
| MFR-046 | Multi-floor assignment / coverage status | Assign a unit to one floor/zone and never imply an offline/unserved floor is monitored | Household network and area-coverage rules | INTEGRATION REQUIRED |
| MFR-047 | Data export and deletion | Owner can export permitted event records and delete personal data under a documented retention policy | Local storage and privacy implementation | PLANNED — P1 |
| MFR-048 | Startup self-check | Run self-checks for sensors, storage, power, safety interlocks and privacy state; report incomplete checks | Must not imply a failed self-check is safe | PLANNED — P1 |
| MFR-049 | Safe shutdown and recovery | Controlled shutdown and restart with no unexpected motion or capture; preserve fault evidence | Power architecture, watchdog, drive and privacy state | PLANNED — P1 |
| MFR-050 | Product manual and quick-start support | Provide revision-matched English/Thai instructions, safety guide, maintenance and fault recovery | Final hardware/software revision required | PLANNED — P1 |
| MFR-051 | Robot vibration measurement | Measure vibration at defined chassis/structure points over documented operating modes; record acceleration units, sample rate, axis, timestamp and sensor health | Sensor bandwidth, mounting stiffness, calibration and isolation from sensor self-noise | PLANNED — P1 |
| MFR-052 | Motor and gearbox vibration condition monitoring | Establish baseline vibration signatures and flag repeatable deviations associated with motor/gearbox operation; report anomaly, not diagnosis | Requires approved motor/gearbox, controlled load/speed matrix and reference measurements | PLANNED — P1 |
| MFR-053 | Wheel, bearing and fastener vibration anomaly monitoring | Detect abnormal periodic vibration or looseness indicators during controlled movement and maintenance checks | Must distinguish floor joints, surface roughness and normal manoeuvre effects | RESEARCH / FEASIBILITY |
| MFR-054 | Environmental vibration observation | Record ambient vibration separately from self-generated robot vibration; provide timestamped trend/event only | No earthquake warning, structural-damage diagnosis or building-safety claim | RESEARCH / FEASIBILITY |
| MFR-055 | Tilt, pitch, roll and tip-over risk monitoring | Detect excessive tilt or unstable orientation and enter a defined stop/hold state | IMU orientation calibration, mounting and threshold validation; no self-righting claim | PLANNED — P1 |
| MFR-056 | Cliff, stair-edge and drop-off detection | Detect defined floor edges/drop-offs before the drive envelope reaches them; stop if sensing is uncertain | Must be independently tested on varied floor colours, lighting and edge geometries | PLANNED — P1 |
| MFR-057 | Physical bumper/contact detection | Detect contact through a compliant bumper/switch or equivalent independent channel and stop drive | Mechanical coverage and safety response must be verified | PLANNED — P1 |
| MFR-058 | Wheel jam, slip and traction-loss detection | Detect stalled wheels, abnormal encoder/current mismatch and loss of traction; stop/notify safely | Needs encoder/current evidence and tests on approved floor surfaces | PLANNED — P1 |
| MFR-059 | Person and pet presence awareness | Detect a person/pet in the defined near-field movement envelope without identifying them; stop/slow under approved rules | No face recognition, biometric identity, or claim of perfect detection; privacy review required | PLANNED — P1 |
| MFR-060 | Threshold, cable and floor-hazard awareness | Detect or safely respond to defined floor thresholds, loose cables and small trip/entanglement hazards | Test matrix must define detectable sizes/heights and known blind spots | RESEARCH / FEASIBILITY |
| MFR-061 | Internal electronics temperature monitoring | Monitor compute, motor driver, power conversion and enclosure hot spots; derate/stop on validated limits | Sensor placement, thermal model and component datasheet limits required | PLANNED — P1 |
| MFR-062 | Battery temperature and pack health monitoring | Monitor cell/pack temperatures, voltage, current, faults and validated state-of-health indicators | Qualified cells/BMS and pack-level safety tests required; no chemistry/origin assumption | PLANNED — P1 |
| MFR-063 | Power-rail voltage/current monitoring | Measure key rails and load current to detect brownout, overload and abnormal consumption | Electrical schematic, sensor accuracy and protection coordination | PLANNED — P1 |
| MFR-064 | Charging foreign-object and abnormal-heat protection | Prevent or interrupt charging when contact, temperature or electrical conditions are outside validated limits | Independent charger/BMS protections; no reliance on AI inference | PLANNED — P1 |
| MFR-065 | Dock connection and charge interlock verification | Verify dock alignment/contact and valid charge-enable conditions before energising charge path | Mechanical/electrical interlock and fault-injection tests | PLANNED — P1 |
| MFR-066 | Sensor obstruction and contamination detection | Detect blocked, dirty, disconnected or degraded sensing channels where technically supported; mark degraded coverage | Sensor-specific self-test and service procedure required | PLANNED — P1 |
| MFR-067 | Enclosure-open / service-state detection | Identify authorised service access state and inhibit unsafe movement/capture/charging as required | Physical switch/interlock design; service-safe state and reset procedure | RESEARCH / FEASIBILITY |
| MFR-068 | Watchdog and control-heartbeat supervision | Detect stalled control tasks, missed heartbeats and unsafe controller state; force defined hardware safe state | Independent safety path; recovery must not cause unexpected restart | PLANNED — P1 |
| MFR-069 | Audible/visual status indication | Provide clear, configurable, accessible status and fault indications without exposing private data | Sound level, mute options, indicator meanings and accessibility review | PLANNED — P1 |
| MFR-070 | Local map and permitted-zone configuration | Allow an owner to define permitted operating zones/no-go areas and show map/pose uncertainty | Mapping method, local storage, manual override and no unsupervised operation | RESEARCH / FEASIBILITY |
| MFR-071 | Sensor-to-sensor time synchronisation | Maintain bounded timestamp consistency across sensor streams and flag clock drift | Local clock source, drift monitoring and event ordering tests | PLANNED — P1 |
| MFR-072 | Safe motion envelope enforcement | Enforce validated speed, acceleration, turning and stopping limits for the approved test domain | Limits must derive from measured stopping tests and hazard analysis | PLANNED — P1 |
| MFR-073 | Cable routing and entanglement protection | Prevent internal harness interference with wheels, gears, shutters and moving parts; detect relevant faults where possible | CAD routing, strain relief, inspection and endurance tests | PLANNED — P1 |
| MFR-074 | Mechanical fastener/structure inspection support | Provide defined inspection points and recordable checks for looseness, cracks, deformation and wear | Inspection interval and limits require engineering validation; no autonomous structural diagnosis | PLANNED — P1 |
| MFR-075 | Safe manual recovery and transport mode | Provide a documented safe way to move, isolate or recover the robot when disabled without unexpected drive engagement | Physical isolation, brake/drive release strategy and operator instructions | PLANNED — P1 |

| ID | Function / capability | Prototype 1 target and acceptance evidence | Dependencies / safety boundary | Initial disposition |
|---|---|---|---|---|
| MFR-076 | Fail-safe braking and holding | On protective stop, power loss or drive fault, prevent unintended coasting/rolling within a validated test domain; record brake/hold state. | Exact brake/drive topology, floor gradient, load and stopping tests; no brake type assumed. | PLANNED — P1 |
| MFR-077 | Safety-gated power-up and restart | Prevent motion and capture enable until startup checks, safety interlocks and privacy states are valid; require deliberate recovery after a critical fault. | Independent safety controller and hardware interlocks; startup self-check alone is not proof of safety. | PLANNED — P1 |
| MFR-078 | Localisation-confidence motion inhibit | Inhibit or stop motion when pose/zone confidence is stale, lost or outside validated bounds. | Depends on localisation sensors and independent stop path; no unsupervised navigation claim. | PLANNED — P1 |
| MFR-079 | Independent safety-command arbitration | Ensure E-stop, protective stop, hardware interlocks and watchdog have priority over every motion request; AI/remote commands cannot override them. | Deterministic safety path and hardware drive inhibit; no model-direct actuator authority. | PLANNED — P1 |
| MFR-080 | Battery short-circuit and overcurrent protection supervision | Detect/report validated pack and power-path overcurrent/short-circuit fault states and enter the approved electrical safe state. | Independent fuse/BMS/protection design; exact trip limits from approved cells and circuit analysis. | PLANNED — P1 |
| MFR-081 | Cell imbalance and voltage-limit supervision | Monitor cell-level imbalance and validated over/under-voltage states; inhibit charge/discharge as required by qualified BMS. | Exact cell chemistry, series configuration, BMS and cell datasheets required; no chemistry assumed. | PLANNED — P1 |
| MFR-082 | Battery thermal fault isolation | On battery temperature or protection fault, independently inhibit charging/discharge as designed and report a latched fault; do not claim fire detection or suppression. | Qualified pack/BMS hardware and thermal hazard analysis; AI inference is not the protection layer. | PLANNED — P1 |
| MFR-083 | Internal liquid-ingress detection and response | Detect liquid reaching defined internal protected zones and enter a validated electrical safe state where the hardware supports it. | Distinct from room leak sensing; requires enclosure zones, sensor placement and electrical isolation design. | PLANNED — P1 |
| MFR-084 | Internal condensation-risk monitoring | Identify internal humidity/temperature conditions associated with condensation risk and report uncertainty or inhibit affected operation when validated. | Requires internal RH/temperature placement and environmental chamber validation; no IP rating implied. | PLANNED — P1 |
| MFR-085 | Charging polarity and contact-fault protection | Detect or prevent reverse polarity, abnormal contact resistance, welded/stuck contacts and out-of-range charge current before/while enabling charge. | Independent electrical protection and fault injection; exact charger/dock topology remains TBD. | PLANNED — P1 |
| MFR-086 | Dock approach obstruction and alignment recovery | Detect an obstructed or misaligned dock approach, abort safely and report failed docking without repeated unsafe contact attempts. | Depends on dock geometry, navigation confidence, contact sensing and bounded retry rules. | PLANNED — P1 |
| MFR-087 | Wheel and drivetrain pinch-point guarding | Guard accessible wheels/gears/shafts and verify that moving parts cannot create unacceptable accessible pinch or entanglement hazards. | Mechanical hazard analysis, CAD access review and physical probe/inspection tests; not software-only. | PLANNED — P1 |
| MFR-088 | Unexpected-motion detection | Detect movement while the system is commanded stationary, charging, faulted or safety-inhibited; latch fault and invoke independent drive isolation. | Requires independent motion feedback and verified power isolation; thresholds from measured tests. | PLANNED — P1 |
| MFR-089 | Calibration drift and due-status supervision | Track calibration due dates and, where reference checks exist, detect drift beyond approved limits; downgrade data quality when calibration is overdue or unknown. | Reference instruments, sensor-specific drift limits and calibration records required. | PLANNED — P1 |
| MFR-090 | Cross-sensor disagreement detection | Compare independent relevant observations and expose disagreement, common-mode limitations and uncertainty rather than silently selecting a safe result. | Only valid for genuinely independent/compatible channels; correlation and false agreement risks must be assessed. | PLANNED — P1 |
| MFR-091 | Local storage integrity and capacity supervision | Detect storage exhaustion, write failures, corruption and incomplete event records; preserve fault state and avoid silently dropping evidence. | Storage endurance, filesystem behaviour, retention and recovery tests required. | PLANNED — P1 |
| MFR-092 | Secure boot and firmware integrity verification | Verify approved firmware/software integrity before enabling protected functions and fail safely on invalid or unknown image state. | Hardware root-of-trust capability and update chain must be evidenced; no feature claim until selected platform supports it. | PLANNED — P1 |
| MFR-093 | Authenticated local access and session revocation | Require owner-authorised local access for protected configuration/export and support revocation of paired users or sessions. | Local-first identity/access architecture; cloud account or paid service is not assumed. | PLANNED — P1 |
| MFR-094 | Notification queue and delivery-state reporting | Distinguish locally recorded alerts from queued, sent, delivered and failed notifications; preserve local alerting when remote delivery is unavailable. | Optional remote companion only; no cloud dependency for core safety or local operation. | PLANNED — P1 |
| MFR-095 | EMC and electrical-noise health resilience | Maintain defined sensing/control behaviour under the product's validated electromagnetic and electrical-noise environment; detect relevant sensor/control degradation where possible. | Requires EMC design review and applicable immunity/emissions testing; not a claim of certification. | PLANNED — P1 |

## 4. Explicit prohibited claims and functions

The following are not Prototype 1 capabilities and must not be implied by marketing, UI, manuals or factory documents:

- Certified smoke, fire, carbon-monoxide, gas, electrical fault or emergency detection.
- Replacement or control of certified alarms, breakers, valves, locks or emergency systems.
- Diagnosis of mould, structural cracks/damage, electrical faults, disease or fire cause.
- Autonomous intervention, emergency dispatch, unsupervised operation or stair/lift transfer.
- Face recognition, biometric identification or resident tracking.
- Remote opening of any camera shutter or software override of hardware capture inhibit.
- “Waterproof”, “fireproof”, “medical grade”, “certified safe” or whole-home coverage claims without applicable evidence and certification.

These exclusions are safety and product-boundary controls, not a way to disguise an uncompleted planned function as deferred.

## 5. Closure and deferral control

At every design review, record for each row:
1. implementation status and exact source/CAD/electrical revision;
2. measurable acceptance criteria and test method;
3. required fixtures, reference instruments and test conditions;
4. dependency and interface closure;
5. evidence links, result, reviewer and date;
6. residual hazards, limitations and customer-facing wording.

A function may be proposed for **DEFERRED — APPROVED** only when:
- a written technical assessment explains why it cannot reasonably be completed safely in Prototype 1;
- alternatives and design changes have been evaluated;
- the function is not being deferred merely because the design, sourcing or test work is unfinished;
- the customer/product impact and future implementation path are documented;
- the Founder approves the deferral in writing.

**Hard closure rule:** the final count of DEFERRED — APPROVED rows must be 0–3. If four or more functions remain infeasible, the design is not ready to close for factory handoff; continue engineering or revise the schedule/architecture. Do not silently relabel functions OUT OF SCOPE.

## 6. Integration gates before factory design closure

- **F-G0 Product scope:** Founder reviews the complete function list, intended operating domain and prohibited claims.
- **F-G1 Architecture:** each planned function maps to a sensor/actuator/software/human interface and data path.
- **F-G2 Electrical:** schematic, power tree, protection, connectors, grounding and per-camera hardware inhibit are reviewed together.
- **F-G3 Mechanical:** approved component envelopes, mounting, service access, thermal paths, shutter geometry and cable routing fit the native CAD assembly.
- **F-G4 Supply chain:** exact MPN, manufacturer, manufacturing site, actual COO, ownership/control, critical sub-tier and material evidence satisfy ZCOR-6; unknown origin remains HOLD.
- **F-G5 Software:** source code, interfaces, deterministic safety boundary, privacy behaviour and offline operation are reviewed.
- **F-G6 Verification:** every retained function has numeric acceptance criteria, test procedure, evidence record and pass/fail rule.
- **F-G7 Cost and commercial:** cost model, customer demand, factory quote and margin/Stop Gate are reviewed; no payment is authorised by this register.
- **F-G8 Founder design freeze:** all open risks, assumptions, approved deferrals (maximum three), CAD/electrical/BOM revisions and IP/portability terms are explicitly approved before any manufacturing handoff.

## 7. Commercial and spending controls

This register does not authorise factory engagement, paid engineering, supplier contact, purchase, deposit, fabrication or additional expenditure.

- No factory payment, component purchase or deposit before explicit Founder approval.
- Circuit and mechanical mounting compatibility must be checked before procurement.
- PUI89 owns editable CAD, schematics, source code, BOM, test procedures and generated project data; deliverables must be transferable to another factory without rebuild fees or proprietary lock-in.
- Any change, rework or extra cost requires a written quotation and prior PUI89 approval. No unapproved work or charge.
- Stop if validated customer demand is insufficient or the fully loaded cost model does not support a viable margin.
- A 20–30% rework reserve is a planning assumption only; it is not permission to spend.

## 8. Current evidence boundary

At issue date, this is a requirements inventory assembled from the repository's existing product requirements, MVP, sensor, safety, privacy, manual and execution-plan documents, plus a system-level gap audit covering vibration, mobility safety, fail-safe control, battery/electrical protection, internal liquid/condensation, charging faults, mechanical guarding, calibration/data integrity, cybersecurity and EMC resilience. It is not proof that these functions have been implemented, that the hardware architecture is complete, or that all functions are physically feasible.

No function is marked IMPLEMENTED, VERIFIED or DEFERRED — APPROVED in this revision. The additional vibration, safety-monitoring and system-integrity functions are requirements only; no vibration sensor, MPN, calibration result, vibration baseline or physical vibration test has been selected or verified. Exact components, MPNs, manufacturing origins, electrical design, final CAD fit, mass, power, thermal performance and physical test evidence remain open/HOLD where not already verified. The Premium Non-China policy and per-camera privacy requirements remain mandatory.

## 9. Source documents

- `docs/PRODUCT_REQUIREMENTS.md`
- `docs/MVP_PRODUCT_SPECIFICATION.md`
- `docs/SENSOR_INTEGRATION_SPECIFICATION.md`
- `docs/SAFETY_AND_CYBERSECURITY_REQUIREMENTS.md`
- `docs/AI_HOME_HOME_AWAY_PRIVACY_AND_SENSOR_ARCHITECTURE_V1.0.md`
- `docs/PRODUCT_MANUAL_AND_REMOTE_COMPANION_STANDARD_V1.md`
- `engineering/prototype-1/AI_HOME_PROTOTYPE_1_PREMIUM_NON_CHINA_DESIGN_BASELINE_V1.0.md`
- `engineering/prototype-1/PROTOTYPE_1_PREMIUM_NON_CHINA_BOM.csv`
- `engineering/prototype-1/AI_HOME_PROTOTYPE_1_GAP_AUDIT_AND_TRACEABILITY_MATRIX_V1.0.md`


## Controlled execution baseline pointer — 1 January 2027

The current consolidated execution baseline is **PUI89-AIH-FT-001 Revision 2.5** at `docs/engineering/AI_HOME_PROTOTYPE1_FULL_FAST_TRACK_EXECUTION_BASELINE_20261231.md`. It records the exact PR #206 verification history, latest 437-test source/test head `55720480e266da2804c5bd406cd42b6d7e529c7e`, and the remaining engineering/physical HOLDs. The subsequent documentation-only baseline reconciliation is commit `cb76997b5c504576354f81eae6d4f3714271fa00`; this commit updates evidence bookkeeping only and does not alter function implementation or verification status.

**Binding interpretation:** this 95-function register remains the scope authority. Software contract tests, static CAD reproduction and structural audits do not mark a product function IMPLEMENTED or VERIFIED. All 95 remain NOT_VERIFIED / NOT_RUN until function-specific objective evidence is attached and reviewed. No more than three functions may be deferred at final design freeze, and only with evidence and Founder approval. No procurement, supplier contact, CAD disclosure, fabrication, energising, powered motion or EVT is authorised by this documentation update.
