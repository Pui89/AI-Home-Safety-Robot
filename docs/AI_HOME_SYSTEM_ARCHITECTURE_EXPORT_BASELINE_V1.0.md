# PUI89 AI HOME — Integrated System Architecture & Export Engineering Baseline

**Document ID:** AIH-ARCH-EXP-001  
**Revision:** 1.0  
**Date:** 2026-12-28  
**Status:** ENGINEERING BASELINE FOR DESIGN / FACTORY FEASIBILITY — NOT CERTIFIED, NOT PRODUCTION RELEASED  
**Product:** PUI89 AI HOME Safety Robot  
**Reference market:** European Union first; destination-country addenda required before export  
**Deployment planning:** one unit per floor; target 150 m² patrol area per unit per floor, subject to site-specific qualification  
**Envelope target:** retain current Rev A reference of approximately 27 × 32 × 30.4 cm; controlled CAD confirmation required  
**Mass target:** 4–6 kg; 10 kg is a ceiling, not a target

## 1. Purpose and governing rule

This document defines the integrated engineering work required for all cameras, sensors, signals, compute, AI, autonomy, safety, security, user interfaces, maintenance and factory validation to work as one coherent product.

Every capability shall have: (1) a stable requirement ID, (2) an accountable owner/workstream, (3) defined inputs and outputs, (4) operating and degraded states, (5) measurable acceptance criteria approved before qualification, (6) test procedure and retained evidence, (7) dependencies and provenance/licence records, and (8) release status. A feature is not PASS because a component exists or a software test passes.

**No blanket coverage claim:** five cameras do not by themselves prove 360° perception; sensor range does not prove room/floor coverage; patrol does not mean continuous simultaneous observation. A 150 m² claim requires a representative physical qualification test.

## 2. System-level operating concept

AI HOME is a compact indoor mobile safety-awareness and inspection robot. It detects and reports defined environmental/person/robot-state events, maps and patrols an assigned floor, navigates safely, and communicates alerts. It is not a certified fire alarm, medical device, emergency-response replacement, access-control identity system or autonomous intervention device unless separately assessed and authorised.

Baseline constraints:
- One robot is assigned to one floor. Two floors: plan two units; three floors: plan three units. A floor larger than 150 m², divided by access restrictions, or outside the validated layout envelope requires a site survey and possible additional units.
- 150 m² is the design target. 100 m² is the baseline qualification scenario. Neither is a verified performance claim yet.
- Existing compact dimensions remain the design constraint unless a documented trade study and formal change approval justify revision.
- No face identification, biometric template generation, persistent identity matching or face database. Person detection and short-lived anonymous tracking only.
- No autonomous physical intervention, manipulation, door opening, lift use, or emergency service dispatch as a safety-critical action in this baseline. Alerting and advisory outputs must be clearly labelled.

## 3. Camera and perception hardware baseline

### 3.1 Candidate camera layout for factory feasibility

Evaluate, do not assume approval of, the following five optical modules:
- C1 front wide-angle RGB;
- C2 rear wide-angle RGB;
- C3 left wide-angle RGB;
- C4 right wide-angle RGB;
- C5 forward RGB-D/depth camera for near/mid-range geometry and close inspection.

This is a candidate architecture, not a frozen BOM. Compare it against dual-fisheye and other layouts using measured usable resolution, distortion, edge performance, seams, overlap, body occlusion, low-light behaviour, synchronization, bandwidth, compute, thermal load, power, cost, repairability and verified supply-chain provenance. Select the architecture only after CAD ray tracing and bench/physical testing.

### 3.2 Mandatory camera requirements

For every camera C1…Cn, capture exact manufacturer/model/part number, sensor and lens, horizontal/vertical/diagonal FOV, distortion model, resolution, frame rate, shutter type, minimum illumination, dynamic range, focus, depth/range limits if applicable, operating temperature, power, interface, synchronization, calibration, SDK/firmware version, security/update policy, licence, production site, COO, ownership/control and upstream origin evidence.

Required engineering outputs:
- 360° azimuth coverage and elevation coverage maps at multiple heights and ranges;
- overlap and seam analysis with calibration tolerance;
- near-body blind-zone map and floor-level obstacle visibility;
- occlusion tests for walls, doors, furniture, reflective/transparent surfaces and people;
- image quality and target-specific detection/recognition distance tests (do not merge these into one generic range);
- synchronized capture and timestamp/clock-drift measurements;
- camera failure, lens obstruction, dirty lens, disconnection and degraded-mode handling;
- privacy zones, recording/retention policy and user-visible camera/microphone status.

