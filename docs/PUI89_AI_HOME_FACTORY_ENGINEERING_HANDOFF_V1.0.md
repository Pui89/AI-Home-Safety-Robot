# PUI89 AI HOME — Factory Engineering & First Prototype Build Handoff

**Document ID:** PUI89-HOME-FACTORY-001  
**Version:** 1.2  
**Product baseline:** AI HOME Rev X1 / GEO-DCN-001  
**Issue status:** CONTROLLED RFQ PACKAGE — ENGINEERING DEVELOPMENT + ONE-PROTOTYPE PROPOSAL  
**Build authorization:** **NOT GRANTED**  
**Design freeze / procurement / fabrication:** **HOLD**

## 1. Purpose and request to the prime contractor

PUI89 is preparing the first physical AI HOME prototype. The selected contractor is expected to take end-to-end responsibility for engineering completion and delivery of **one integrated, working prototype**, not merely fabricate isolated parts.

Request a non-binding proposal covering:
- engineering discovery, requirements closure and design review;
- mechanical, electrical, embedded-control, sensing, local-AI and safety architecture;
- native CAD, drawings, calculations, BOM and traceability;
- sourcing and verification of eligible non-China-origin components;
- fabrication, machining, electronics assembly, wiring, integration and software bring-up;
- verification, controlled prototype testing, troubleshooting and corrective action;
- complete as-built documentation, source/configuration handover, training and service plan.

This document is a controlled engineering-development/RFQ basis. It is **not** a build-to-print drawing set, purchase order, production release, or permission to start procurement or fabrication. The contractor must close the missing engineering inputs and submit the complete prototype design package for written Founder approval before any build activity.

## 2. Contract and accountability model — one prime contractor

PUI89 intends to engage **one main factory / turnkey engineering contractor** as the single accountable prime contractor for the complete prototype.

The prime contractor shall remain responsible for:
1. requirements clarification and systems engineering;
2. mechanical design, CAD, drawings, materials and DFMA;
3. electrical design, power distribution, battery/BMS/charging and wiring;
4. embedded control, deterministic safety functions and fault handling;
5. sensor integration, local AI/software integration and privacy controls;
6. supplier selection, component verification and Non-China traceability;
7. fabrication, machining, electronics assembly, mechanical assembly and integration;
8. verification planning, test execution, defect correction and evidence;
9. as-built records, software/source/configuration handover, service documentation and warranty.

The prime may use subcontractors or specialist suppliers, but remains fully accountable for their work, competence, safety, quality, origin evidence, schedule, interface control, defects and final acceptance. PUI89 does not intend to manage several unrelated contractors for separate disciplines.

The prime must identify every proposed subcontractor, actual manufacturing site, supplier and sub-tier supplier before approval. No undisclosed subcontracting, supplier substitution or manufacturing-site change is permitted.

## 3. Controlled product definition and design inputs

| Parameter | Controlled input | Status / instruction |
|---|---|---|
| Product | PUI89 AI HOME | First physical PUI89 prototype priority |
| Product revision | Rev X1 | Current engineering baseline |
| External envelope | W 270 × D 320 × H 304 mm | Provisional owner target only; not validated, frozen or released |
| Historical R05 | W 260 × D 315 × H 334 mm | Reference only; do not fabricate from R05 |
| Complete robot mass | 4–6 kg target | Includes battery and all installed hardware; not measured |
| Maximum complete mass | 10 kg | Design ceiling, not target; must not be exceeded |
| Payload | TBD | No payload rating may be assumed |
| Mobility | Four-wheel indoor concept | Exact drive architecture, wheel arrangement and speed remain open |
| Initial operation | Supervised indoor prototype | No unattended operation approval |
| Identity/privacy | No face identification, biometric identification or resident profiling | Mandatory |
| Home-system authority | AI HOME must not control locks, breakers, valves, appliances or certified alarms | Advisory / owner-authorised assistance only |
| Cloud dependence | Essential safety and local control must work without cloud | No mandatory paid API, hosted inference or subscription |
| Safety devices | Certified smoke/fire/CO/gas/electrical protection remain independent and primary | AI HOME is not a certified alarm or replacement |

