# AI HOME — Consolidated Product Requirements Specification (PRS) Rev A

**Document ID:** P89-AH-PRS-001  
**Revision:** A — Founder requirements baseline  
**Date:** 29 December 2026  
**Status:** PROPOSED / NOT VERIFIED  
**Authority:** Founder owns product intent and requirement changes; Main Contractor owns detailed engineering and verification implementation.

## 1. Purpose and limits

AI HOME is a four-wheel indoor home-awareness assistant intended to help an authorised resident notice selected environmental or contextual changes, review evidence and decide whether human attention is needed. It is not a certified alarm, emergency service, medical device, security guard, building inspector or autonomous intervention system.

Certified smoke/fire/CO and other required life-safety devices remain independent and primary. AI HOME must never delay evacuation, emergency calls or established safety procedures. No model output may directly control an actuator.

This PRS consolidates the existing `docs/PRODUCT_REQUIREMENTS.md` and `docs/SAFETY_AND_CYBERSECURITY_REQUIREMENTS.md`; it does not silently replace those source documents. If a conflict is found, raise a controlled Technical Query and obtain Founder disposition.

## 2. Product configuration and design envelope

| Parameter | Founder baseline | Verification / status |
|---|---|---|
| Configuration | One robot and one dedicated dock per serviced floor | Configuration requirement; household coordination is optional and must not be required for local safety |
| Mobility | Four-wheel indoor platform; no stairs, lifts or autonomous floor transfer | Physical safety and navigation tests; current mobility HOLD |
| Envelope | W 250–280 mm × D 300–330 mm × H 300–350 mm | Production CAD and physical dimensional inspection; target, not verified |
| Existing CAD reference | Rev A 270 × 320 × 304 mm; approx. 6.0 kg; 33.5 mm ground-clearance reference | Concept reference only; not physically measured |
| Complete mass | Target 4–6 kg; absolute design ceiling 10 kg including battery and installed parts | Itemised mass ledger and calibrated weighing; not verified |
| Payload | TBD | Do not set until structural, traction, braking and stability analysis/tests |
| Runtime | Preliminary target ≥2 h mixed duty | Power budget and physical endurance test; not demonstrated |
| Floor mission | 150 m² per floor target | Surveyed floor and ground-truth coverage test; not a coverage guarantee |
| Privacy | No face recognition or identity inference; owner-operated manual opaque camera shutter; camera and microphone controls separate | Mechanical/electrical/software inspection and privacy fault-injection tests |
| Operating mode | Local-first/offline-capable where feasible; human-reviewed recommendations | Network-loss, privacy and user-acceptance tests |

No unlisted performance value is implied. Speed, stopping distance, slope, threshold, turning radius, payload, sensor range, coverage, charging time, ingress rating and acoustic limits remain TBD until supported by design data and tests.

## 3. Operating design domain (ODD)

The initial intended environment is an occupied indoor residential floor. The precise allowable surfaces, rugs, thresholds, lighting, clutter, glass, reflective materials, cable hazards, pets, stairs/open edges, temperature/humidity and connectivity conditions must be declared by the Main Contractor and validated before use.

Excluded until separately assessed and approved:
- stairs, escalators, lifts, outdoor operation and wet-floor operation;
- unsupervised operation near stairs, balconies, pools, open edges or other fall hazards;
- operation where floor friction, obstacle geometry or lighting is outside the validated envelope;
- contact, pursuit, restraint or physical intervention involving people or animals;
- control of locks, mains wiring, breakers, gas valves, appliances, certified alarms or emergency systems;
- any claim to replace certified safety equipment or emergency response.

If the robot cannot establish a valid operating state, it must stop/hold and clearly report uncertainty rather than infer that the environment is safe.

## 4. Functional architecture

1. **Sensing and acquisition:** exact, approved sensors with device identity, timestamps, units, calibration, health and provenance.
2. **Input validation:** reject malformed, stale, missing, conflicting, saturated or unhealthy measurements; preserve uncertainty.
3. **Perception and fusion:** produce bounded observations with confidence/quality and known limitations.
4. **Evidence and event layer:** preserve source references and distinguish measured observation, inference, prediction and recommendation.
5. **Human interface and alerts:** explain what was observed, when, where, by which sensor and with what uncertainty; require human review for recommendations.
6. **Mobility and safety boundary:** any future motion is controlled by a separately reviewed safety controller and independent hardware stop path; AI inference cannot override safety.
7. **Power and charging:** battery/BMS/charger and motor/compute/sensor rails are separately specified and protected.
8. **Privacy and cybersecurity:** local-first data handling, physical camera barrier, independent capture inhibit, separate microphone mute, access/retention/deletion controls and authenticated updates.
9. **Service and diagnostics:** fault reporting, safe recovery, serial/lot traceability, maintenance and replaceable modules.