### 3.3 Non-camera sensing and signal sources

Evaluate only where the safety/performance case supports the need:
- 360° LiDAR or other ranging sensor for mapping/navigation and obstacle geometry;
- short-range depth/proximity sensors for near-body and low-level obstacle coverage;
- radar only where it offers measurable robustness over optical sensing;
- IMU, wheel encoders and odometry for motion estimation;
- microphones/audio front-end for defined acoustic-event detection, with noise and privacy limits;
- optional environmental sensors (e.g., temperature, humidity, particulate, smoke/CO) only after exact sensor selection, calibration, cross-sensitivity, placement, maintenance and false-alarm analysis. Do not market as a certified alarm without the applicable product qualification;
- bump/contact sensing and physical emergency stop;
- battery voltage/current/temperature and motor/driver temperature/current sensing.

For every signal: define source, units, range, resolution, update rate, latency, timestamp, accuracy, noise, calibration, health flag, validity window, missing/stale/out-of-range handling, electrical interface, EMI susceptibility/emissions, security and provenance. Do not invent sensor capabilities from module names.

## 4. Signal, connectivity and data architecture

### 4.1 Internal signals
Define and document interfaces for camera streams, depth, LiDAR/ranging, IMU, wheel encoders, audio, environmental sensors, bump/stop, battery management, motor controllers, dock detection and compute health. Each interface requires schema/protocol, electrical levels, connector/pinout, bandwidth, timing, synchronization, error detection, watchdog, fault containment and safe-state behaviour.

### 4.2 External communications
Evaluate Wi-Fi and Bluetooth Low Energy only if needed for setup, local status, app/control and maintenance. Evaluate Ethernet/service port for factory/service diagnostics. Cellular/cloud is not a baseline dependency. Core safety functions and safe stopping must work without internet/cloud connectivity. No remote command may bypass local safety interlocks.

Document for every radio: exact radio module, supported bands/channels, transmit power, antenna pattern/gain, coexistence, regional configuration, RF exposure assessment where applicable, EMC/RED test plan, secure pairing, credential lifecycle, update channel, data flows and destination-country approvals. Radio hardware/firmware/SDK/cloud services are subject to zero-China-origin/control review.

### 4.3 Data and timing
Use a common monotonic timebase; record source timestamps and synchronization error. Define typed schemas and validity/quality metadata. Reject malformed, stale, out-of-order and untrusted inputs. Maintain bounded queues, backpressure and resource budgets. Use encrypted transport where appropriate, authenticated messages, least privilege and explicit data-retention settings.

## 5. AI, perception and autonomy capability matrix

Each item must be implemented and tested at product level; shared-core tests alone do not qualify the robot.

| Capability ID | Required capability | Expected output / boundary |
|---|---|---|
| AIH-AI-001 | Sensor ingestion and health | Validity, timestamps, health, stale/lost sensor flags |
| AIH-AI-002 | Calibration and synchronization | Calibrated sensor transforms and measurable sync error |
| AIH-AI-003 | 360° environmental representation | Coverage map, confidence, blind spots and occlusions |
| AIH-AI-004 | Person detection | Person presence only; no identity |
| AIH-AI-005 | Anonymous person tracking | Ephemeral local track IDs; no persistent cross-session identity |
| AIH-AI-006 | Object/obstacle detection | Defined classes, range and confidence; unknown remains unknown |
| AIH-AI-007 | Depth/spatial estimation | Geometry, free space and uncertainty |
| AIH-AI-008 | Localization and mapping | Pose/map confidence and localization-loss handling |
| AIH-AI-009 | Traversability and path planning | Safe reachable route and blocked-route reporting |
| AIH-AI-010 | Dynamic obstacle prediction | Conservative prediction with uncertainty; no unsafe motion |
| AIH-AI-011 | Audio event detection (if fitted) | Defined event classes, confidence and noise limitations |
| AIH-AI-012 | Environmental anomaly detection (if fitted) | Sensor-specific anomaly, calibration/maintenance status |
| AIH-AI-013 | Event fusion and risk assessment | Explainable event record, evidence and uncertainty |
| AIH-AI-014 | Patrol scheduling and zone coverage | Zone plan, visited/missed zones, route and revisit interval |
| AIH-AI-015 | Alert prioritisation | Severity, confidence, evidence, user action and escalation limits |
| AIH-AI-016 | Robot self-diagnostics | CPU/GPU/memory/storage/thermal/sensor/motor/battery/connectivity health |
| AIH-AI-017 | Degraded-mode management | Disable affected capability, restrict motion or safe-stop |
| AIH-AI-018 | Recovery and docking | Safe recovery attempts, dock status and failure alert |
| AIH-AI-019 | Model lifecycle/provenance | Model ID/hash, licence, training/data lineage, runtime and update record |
| AIH-AI-020 | Performance monitoring | False-positive/negative, latency, confidence calibration and drift evidence |