The owner target envelope is governed by [GEO-DCN-001](AI_HOME_GEOMETRY_BASELINE_DECISION_GEO-DCN-001.md). The contractor shall conduct a packaging trade study and must not silently enlarge, shrink or freeze the envelope. Any proposed change requires a documented trade study and written Founder decision.

### 3.1 Current engineering evidence boundary

The current Rev X1 working branch contains:
- a FreeCAD macro source for a native reference-document foundation, provisional envelope, datums and unresolved interface register;
- an OpenSCAD provisional envelope reference and a validated envelope STL;
- a three-view SVG reference drawing;
- preliminary calculation utilities for mass/CoG, idealised drive torque, stopping distance and static support-polygon margin;
- a component interface/provenance register and test report.

These items are **engineering foundations only**. The FreeCAD macro has not been executed in FreeCAD and no native .FCStd assembly has been verified. The OpenSCAD/SVG artifacts are not component-level manufacturing drawings. No selected component geometry, mounting location, wheel layout, real BOM, fit/clearance, mass/CoG, wheel loads, structural strength, braking, E-stop, electrical, battery, thermal or physical performance has been verified.

The current motor entry FAULHABER 3274G024BP4 is research-only. Its exact lot origin, sub-tier origins and ownership/control evidence are not verified; it is not an approved component and must not be placed in the prototype BOM without closing every provenance gate.

### 3.2 Current software and model-readiness snapshot (2026-12-29)

- AI HOME current-main source/test files were retrieved and executed in GPT-side isolated harnesses: **31 Python unittest cases passed** across all five Python test modules; the CadQuery STEP round-trip geometry test passed for the single provisional 270 × 320 × 304 mm envelope solid; and the dashboard JavaScript self-test script passed **14/14 checks** under Node.js with a minimal DOM shim. Total: **46 software/geometry checks passed**.
- These harnesses execute the retrieved source/test contents but are not a canonical Git checkout or the repository's official full-suite CI run. The dashboard test used a minimal DOM shim, not a real browser. They verify software reference logic and the provisional envelope geometry only.
- AI HOME PR #187 quality-gate run 52374857574 and security-audit run 52374857573 completed successfully on functional-code commit cc6e4cd0c2da10f03c42a4a2afc4709b26aa76cd. Subsequent PR updates were documentation-only; no new workflow run is claimed for the current documentation head. These are repository audit workflows, not physical-product validation.
- The Shared AI Core model registry contains 17 candidate records: 11 PENDING_REVIEW and 6 HOLD. Across the complete 17-candidate × six-product cross-check, 102 candidate/product cells were accounted for: 51 declared mappings, 51 non-mappings, 42 mapped PENDING_REVIEW cells (NOT_RUN) and 9 mapped HOLD cells (BLOCKED). AI HOME has eight declared candidate mappings: seven PENDING_REVIEW and one HOLD. These are registry mappings only, not approved selections or evidence of integration.
- GPT-side independent registry validation accounted for all 102 cells and checked the per-product mapping totals. No model weights were downloaded or loaded; no real-image/video inference, accuracy, calibration, robustness, latency or target-device test is claimed. The Shared AI Core Python suite and the newly authored repository matrix test have not yet been executed in the canonical repository environment.
- The exhaustive matrix report and regression test are included in Draft Shared AI Core PR #682 (not merged): [17 × 6 candidate/product matrix](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/docs/six-product-test-evaluation-2026-12-29/docs/validation/PUI89_SHARED_CORE_ALL_CANDIDATES_6_PRODUCT_MATRIX_20261229.md) and [matrix regression test](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/docs/six-product-test-evaluation-2026-12-29/tests/test_shared_core_all_candidate_product_matrix.py). This handoff does not treat the registry mapping or PR as a released, approved AI configuration.
- Camera/sensor choice, model checkpoint, compute, antenna/radio configuration, motor/gearbox/wheel configuration and all installed component locations remain engineering decisions for WP-02 through WP-07, subject to origin/licence/ownership evidence and written Founder approval.