## 5. Consolidated requirement register

Every requirement below is **PROPOSED / NOT VERIFIED** until implementation and evidence are reviewed. The verification method is the minimum evidence, not a claim that the test has passed.

| Requirement ID | Requirement | Minimum verification evidence | Priority | Owner |
|---|---|---|---|---|
| HOME-REQ-001 | Every observation records source/sensor ID, timestamp, units, zone, quality and provenance. | Schema and negative tests for missing/malformed fields. | P0 | Contractor implements; Founder accepts |
| HOME-REQ-002 | Stale, missing, noisy, conflicting or unhealthy inputs remain uncertain and never become SAFE. | Synthetic fault injection and supervised bench tests. | P0 | Contractor |
| HOME-REQ-003 | Reports distinguish measured observation, inference, prediction and recommendation. | Output-contract and report-evidence tests. | P0 | Founder defines; Contractor integrates |
| HOME-REQ-004 | Recommendations require human review; no direct model-to-actuator control path. | Architecture, API and interface tests. | P0 | Joint |
| HOME-REQ-005 | Loss of localisation, obstacle confidence, communication or safe battery state causes defined safe stop/hold. | Simulation, fault injection and supervised physical test. | P0 | Contractor |
| HOME-REQ-006 | Certified life-safety devices remain independent and primary. | Architecture and physical integration inspection. | P0 | Joint |
| HOME-REQ-007 | Personal data is minimised; access, retention and deletion are defined before capture. | Data-flow review and privacy tests. | P0 | Founder defines; Contractor implements |
| HOME-REQ-008 | Software, models and dependencies have exact versions, provenance and licences. | Reproducible software/model bill of materials. | P1 | Joint |
| HOME-REQ-009 | Each supported sensing function has a documented validation method and limitations. | Test plan, ground truth, calibration and results. | P0 | Contractor |
| HOME-REQ-010 | Failures are reported and recovered without silently discarding evidence. | Failure-injection, recovery and audit tests. | P0 | Contractor |
| HOME-REQ-011 | Camera uses a hand-operated opaque sliding lens cover; no powered/remote/voice/AI actuation; visible mechanical state marker; independent hardware capture inhibit; uncertain state disables capture and reports UNKNOWN. | Physical inspection, manual-cycle, rail measurement, fault injection and override rejection. | P0 | Contractor |
| HOME-REQ-012 | Default is no persistent indoor image/video recording; explicitly enabled visual analysis is local-first and transient where feasible. | Data-flow, cache/log/crash/backup persistence tests. | P0 | Joint |
| HOME-REQ-013 | Camera shutter and microphone mute are separate controls and states. | Hardware/UI inspection and independent camera/audio tests. | P0 | Contractor |
| HOME-SAF-001 | Certified life-safety equipment remains independent of AI HOME. | Architecture and integration inspection. | P0 | Contractor |
| HOME-SAF-002 | Emergency instructions are never gated by AI inference. | UI/API review and scenario tests. | P0 | Founder + Contractor |
| HOME-SAF-003 | Uncertain, stale, missing or conflicting evidence causes HOLD/UNKNOWN, not SAFE. | Fault-injection tests. | P0 | Contractor |
| HOME-SAF-004 | Physical E-stop acts independently before any movement test. | Hardware inspection and supervised stop test. | P0 | Contractor |
| HOME-SAF-005 | Mobility includes obstacle/drop-off protection and defined safe stop. | Controlled simulation, bench and physical tests. | P0 | Contractor |
| HOME-SAF-006 | Battery, charging and power have independent protection appropriate to selected parts. | Datasheets, electrical review and controlled tests. | P0 | Contractor |
| HOME-SAF-007 | Water, heat and fire exposure limits are defined before material/enclosure selection. | Hazard analysis and material/component evidence. | P0 | Contractor |
| HOME-SAF-008 | Reports distinguish observation, inference, prediction and recommendation. | Output-contract and UI tests. | P1 | Joint |
| HOME-SAF-009 | Manual camera shutter has no powered actuator; hardware capture inhibit is mechanically linked; fault/uncertainty fails closed. | Mechanical/electrical inspection, cycle and fault tests. | P0 | Contractor |
| HOME-CYB-001 | No credentials, tokens, private resident data or raw recordings are committed to Git. | Automated repository checks and review. | P0 | Joint |
| HOME-CYB-002 | External inputs are treated as untrusted and validated. | Unit, boundary and fuzz tests where practical. | P0 | Contractor |
| HOME-CYB-003 | Dependencies, workflows, models and datasets have exact versions, provenance and licence records. | SBOM/model/data inventory and review. | P1 | Joint |
| HOME-CYB-004 | Workflows use least privilege and do not expose secrets to untrusted PR code. | Workflow configuration review. | P1 | Founder + Contractor |
| HOME-CYB-005 | Local data access roles, encryption and key management are defined before resident data storage. | Threat review and security tests. | P0 | Joint |
| HOME-CYB-006 | Updates are authenticated, integrity-checked and recoverable. | Update design review and rollback test. | P1 | Contractor |
| HOME-CYB-007 | Security events are logged without unnecessary sensitive content. | Log inspection and privacy review. | P1 | Contractor |
| HOME-CYB-008 | Offline mode does not disable essential safety boundaries. | Network-loss tests. | P0 | Contractor |
| HOME-CYB-009 | Remote/voice/agent/model requests cannot actuate shutter or bypass hardware capture inhibit. | Threat review and attempted override tests. | P0 | Contractor |
| HOME-CYB-010 | Privacy mode does not persist routine camera frames; microphone state is independent. | Data-flow and negative persistence/audio-state tests. | P0 | Joint |