AI requirements:
- Every model must have a verified source, licence, weight hash, training/data lineage, export/use rights, dependency list, security review and non-China provenance evidence before integration.
- No hidden model download or cloud inference. Offline/local operation is the baseline.
- Confidence and uncertainty must propagate to downstream decisions. Low confidence must not be promoted to fact.
- No model output directly commands unsafe actuation. The safety controller remains independent and authoritative.
- Evaluate false-positive and false-negative rates by event/class and environment, latency, calibration, robustness, drift, resource consumption and failure recovery.
- Provide deterministic fallback behaviour if AI is unavailable.

## 6. Task and mission catalogue

Every task must be state-machine controlled, logged and interruptible by safety logic:
1. Power-on and secure boot/self-test.
2. Sensor discovery, calibration check and health assessment.
3. Map load/creation and localization confidence check.
4. User-authorised patrol schedule and zone selection.
5. Route planning, obstacle avoidance and speed limitation.
6. Person/obstacle/environment awareness within validated operating limits.
7. Event detection, evidence packaging and alert delivery.
8. User pause, stop, privacy mode and restricted-zone handling.
9. Low-battery return-to-dock and charging verification.
10. Lost localization, blocked route, sensor loss and communication-loss recovery.
11. Maintenance reminders, fault codes, diagnostic export and service mode.
12. Secure software/model update, rollback and recovery.
13. Factory test, end-of-line test, serialisation and traceability.
14. User reset, data export/deletion and end-of-life handling.

No task may silently report success when incomplete. Record task state, start/end time, preconditions, inputs, outputs, errors, safety interventions and evidence.

## 7. Safety and cybersecurity architecture

### Functional/product safety
- Conduct lifecycle hazard identification and risk assessment covering collision, trapping, tipping, falls/stairs, child/pet interaction, unexpected motion, pinch points, overheating, electrical shock, battery fire, charging faults, sensor blind spots, navigation loss, software faults and foreseeable misuse.
- Define safety-related control functions and required performance levels only after risk assessment; do not assign a PL/SIL without justification.
- Independent physical emergency stop, safe motor disable, speed/force limits, bumper response, watchdog, thermal/current protection and safe charging design as appropriate.
- Fail-safe on invalid/stale perception, loss of localization, conflicting sensors, compute overload and communication loss.
- Test worst-case stopping distance, contact force/energy, stability, slopes/thresholds, entrapment, stairs/edges, dock approach and foreseeable misuse.
- No autonomous opening of doors, use of lifts/stairs or manipulation in baseline.

### Cybersecurity and privacy
- Secure boot and signed firmware/model updates where supported; rollback protection and recovery.
- Unique device identity/credentials; no shared default passwords; secure pairing and least privilege.
- Encrypted data in transit and at rest where appropriate; key storage/rotation and secure factory provisioning.
- Software bill of materials (SBOM), vulnerability disclosure contact/process, security update support period, patch and incident response plan.
- Threat model covering camera/microphone streams, APIs, wireless links, mobile app, update chain, debug ports, supply chain and local storage.
- No face identification, biometric embeddings or persistent identity database. Minimise collection, provide visible status/consent controls, privacy zones and retention/deletion controls.
- Safety must not depend on cloud availability; remote access is disabled by default unless securely provisioned and justified.

## 8. Mechanical, electrical, battery, thermal and service design

- Verify existing envelope by controlled CAD; package cameras/sensors with calibrated FOV and no self-occlusion.
- Complete structural, drop/impact, stability, wheel traction, threshold-crossing, cable routing, ingress/dust, cleaning and serviceability analyses.
- Full electrical architecture: power tree, fusing, reverse polarity, overcurrent, ESD, grounding, connectors, wire gauge, creepage/clearance where applicable, protection and test points.
- Battery: chemistry, cell maker/part, pack design, BMS, balancing, over/under-voltage, overcurrent, short circuit, temperature, charge/discharge limits, transport test evidence, service/replacement, recycling and traceability.
- Thermal budget for worst-case simultaneous cameras, AI compute, radios, motors, charging and ambient temperature.
- Acoustic/noise and vibration assessment.
- Modular replaceable sensor/camera assemblies, protected connectors, calibration after replacement, repair instructions and spare-part lifecycle.
- Docking station, charger and mains adapter are separate safety/EMC/radio assessment items as applicable.