**Factory instruction:** quote the engineering work and one-prototype route only. Do not select, purchase, substitute or install hardware or materials on the assumption that the software/model stack is validated. G2 remains blocked until model/task evidence, requirements, safety architecture, exact MPN BOM, Non-China provenance and pre-approved test acceptance limits are complete and accepted in writing.

## 4. Operating and safety requirements for the first prototype

The prime contractor shall define and document a narrow, measurable initial operating design domain (ODD) before detailed design. At minimum:
- indoor residential floors only;
- supervised operation during all prototype mobility tests;
- low-speed, bounded movement with a documented stop distance and safe recovery method;
- no stair climbing, outdoor use, flood operation or operation on unassessed surfaces;
- no face recognition or biometric identification;
- physical camera privacy control and unmistakable camera-active indication if an imaging sensor is retained;
- no remote or AI-initiated override of the physical privacy control;
- no AI, cloud service or language-model output may bypass deterministic safety interlocks;
- loss of communications, stale/invalid sensor input, watchdog fault, controller fault, battery/BMS fault, over-temperature or emergency-stop activation must lead to a documented safe state;
- movement must be inhibited when the safety controller cannot establish a valid safe-to-move state;
- manual recovery, isolation and service procedures must be documented;
- no direct control of locks, mains breakers, valves, appliances or certified alarms.

The design shall include a physical emergency-stop / movement-inhibit strategy, guarded moving parts, bump/contact response, tip/overturning analysis, battery isolation, fusing and overcurrent/short-circuit protection, charging interlocks, thermal monitoring, strain-relieved wiring and accessible service isolation. The prime contractor must propose the detailed architecture and demonstrate it through design review and test evidence.

## 5. Required engineering work packages and deliverables

The prime contractor shall provide the following controlled deliverables. Each file must carry document number, revision, date, author/checker, units, applicable product configuration and change history.

### WP-01 — Requirements and systems engineering
- Product Requirements Specification (PRS) and measurable requirement IDs.
- Initial ODD, use cases, exclusions, user interaction and privacy states.
- System architecture, subsystem boundaries, interface-control document (ICD).
- Requirements traceability matrix linking requirement → design output → test method → result.
- Assumptions, open questions, Technical Queries (TQ), hazard log and decision register.

### WP-02 — Mechanical design, CAD and DFMA
- Full native, editable CAD assembly with complete assembly tree and component identifiers.
- Controlled 2D drawings with datums, dimensions, tolerances, material/finish, critical characteristics and revision.
- STEP exports reconciled to native CAD; PDF/DXF drawing package.
- Wheel/drive layout, guards, bumper, chassis, enclosure, access panels, fasteners, lifting/handling points and service clearances.
- Fit/interference, wheel sweep, floor clearance, cable bend radius, connector access, assembly sequence and tolerance-stack reports.
- Structural load paths, fastening/joint design, impact/handling assumptions and serviceability review.
- Material specifications and certificates/traceability for all structural and enclosure materials.

### WP-03 — Electrical, battery and power
- Electrical architecture and power-tree diagram.
- Complete schematics, harness drawings, connector pinouts, wire gauge, insulation, grounding/bonding and labelling.
- Rail voltage/current budget including continuous, peak, startup and fault conditions.
- Fuse/protection coordination, disconnect, reverse-polarity, short-circuit, overcurrent and undervoltage strategy.
- Exact battery/cell/pack, BMS and charger specification with datasheets, pack drawing, thermal limits and origin evidence.
- Charging interface, interlocks, isolation and safe maintenance procedure.
- Electrical inspection and bench-test procedures with pre-approved acceptance limits.

### WP-04 — Drive, mobility and mechanical analysis
- Drive architecture trade study; no wheel/motor count or layout may be assumed.
- Exact wheel, motor, gearbox, encoder, driver and bearing models with MPNs and dimensioned drawings.
- Torque, speed, duty, current, efficiency and thermal calculations using traceable inputs.
- Installed mass ledger, component coordinates, CoG, wheel reactions and payload-case sensitivity.
- Static and dynamic tip/stability assessment for turning, acceleration, braking and applicable floor slopes.
- Stopping-distance and fault-response analysis, including independent stop path.
- Floor transition, turning, obstacle/contact and manual recovery test procedures.