## 6. Safety and cybersecurity release gates

- **G0 — Requirements review:** PRS, ODD, hazards, privacy data-flow and interfaces reviewed; open items assigned.
- **G1 — Design review:** production CAD, materials, mechanical calculations, electrical schematics, power budget, exact BOM and FMEA reviewed.
- **G2 — Unpowered mechanical:** dimensional, mass, CG, stability, assembly and inspection evidence.
- **G3 — Pre-power:** battery/BMS/charger, wiring, fuse/protection, insulation/clearance, polarity and E-stop review signed before energisation.
- **G4 — Restrained subsystem:** sensor, compute, motor and safety functions tested in controlled fixtures with independent stop.
- **G5 — Controlled mobility:** only after drive/stop critical failure is closed, CG and stability evidence exist, risk controls are approved and a qualified test operator signs the procedure.
- **G6 — Integrated prototype acceptance:** all required test evidence, NCR closure, traceability, service and source-file handover reviewed.

No gate is passed by a document alone. The relevant implementation, measured result, raw evidence, configuration hash, reviewer and disposition must be recorded.

## 7. Traceability and change control

- Each requirement keeps its ID across PRS, CAD/ICD, BOM, software, risk register, test case, NCR and handover.
- Requirement status may move from PROPOSED to IMPLEMENTED only with implementation reference; to VERIFIED only with reviewed evidence; to ACCEPTED only with authorised disposition.
- Changes record old/new text, reason, date, author, impacted subsystems, hazards, tests, BOM and approvals.
- Failed tests remain visible. Corrective action does not erase the original failure.
- A missing requirement, unknown source, unresolved hazard or unsupported performance claim remains OPEN/HOLD.

## 8. Known blockers and current decision

The current qualification baseline is controlled in `docs/AI_HOME_12_DOMAIN_QUALIFICATION_RELEASE_MATRIX_V1.0.md`. In particular:
- mechanical strength, battery/BMS, electrical, electronics, AI, RF, sensors and durability are NOT TESTED;
- stability/CG and manufacturing/QC are WAITING FOR DATA;
- drive/collision/stopping distance is FAIL and is a critical blocker;
- regulations are PENDING ASSESSMENT.

The sensor ICD and camera placement are candidate templates, not selected devices or proven coverage. The power/thermal budget remains TEMPLATE_HOLD with null component inputs. No physical prototype results are claimed.

**Decision:** Founder requirements preparation may continue. Contractor feasibility/design review may proceed under the existing RFQ. Procurement, battery energisation, unrestricted mobility, production release and market release remain HOLD until their gates are explicitly closed.

## 9. Source documents

- `docs/PRODUCT_REQUIREMENTS.md`
- `docs/SAFETY_AND_CYBERSECURITY_REQUIREMENTS.md`
- `docs/AI_HOME_FOUNDER_ENGINEERING_INPUT_PACKAGE_REV_A.md`
- `docs/AI_HOME_12_DOMAIN_QUALIFICATION_RELEASE_MATRIX_V1.0.md`
- `docs/AI_HOME_SENSOR_SIGNAL_ICD_AND_CAMERA_PLACEMENT_V1.0.md`
- `config/ai_home_sensor_signal_icd_v1.json`
- `config/ai_home_camera_sensor_placement_v1.json`
- `config/ai_home_power_thermal_budget_v1.json`
- `docs/AI_HOME_PHYSICAL_END_TO_END_QUALIFICATION_PLAN_V1.0.md`
- `docs/requirements/AI_HOME_PHYSICAL_PRIVACY_SHUTTER_V1.md`

**This PRS is a controlled Founder requirements baseline, not a production design, supplier approval, safety certification or authorisation to manufacture.**
