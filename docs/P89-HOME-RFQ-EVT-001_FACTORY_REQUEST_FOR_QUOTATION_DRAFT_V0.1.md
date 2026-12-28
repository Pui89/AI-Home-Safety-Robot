# PUI89 AI HOME — First Integrated Prototype Factory Request for Quotation (DRAFT)

**Document ID:** P89-HOME-RFQ-EVT-001  
**Revision:** 0.1 — Founder review draft  
**Prepared:** 29 December 2026  
**Product:** AI HOME — first physical prototype  
**Requested quantity:** One (1) supervised engineering prototype  
**Commercial status:** DRAFT — NOT ISSUED / NOT AN ORDER / NOT AUTHORISATION TO FABRICATE

> **Release notice:** This document is a factory-facing draft for technical and commercial review. It may be issued to a shortlisted factory only after PUI89's explicit written approval, appropriate NDA/data-room controls, and closure of the pre-build gates in Section 12. It does not authorise purchasing, deposits, tooling, fabrication, assembly, energisation, movement testing or production.

## 1. Purpose and requested response

PUI89 invites one qualified **prime contractor** to propose an integrated engineering and build service for one AI HOME prototype. The prime contractor may use disclosed specialist subcontractors but remains the single accountable party for requirements, design, interfaces, suppliers, origin traceability, fabrication, assembly, software/AI integration, verification, quality records and final handover.

Please return:
1. A technical feasibility review identifying conflicts, missing inputs, risks and proposed resolutions.
2. A staged engineering plan with named technical leads and accountable project manager.
3. A complete, itemised quotation for engineering closure and one prototype, with NRE, materials, components, fabrication, assembly, software, testing, tooling, logistics and taxes separated.
4. A milestone schedule showing dependencies, review gates, long-lead items and critical path.
5. A complete proposed BOM with exact manufacturer, MPN/revision, material/grade, actual manufacturing site, country of origin and evidence for every line.
6. A verification and acceptance plan with measurable limits proposed for PUI89 approval before testing.
7. A complete editable handover and service/support proposal.

Do not assume missing specifications. Raise a numbered Technical Query (TQ) for every ambiguity, conflict or missing value. Clearly distinguish verified facts, supplier claims, estimates and assumptions.

## 2. Product intent and operating boundary

AI HOME is a compact, four-wheel, indoor home-assistance and condition-awareness robot. The first prototype is for **supervised engineering evaluation in a controlled, unoccupied test area**, followed only by an approved supervised indoor mock-up.

It is an additional awareness and assistance layer. It is not:
- a certified smoke, fire, carbon-monoxide, gas, electrical or water-protection system;
- a medical device, diagnostic device or caregiver substitute;
- an autonomous emergency responder;
- a security, enforcement, resident-identification or surveillance system.

The robot must not claim that a room or building is safe. Existing certified household/building safety devices must remain independently installed and operational.

## 3. Controlled product targets — not released manufacturing dimensions

| Parameter | Current owner target / rule | Status |
|---|---|---|
| Overall envelope | W 270 × D 320 × H 304 mm | Provisional target; not frozen or validated |
| Complete mass | 4–6 kg including battery and all installed hardware | Target; not measured |
| Maximum complete mass | 10 kg including battery and installed hardware | Design ceiling, not target |
| Mobility | Four-wheel, indoor configuration | Product requirement; detailed drive layout open |
| Payload | TBD | Must be calculated and validated; do not assume a payload |
| Speed / stopping distance | TBD | Contractor to calculate and propose limits for approval |
| Battery chemistry / voltage / capacity | TBD | No cell, pack, BMS or charger pre-approved |
| Compute / MCU / motor controller | TBD | Exact models and origins require approval |
| Sensor set / placement / FOV | TBD | Each sensor must have a justified use case and evidence |
| Runtime / noise / coverage | TBD | No performance claim until measured and accepted |

**Historical geometry warning:** R05 (260 × 315 × 334 mm) is reference-only and must not be used for fabrication or procurement. The currently available Rev X1 STEP is a single outer-envelope reference solid only; it does not contain chassis, wheels, motors, battery, electronics, sensors, wiring, fasteners, guards or payload. It is not an assembly or manufacturing CAD. No native FreeCAD assembly, released 2D drawings, tolerances or component-fit evidence is currently approved.

The factory must complete the packaging and design trade study and submit the proposed controlled assembly for review. Do not silently alter the owner target. Any proposed envelope change requires a TQ and written PUI89 approval.

## 4. Mandatory design, safety and privacy requirements