### WP-05 — Sensors, compute, local AI and signal interfaces
- Sensor-to-use-case matrix explaining why each sensor is necessary.
- Exact sensor and compute candidates with MPN, revision, dimensions, interfaces, power, performance limits, lifecycle and origin.
- Mounting/FOV/coverage/blind-zone/calibration plan and sensor health monitoring.
- Local-first software architecture, model/runtime dependency list and offline behaviour.
- Signal/antenna/radio interface specification where wireless links are used: frequency band, protocol, antenna type/location, connector, cable loss, coexistence, EMC assumptions, link-loss behaviour and legal-market constraints.
- No unapproved cloud, paid API, subscription, China-origin model/weights, compute, hardware or platform dependency.
- Data-flow, retention, access-control, cybersecurity and software bill of materials (SBOM).

### WP-06 — Deterministic safety, privacy and cybersecurity
- Hazard analysis and risk-control traceability for collision, pinch/crush, tipping, entanglement, electrical, battery, charging, thermal, fire, maintenance, transport, privacy and foreseeable misuse.
- Safety-state machine, E-stop circuit/interface, watchdog, motor inhibit and fault-injection plan.
- Camera privacy shutter and hardware-active indicator design if camera hardware is included.
- Threat model, secure update/recovery, local authentication, logging, vulnerability and dependency review.
- Evidence that AI/advisory functions cannot override deterministic safety controls.

### WP-07 — BOM, sourcing and Non-China due diligence
For every BOM line, including fasteners, wires, PCBAs, cells, sensors, motors, tooling and production consumables, provide:
- exact manufacturer legal name, exact MPN/revision and official product page;
- official datasheet and dimensioned drawing;
- quantity, unit mass, material/grade, finish, lifecycle and safety approvals;
- actual country of manufacture and actual manufacturing site for the supplied item/lot;
- COO, lot/serial or equivalent traceability and supplier declarations;
- subassembly, material, process and sub-tier origin evidence;
- manufacturer ownership, ultimate beneficial ownership/control, parent/subsidiary, JV and strategic-partner screening;
- distributor identity kept separate from actual manufacturer and manufacturing site;
- firmware/software/model/cloud/compute/platform dependencies and their origin/control;
- unit price quotation, lead time, MOQ, warranty, alternatives and end-of-life risk.

**PUI89 Non-China policy is mandatory:** no Chinese shareholders, beneficial ownership/control, joint ventures or strategic partners; no China-origin parts, materials, subassemblies, equipment, machines, tools or production inputs; no China-origin models/weights, cloud, compute, hardware, sensors or platform dependencies. Thai or other non-Chinese ownership is acceptable only after evidence-based screening. A brand's nationality, seller address or distributor location is not proof of actual origin. Unknown, conflicting or unsupported evidence = **HOLD / NOT VERIFIED**. No substitutions without written Founder approval.

### WP-08 — Fabrication, assembly and quality
- Process plan for each fabricated part, material certificates and lot traceability.
- Fabrication drawings, machining/cutting/bending/joining specifications and inspection characteristics.
- Assembly work instructions, torque schedule, harness build instructions, connector/crimp inspection and ESD controls where applicable.
- Build traveller / serial-number record, incoming inspection, in-process inspection, final inspection and nonconformance report (NCR) process.
- Calibration status and measurement-equipment register.
- Approved deviation and engineering-change process; no undocumented rework.