## 9. Efficiency and resource budgets

The system shall be designed against measured budgets, not vague claims:
- Per-camera and total video bandwidth, frame rate, resolution and synchronization.
- AI inference latency, end-to-end event-to-alert latency and worst-case compute load.
- CPU/GPU/NPU, RAM, storage, thermal and power budgets under peak simultaneous operation.
- Patrol duty cycle, usable battery energy, reserve, recharge time and daily coverage schedule.
- Radio airtime, retry/backoff, offline queue and local operation.
- Boot time, fault detection time, safe-stop time and recovery time.
- Storage retention, event clips/metadata volume and deletion verification.
- BOM cost, assembly time, calibration time, field replaceability and lifecycle cost.

Optimisation may not reduce safety margins, data integrity, uncertainty handling, sensor overlap needed for coverage or acceptance-test quality.

## 10. EU-first regulatory and standards applicability register

This is a screening register, not legal advice or a final conformity determination. Applicability depends on final intended use, voltage, radio features, battery category, AI safety role, product classification and destination market. A competent conformity-assessment specialist must confirm the legal route and current harmonised-standard editions before design freeze.

| Instrument / standard family | Relevance to AI HOME | Required action / status |
|---|---|---|
| Regulation (EU) 2023/1230 Machinery Regulation | Mobile autonomous robot and safety functions; applies from 20 Jan 2027 | Legal classification, risk assessment, technical file, conformity route and instructions; applicability assessment OPEN |
| Directive 2014/30/EU EMC | Emissions and immunity of electronics/motors/radios where applicable | System-level EMC plan and lab testing; OPEN |
| Directive 2014/53/EU RED | Wi-Fi/Bluetooth/radio equipment if fitted | Radio, safety, EMC, spectrum and applicable privacy/security requirements; OPEN |
| Directive 2014/35/EU LVD | Voltage scope is 50–1000 VAC or 75–1500 VDC; low-voltage robot may fall outside LVD itself while charger/PSU may fall within scope | Assess robot, charger and power supply separately; do not assume blanket LVD applicability |
| Regulation (EU) 2023/1542 Batteries | Battery design, safety, marking, documentation, producer obligations and category-specific duties | Determine battery category and exact obligations; assess removability/replacement requirements and transitional dates; OPEN |
| Directive 2011/65/EU RoHS | Restriction of hazardous substances in EEE, subject to scope/exemptions | Supplier declarations and material evidence; OPEN |
| Directive 2012/19/EU WEEE | EEE producer registration, marking, take-back/reporting duties by country | Importer/producer responsibility plan; OPEN |
| Regulation (EU) 2023/988 GPSR | Consumer product safety obligations where applicable alongside sector legislation | Risk, traceability, responsible economic operator, warnings and incident/recall processes; OPEN |
| Regulation (EU) 2024/2847 CRA | Product with digital elements; reporting from 11 Sep 2026; main obligations from 11 Dec 2027 | Vulnerability handling, secure development, support period, SBOM and reporting readiness; OPEN |
| Regulation (EU) 2016/679 GDPR | Personal data from camera/audio/person tracking | Data protection assessment, lawful basis, minimisation, retention, transparency, rights and processor/controller roles; OPEN |
| Regulation (EU) 2024/1689 AI Act | Assess whether AI is safety component/product subject to third-party conformity assessment or otherwise high-risk; application dates depend on category | Document intended purpose and classification; do not assume all AI is high-risk or exempt; OPEN |
| ISO 12100 | Machinery risk assessment and risk reduction methodology | Candidate engineering method; confirm edition/adoption and harmonisation status |
| ISO 13482 | Personal care robot safety may be relevant depending intended use/classification | Scope review required; not automatic proof of compliance |
| EN ISO 13849-1 / IEC 62061 | Safety-related control systems if risk assessment identifies such functions | Determine required performance/integrity and validate architecture; candidate standards only |
| IEC 60204-1 | Electrical equipment of machinery, if within scope | Assess applicability to robot and charging system |
| IEC 60529 | IP enclosure rating if an ingress claim is made | Select target only from environmental requirement; test complete enclosure |
| UN 38.3 | Lithium battery transport testing where applicable | Obtain cell/pack test summary and shipping documentation before transport |
| IEC 63327 | Automatic commercial floor-treatment machines | Not assumed applicable: AI HOME is not specified as a floor-treatment machine |