### 4.1 Mechanical and mobility
- Design a serviceable chassis and enclosure with protected wiring, guarded wheels/pinch points, impact protection, lifting/handling provisions and safe access for maintenance.
- Compare drive architectures and justify wheel type, wheelbase, motor/gearbox, support arrangement, turning behaviour and braking/stopping strategy.
- Calculate wheel loads, traction, torque/current, duty, thermal limits, stopping distance, tip stability, centre of gravity and payload effects.
- Define permitted floor types, rugs, cables, thresholds, transitions, doorway clearance, turning space and stair/edge protection.
- Software-only edge detection is not an acceptable sole physical fall-prevention measure.
- No payload rating may be stated until supported by calculations and controlled testing.

### 4.2 Electrical, battery and thermal
- Provide a complete power tree, schematics, harness drawings, connector pinouts, wire sizing, fusing, overcurrent/short-circuit protection, isolation and test points.
- Engineer battery, BMS, charger and enclosure as a compatible system. Provide exact cell/pack manufacturer, model, chemistry, lot traceability, manufacturing origin, datasheets and applicable safety/transport evidence.
- Include protection against applicable over/under-voltage, overcurrent, short circuit, overtemperature and charging faults.
- Verify peak and continuous current against compute, motor and transient/stall loads.
- Provide thermal analysis and measured temperatures under an approved duty cycle.
- No improvised battery abuse testing, unqualified mains work or unapproved charging arrangement.

### 4.3 Deterministic safety and control
- Provide a physical, accessible emergency stop and an independent motor-power inhibit / safe isolation strategy.
- Define watchdog, controller reset, power loss, communication loss, sensor failure, stale data, low battery and overtemperature behaviours.
- AI/model outputs are advisory proposals only. AI, cloud, voice, app or network commands must never override E-stop, hardware inhibit, deterministic safety limits or human authority.
- No direct model-to-actuator control.
- Missing, invalid, stale, contradictory or uncalibrated evidence must produce a defined UNKNOWN / HOLD / SAFE-HOLD state, never a fabricated normal/safe conclusion.
- Manual recovery and safe service isolation must be documented.

### 4.4 Privacy and data protection
- No face recognition, face identification, identity profiling, resident scoring or persistent cross-session identity.
- Every image-capturing camera lens must have an owner-operated, opaque physical privacy cover. Only direct physical owner action may open it; AI, software, voice, automation, app, remote operator or network service must never open it.
- If shutter state is uncertain or its state sensing fails, image capture and processing remain disabled.
- Camera and microphone permissions are independent. If audio sensing is included, specify a physical mute and its fail-safe behaviour.
- Local-first processing; no mandatory cloud, paid API, external upload or remote viewing.
- No persistent raw image/video/audio recording by default. Any proposed retention must be separately justified, minimised and approved.
- Provide data-flow, access-control, retention, deletion, update-security and threat-model documentation.

## 5. Strict Non-China ownership and supply-chain eligibility

This is a mandatory pass/fail condition and cannot be offset by price or technical capability.

The prime, its parent/controlling entities and every subcontractor must disclose legal identity, ownership, beneficial ownership/control, parent relationships, joint ventures and strategic/manufacturing partnerships. PUI89 prohibits China-based ownership or beneficial control, Chinese-company joint ventures or strategic/manufacturing partnerships, and China-origin inputs under its supply-chain policy.

No China-origin component, material, cell, PCB, sensor, motor, cable, fastener, subassembly, machine, tool, equipment or manufacturing input is permitted. No China-origin model weights, hosted compute/cloud or critical hardware/software platform dependency may be introduced.

For **every** proposed BOM line provide:
- actual legal manufacturer and exact MPN/model/revision;
- material and grade, where applicable;
- actual manufacturing/assembly site and country of origin (COO);
- supplier and disclosed sub-tier identity;
- manufacturer datasheet and origin evidence;
- lifecycle/availability and lead-time evidence;
- ownership/control screening for relevant suppliers;
- lot/serial traceability method and evidence date.

Brand nationality, distributor address, seller location or a verbal assurance does not establish COO. Unknown, conflicting, incomplete or unverifiable origin = **HOLD / NOT VERIFIED**. No substitution, source change, site transfer or sub-tier change without prior written PUI89 approval. Flow these requirements down to every subcontractor.

## 6. Integrated prime-contractor scope and deliverables

The prime is responsible for the complete integrated result, including disclosed subcontractors.