### WP-09 — Verification, testing and acceptance
- Verification matrix with requirement ID, method, setup, equipment, calibration, sample/configuration, acceptance limit, raw-data record, responsible person and witness.
- Bench tests before powered movement: continuity, insulation/protection as applicable, polarity, current draw, battery/BMS, charger, thermal, watchdog, E-stop and communications-loss response.
- Controlled mobility tests: unloaded movement, low-speed limits, turning, stopping, floor transitions, obstacle/contact response, stability/tip margin and manual recovery.
- Sensor and AI tests: missing/stale/conflicting inputs, degraded quality, false alarms, uncertainty/abstention, privacy states, local/offline operation and evidence logging.
- Reliability/service tests: runtime measurement, cleaning, connector retention, access, replacement, repeated start/stop and fault recovery.
- All numeric acceptance limits must be proposed with engineering justification and approved **before** the test. Do not invent pass thresholds after seeing results.
- Preserve raw measurements, logs, configuration, calibration records, software/model hashes, test video where permitted, failures, corrective actions and retest results.

### WP-10 — As-built handover and support
- As-built native CAD, STEP, drawings, schematics, harness files, BOM, supplier/COO evidence and complete revision/checksum manifest.
- Firmware and application source code, build instructions, dependency lockfiles, SBOM, model/weight provenance and configuration.
- Test procedures, raw results, reports, calibration records, NCR/TQ/ECN history and risk register.
- Assembly, operation, charging, maintenance, fault recovery, service and spare-parts manuals.
- Warranty, support response, spare-part availability, repairability and end-of-life plan.
- Training and handover session; list all known limitations and unresolved defects.

## 6. Milestone and payment/acceptance gates

The contractor shall propose a milestone schedule and itemised quotation. Payment milestones, if any, must be tied to accepted deliverables, not calendar dates alone.

| Gate | Required contractor output | Acceptance condition | Work allowed after acceptance |
|---|---|---|---|
| G0 — Discovery | Requirements, ODD, TQ register, hazard log, architecture options, schedule and quote | Founder approves scope and measurable requirements | Detailed design |
| G1 — Design package | Native CAD, drawings, ICD, calculations, electrical design, safety architecture, draft BOM and provenance dossier | Independent review complete; no unresolved critical interface or safety question | Prototype BOM and build plan review |
| G2 — Build readiness | Final prototype BOM, verified MPN/datasheets/origin, approved materials/processes, test plan and acceptance limits | Written Founder build authorisation | Purchase and fabrication for one unit only |
| G3 — Fabrication and assembly | One prototype, build traveller, inspection records, traceability and deviation log | Configuration matches approved package; all deviations dispositioned | Bench verification |
| G4 — Bench verification | Electrical, battery, thermal, E-stop, watchdog, privacy, offline and fault-test evidence | All pre-approved bench acceptance criteria pass; critical defects closed | Controlled mobility testing |
| G5 — Mobility and integrated verification | Controlled movement, stopping, stability, obstacle/contact, sensor/AI and recovery results | All pre-approved prototype criteria pass; remaining limitations documented | Final handover review |
| G6 — Handover | Complete as-built package, source/configuration, manuals, training, spares and warranty | Deliverables complete, reproducible and accepted in writing | Prototype close-out only |

A failed gate stops dependent work. Rework and retest must be documented. No production scale-up, unattended operation, customer deployment or certification claim is authorised by acceptance of a one-off prototype.

## 7. Cost and manufacturing approach for one prototype

The target is the lowest technically responsible cost for **one** prototype, without reducing safety, material integrity, traceability, test coverage or required performance.

The contractor should reduce cost by:
- using standard catalogue components with complete technical and origin evidence;
- using simple, locally available, non-China-origin fabrication processes;
- minimising custom tooling and one-off machined features where safe alternatives exist;
- designing for simple assembly, access, repair and replacement;
- consolidating operations and avoiding duplicate controllers, sensors or decorative features that do not support approved requirements;
- quoting optional design alternatives transparently with their engineering trade-offs.

Do not reduce cost by using untraceable parts, unsupported materials, undersized protection, unsafe battery/charging components, missing guards, skipped testing or undocumented substitutions.

Provide separate line items for engineering/NRE, CAD, electrical design, software integration, components, materials, fabrication, machining, PCBA/harness, assembly, tooling/fixtures, testing, certification assessment (if applicable), packaging, delivery, taxes, warranty and support. State assumptions, exclusions, quotation validity, lead times and price risks. PUI89 has not approved a budget or purchase commitment in this document.