**Official EU source register**
- Machinery Regulation and application date: https://eur-lex.europa.eu/eli/reg/2023/1230/en
- European Commission machinery overview: https://single-market-economy.ec.europa.eu/sectors/mechanical-engineering/machinery_en
- Radio Equipment Directive: https://single-market-economy.ec.europa.eu/sectors/electrical-and-electronic-engineering-industries-eei/radio-equipment-directive-red_en
- EMC Directive: https://single-market-economy.ec.europa.eu/sectors/electrical-and-electronic-engineering-industries-eei/electromagnetic-compatibility-emc-directive_en
- Low Voltage Directive: https://single-market-economy.ec.europa.eu/sectors/electrical-and-electronic-engineering-industries-eei/low-voltage-directive-lvd_en
- Batteries Regulation: https://eur-lex.europa.eu/eli/reg/2023/1542/oj
- Cyber Resilience Act: https://eur-lex.europa.eu/eli/reg/2024/2847/oj
- AI Act: https://eur-lex.europa.eu/eli/reg/2024/1689/oj
- General Product Safety Regulation: https://eur-lex.europa.eu/eli/reg/2023/988/oj

## 11. Factory deliverables and design gates

Before design freeze, factory/engineering partner must provide:
1. System architecture and interface control document (ICD).
2. Requirements traceability matrix (RTM) with all IDs and evidence.
3. Camera/sensor selection report, exact part numbers and datasheets.
4. CAD sensor placement, FOV, overlap, occlusion and blind-spot study.
5. Electrical schematics, PCB design files, wiring harness, connector/pinout and signal integrity/EMC plan.
6. Compute architecture, software bill of materials, AI model register and resource budgets.
7. Mechanical CAD, drawings, tolerances, materials and structural analyses.
8. Complete BOM with maker/PN, price, lifecycle, COO, production site, ownership/control and upstream provenance.
9. Battery/charger safety, transport, runtime and thermal evidence.
10. Safety risk assessment, safety requirements and verification plan.
11. Cybersecurity threat model, SBOM, update/support and vulnerability response plan.
12. Privacy/data-flow/retention design and user documentation.
13. Regulatory applicability matrix, standards edition register and test-lab plan.
14. Manufacturing process, calibration, end-of-line tests, serialisation and quality-control plan.
15. Service, maintenance, repair, spare parts, warranty and end-of-life instructions.
16. Test reports, raw logs, failures, corrective actions, regression results and release approvals.

### Release gates
- G0 Requirements and intended-use freeze.
- G1 Architecture and risk assessment reviewed.
- G2 Detailed design, CAD, electrical and software interfaces reviewed.
- G3 Engineering verification complete with evidence.
- G4 Manufacturing package reviewed and authorised.
- G5 Physical prototype and product-level qualification tests passed.
- G6 Market-specific conformity assessment, declarations, registrations and release approvals complete.

Passing a repository audit or unit tests does not satisfy G3/G5/G6. No factory production order or export-ready claim is authorised by this document.

## 12. PUI89 Zero-China-Origin / Zero-China-Control gate

Every hardware component, material, camera, sensor, radio, semiconductor, battery cell, motor, PCB, connector, cable, fastener, manufacturing input, factory process, software library, firmware, SDK, model, weight, dataset, cloud service, developer tool and critical supplier shall have documented origin and ownership/control review. Require upstream BOM/provenance where feasible, manufacturing site, beneficial ownership/control, country of origin, licences, hashes and substitution controls. Unknown or unverifiable = HOLD. This is a PUI89 supply-chain policy and must not be represented as a general legal export standard.

## 13. Current status — honest baseline

| Workstream | Status |
|---|---|
| Integrated system architecture requirements | SPECIFIED IN THIS DOCUMENT |
| Five-camera layout | CANDIDATE ONLY — NOT SELECTED/TESTED |
| Other sensor/ranging architecture | NOT VERIFIED |
| Exact component BOM and origin | NOT VERIFIED |
| AI/task product implementations | PARTIAL / MUST AUDIT PER CAPABILITY |
| Full sensor fusion and 360° physical perception | NOT VERIFIED |
| 150 m² per-floor patrol performance | DESIGN TARGET — NOT TESTED |
| Battery/runtime/thermal performance | NOT VERIFIED |
| Product-level safety validation | NOT VERIFIED |
| EU legal applicability and conformity route | SCREENING ONLY — SPECIALIST REVIEW REQUIRED |
| CE/other market certification or declaration | NOT COMPLETED |
| Manufacturing release / export authorisation | NOT AUTHORISED |

**Change control:** any change to sensors, radio, compute, AI model, firmware, battery, materials, supplier, factory or intended use triggers impact assessment against safety, performance, cybersecurity, privacy, licensing, regulatory applicability and PUI89 provenance requirements.