| ID | Deliverable | Required handover / acceptance evidence |
|---|---|---|
| D01 | Requirements and operating design domain | Approved requirements, use cases, exclusions, assumptions and traceability matrix |
| D02 | System architecture and interfaces | Block diagrams, interface-control document, power/data/control boundaries and failure states |
| D03 | Mechanical engineering | Editable native CAD assembly, assembly tree, STEP, dimensioned PDF/DXF, tolerances, materials, fasteners, mass/CoG and stability calculations |
| D04 | Electrical and power | Editable schematics/PCB files, harness drawings, pinouts, power budget, protection calculations and inspection/test points |
| D05 | Battery and charging | Exact pack/cell/BMS/charger evidence, compatibility, protection, thermal analysis and safe operating instructions |
| D06 | Mobility | Exact wheel/motor/gearbox/driver evidence, load/torque/current/thermal calculations, speed and stopping design |
| D07 | Embedded safety and firmware | Editable source, build instructions, versioned binaries, watchdog, E-stop interface, motor inhibit, fault-state tests and logs |
| D08 | Sensors and AI | Exact model/datasheet/origin, calibration, health contract, local inference, limitations, abstention and privacy tests |
| D09 | Complete BOM | Machine-readable BOM with all part, material, manufacturer, MPN, COO/site, ownership, lifecycle, quantity and evidence fields |
| D10 | Manufacturing and assembly | Process plan, work instructions, fixtures, torque schedule from released data, inspection plan, traveller and NCR/TQ records |
| D11 | Verification and validation | Requirement-to-test matrix, approved procedures, calibrated instruments, thresholds, raw data, results, deviations and retests |
| D12 | Prototype and handover | As-built configuration, serial/lot records, editable sources, CAD exports, manuals, maintenance/recovery, spares and open issues |

PDF-only handover is not acceptable where an editable native source exists. All files must identify document ID, revision, date, author, status and dependencies. PUI89 retains design authority and final acceptance rights. IP, source-file ownership/licensing, confidentiality, data security, warranty, liability and exit assistance must be expressly agreed in the contract before work starts.

## 7. Prototype cost optimisation — process efficiency, not quality reduction

The objective is to minimise the cost of **one** first prototype while retaining production-intent material quality, component quality, structural integrity, electrical protection and safety.

Acceptable cost-reduction proposals include:
- standard, traceable, non-China-origin components instead of unnecessary custom parts;
- design-for-manufacture and design-for-assembly (DFMA);
- reducing part count and assembly operations where engineering review confirms no loss of function or safety;
- simple fabrication processes and standard stock sizes where material grade and properties remain compliant;
- modular brackets, common fasteners and accessible service modules;
- avoiding production tooling, moulds or cosmetic tooling that is not required for one engineering prototype;
- using temporary, clearly identified engineering fixtures that do not become part of the delivered product;
- parallel engineering reviews and early interface closure to prevent rework.

Not acceptable:
- substituting lower-grade materials or untraceable parts;
- removing E-stop, guards, fuses, BMS, isolation, physical privacy controls or required tests;
- reducing wire gauge, fastener grade, wall thickness or safety margins without approved calculations;
- using counterfeit, reclaimed, undocumented or unknown-origin parts;
- skipping inspection, calibration, traceability or corrective action;
- treating a visual mock-up or non-functional shell as the requested integrated prototype.

Quote the lowest-risk, lowest-cost compliant option and list alternatives separately with technical impact and evidence.

## 8. Verification and prototype acceptance

Before any test, submit a procedure with objective acceptance limits, setup, prerequisites, instrument calibration, safety controls and data-recording method. PUI89 must approve limits before execution. Do not invent or self-approve thresholds.

Minimum test domains:
1. Incoming inspection, part identity, material and origin traceability.
2. Dimensional inspection, fit, clearances, fastener retention and service access.
3. Complete mass, centre of gravity, wheel loads and tip/stability analysis.
4. Structural/joint review and approved proof testing where appropriate.
5. Electrical continuity, polarity, insulation/protection as applicable, fusing and isolation.
6. Battery/BMS/charger compatibility, fault response and thermal monitoring.
7. Emergency-stop response, independent motor inhibit, watchdog and safe-state fault injection.
8. Controlled low-speed mobility, turning, traction, floor transitions and measured stopping distance.
9. Wheel/pinch guarding, contact response, stair/edge prevention and manual recovery.
10. Compute/electronics thermal behaviour, noise and measured runtime under defined duty.
11. Sensor calibration, coverage/blind zones, freshness, health faults and uncertainty.
12. Privacy shutter and hardware capture inhibit; microphone mute if applicable; offline and data-retention checks.
13. Software/AI regression, deterministic replay, no direct actuator authority and human-review boundary.
14. Serviceability, repair, spares, maintenance and complete as-built record.

Testing sequence: design review → incoming inspection → unpowered mechanical inspection → electrical/bench verification → safety gate review → separately authorised supervised mobility test in an unoccupied controlled area → controlled indoor mock-up. No hazardous testing in an occupied home. A successful software test or simulation is not a physical safety validation or regulatory certification.