## 8. Factory proposal response format

Please return:
1. legal entity and actual build-site details;
2. ownership/beneficial-control, parent/JV/strategic-partner declarations;
3. proposed prime-contractor project lead and responsible engineering disciplines;
4. subcontractor and supplier list with exact scope;
5. relevant examples of comparable machines/robots personally engineered and built, with the contractor's actual contribution;
6. equipment, CAD formats, measurement/calibration capability and quality-system evidence;
7. proposed technical approach and alternatives;
8. initial TQ/open-input list — do not guess missing values;
9. milestone schedule and named deliverables;
10. itemised one-prototype quotation and payment/acceptance proposal;
11. preliminary Non-China supply-chain approach and evidence plan;
12. risks, exclusions, warranty, service and handover commitments.

Preference is for a capable Thailand-based prime contractor and practical hands-on engineering/fabrication/assembly personnel. Demonstrated build skill matters more than academic title. A Ph.D. is not required and does not replace evidence of personally completed CAD, fabrication, wiring, assembly, troubleshooting and test work.

## 9. Stop-work and change-control rules

- Any missing, conflicting or ambiguous dimension, interface, material, rating or acceptance limit must be raised as a TQ.
- Do not scale, infer or reverse-engineer a manufacturing dimension from an illustrative image or envelope model.
- Do not fabricate from historical R05 geometry.
- Do not buy, substitute, import or install a component before its exact MPN, datasheet, origin and ownership/dependency evidence is approved.
- Do not start procurement or fabrication before written G2 build authorisation.
- Any design, BOM, supplier, manufacturing-site, software, model, firmware or test-configuration change requires an ECN and impact review.
- A safety-critical failure, unknown state, provenance gap or missing test evidence is a stop condition, not a waiver.
- Preserve failed tests and negative results; do not delete or relabel them as passes.

## 10. Current controlled references

- [Geometry Baseline Decision GEO-DCN-001](AI_HOME_GEOMETRY_BASELINE_DECISION_GEO-DCN-001.md)
- [Rev X1 Engineering Interface Register](AI_HOME_REV_X1_ENGINEERING_INTERFACE_REGISTER_V1.0.md)
- [Rev X1 BOM Research Register](AI_HOME_REV_X1_BOM_RESEARCH_REGISTER_V1.0.md)
- [Rev X1 CAD and Analysis Gate Plan](AI_HOME_REV_X1_CAD_AND_ANALYSIS_GATE_PLAN_V1.0.md)
- [Rev X1 Automated Test Report](AI_HOME_REV_X1_AUTOMATED_TEST_REPORT_20261229.md)
- [First Product Parallel Execution Plan](AI_HOME_FIRST_PRODUCT_PARALLEL_EXECUTION_PLAN_V1.0.md)
- [Thai Build-Team & Manufacturer Screening Standard](AI_HOME_BUILD_TEAM_AND_MANUFACTURER_SCREENING_V1.0.md)
- [Internal Layout and Mass Budget](AI_HOME_INTERNAL_LAYOUT_AND_MASS_BUDGET.md)
- [Power, Battery and Five-Sense Engineering Baseline](AI_HOME_POWER_AND_FIVE_SENSE_ENGINEERING_BASELINE.md)
- [Home/Away Privacy and Sensor Architecture](AI_HOME_HOME_AWAY_PRIVACY_AND_SENSOR_ARCHITECTURE_V1.0.md)

## 11. Document control and release statement

This is an independent founder-led PUI89 initiative. This document does not represent a registered company, manufacturing authorisation, certification, product readiness or purchase commitment.

**Current status:** prepared for future controlled issue to a prospective prime contractor as an engineering-development and one-prototype proposal request. External sending, disclosure of proprietary CAD, supplier engagement, purchase, fabrication and build authorisation require separate explicit Founder approval.

**Current build decision: HOLD.** The contractor may quote the engineering work and one-prototype route. The contractor must not begin procurement or fabrication until the complete G2 package is reviewed and written build authorisation is issued.