## 9. Gate-based execution and approval

| Gate | Required PUI89 approval evidence | Permitted work after written pass |
|---|---|---|
| G0 — Requirements | Primary use case, operating domain, requirements, hazards and exclusions | Detailed design |
| G1 — Design review | Controlled native CAD/drawings, interfaces, mass/CoG, structure/stability, power and mobility calculations, privacy design | Final design closure |
| G2 — Supply-chain clearance | Complete proposed BOM, manufacturers, sites, COO, ownership/control, sub-tier and rights evidence | Approved procurement only |
| G3 — Build readiness | Released prototype drawings, approved materials/parts, assembly/inspection plan, risk controls, E-stop, bench-test plan and measurable acceptance limits | Submit build package for explicit authorisation |
| G4 — Prototype build authorisation | Separate written Founder approval identifying exact revision, BOM, factory, scope, budget and test restrictions | Controlled procurement/fabrication/assembly |
| G5 — EVT verification | Raw bench and controlled mobility evidence, deviations, corrective actions and retests | Engineering handover review |
| G6 — Handover | As-built files, traceability, manuals, maintenance/recovery, spares, open risks and acceptance record | Next-stage decision only |

No gate is passed by document delivery alone. No production release, regulatory certification, unattended operation or commercial launch is implied by EVT acceptance.

## 10. Quotation format requested

Provide separate line items for:
- requirements review and technical queries;
- mechanical CAD/DFMA and drawings;
- electrical/power/battery design;
- embedded control, firmware and local AI/sensor integration;
- supplier qualification and Non-China evidence collection;
- each BOM line (manufacturer, MPN, quantity, unit price, COO/site, lead time);
- fabrication, machining, finishing and assembly labour;
- fixtures/tooling/NRE (identify reusable vs one-off);
- software integration, calibration and test labour;
- external laboratory or compliance assessment (identify scope and accreditation);
- packaging, transport, tax and other charges;
- warranty, support, spares and maintenance.

Show assumptions, exclusions, validity period, currency, tax treatment, payment milestones, cancellation/termination terms, schedule risks and quote options. Identify any advance payment or non-refundable commitment separately; none is approved by this draft.

## 11. Prime-contractor qualification response

Submit:
- legal entity, worksite and ownership/beneficial-control disclosures;
- organisation chart and named accountable project manager / technical leads;
- list of all subcontractors and suppliers proposed;
- relevant completed mechatronics/robotics prototype examples with verifiable evidence;
- capability and equipment list, measurement/calibration capability and quality process;
- sample redacted CAD/drawing/BOM/test/handover pack;
- safety, cybersecurity, privacy and data-handling process;
- Non-China ownership and supply-chain declaration;
- references where available;
- proposed project plan, risk register and communication/escalation process.

Practical build and integration evidence is more important than academic titles alone. Refusal to disclose origin/site/ownership, unapproved substitution, falsified evidence, unsafe work, or refusal to accept single-point accountability is disqualifying.

## 12. Current open items — factory must not guess

The following are intentionally open and require engineering closure before build:
- approved primary use case and exact operating design domain;
- native FreeCAD assembly and controlled component packaging;
- final envelope/datum/tolerances and 2D manufacturing drawings;
- frame/enclosure materials, grades, thicknesses, finishes and process;
- drive architecture, wheel/motor/gearbox/driver/brake selection;
- payload, speed, stopping distance, stability and obstacle/edge protection limits;
- battery chemistry, pack voltage/capacity, BMS, charger, connector and protection;
- compute/MCU/PCB, sensors, exact models, mounting, FOV and calibration;
- physical privacy shutter mechanism and independent capture inhibit;
- wiring/harness, connectors, fusing, thermal paths and service isolation;
- full BOM, manufacturer/site/COO/ownership evidence and dated quotations;
- numeric acceptance criteria, test fixtures/instruments and applicable regulatory assessment.

The currently available Rev X1 outer-envelope reference is not suitable for fabrication. The historical R05 geometry is not suitable for fabrication. If any required input is absent, stop and submit a TQ; do not select a substitute or manufacture to an assumption.

## 13. Submission and communication

Return one consolidated technical and commercial proposal referencing **P89-HOME-RFQ-EVT-001 Rev 0.1**. Mark every item as VERIFIED, PROPOSED, ESTIMATED, OPEN or NOT VERIFIED and attach supporting evidence. Identify all deviations in a separate compliance matrix.

**PUI89 Design Authority:** PUI89 Founder / authorised representative  
**External contact details:** to be supplied by PUI89 only when the RFQ is formally issued.

---

**End of draft.** This document requests a proposal only. It is not a purchase order, contract award, build authorisation, production release or permission to incur cost.
