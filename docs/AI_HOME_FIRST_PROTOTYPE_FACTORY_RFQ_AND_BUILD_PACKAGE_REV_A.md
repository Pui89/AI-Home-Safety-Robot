# PUI89 AI HOME — First Physical Prototype Factory RFQ & Turnkey Build Package

**Document ID:** P89-AH-RFQ-001  
**Revision:** A — consolidated engineering/RFQ issue  
**Issue date:** 29 December 2026  
**Product:** AI HOME Safety Robot — first physical prototype, quantity 1  
**Contract model:** One accountable prime contractor / turnkey engineering engagement  
**Status:** **CONTROLLED RFQ BASELINE — NOT A PRODUCTION RELEASE, NOT AUTHORISATION TO ENERGISE OR DRIVE**  
**Project owner:** PUI89 Independent AI & Robotics Initiative

> This document consolidates the existing AI HOME factory engineering handoff and verification baseline. It does not replace the controlled CAD, drawings, BOM, interface-control documents or qualification matrix. Where those source artefacts conflict or contain TBD/HOLD, the factory must raise a Technical Query and must not guess.

## 1. Request to the factory

PUI89 requests a non-binding technical proposal, feasibility review, schedule and itemised quotation from one prime contractor to engineer, design, source, fabricate, assemble, integrate and hand over **one complete AI HOME engineering prototype**.

The prime contractor may use qualified subcontractors but remains solely accountable to PUI89 for interface control, configuration, quality, traceability, integration, test evidence, issue resolution and final handover.

The first engagement is a one-unit engineering prototype, not a production order. The factory shall quote the lowest technically responsible build cost using standard commercially available parts, modular design, efficient fabrication and minimum custom tooling. Cost reduction must not remove safety functions, weaken materials, bypass tests, substitute unapproved components or violate origin/rights requirements.

## 2. Product intent and operating boundary

AI HOME is a compact, four-wheel, indoor mobile home-safety awareness robot. It supports owner-authorised zone observation, supervised patrol, qualified event detection, local/user alerts and safe return/recovery where validated.

It is **not** a certified smoke/fire/CO/gas alarm, medical device, CCTV replacement, security guard, emergency responder or guaranteed life-safety system. It shall not chase, touch, restrain or physically intervene with people.

- No face recognition, face identification, biometric identity matching or demographic inference.
- Privacy-by-design, visible camera/privacy state, local safe operation and user controls are required.
- No cloud connection may be necessary for essential stop/safe-state behaviour.
- One robot is assigned to one floor. The baseline robot does not climb stairs, use lifts or autonomously transfer between floors.
- The robot must identify unvisited, occluded, blocked or out-of-range zones as unknown; patrol completion is not proof of complete floor coverage.

## 3. Controlled envelope — targets, not approved production tolerances

| Parameter | Current engineering target / boundary | Factory action |
|---|---|---|
| Width | 250–280 mm | Confirm in full assembly CAD and doorway/turning analysis |
| Depth | 300–330 mm | Confirm in full assembly CAD |
| Height | 300–350 mm | Confirm sensor sightlines, stability and service access |
| Complete mass | 4–6 kg target; 10 kg absolute design ceiling, not target | Produce mass ledger and calculated/measured CG |
| Mobility | Four-wheel indoor base | Propose justified drive architecture; prove stopping and safe state |
| Payload | TBD | Do not assume 1 kg or 2 kg; calculate and test before approval |
| Floor coverage | 100 m² baseline qualification scenario; 150 m² per-floor design target | Do not claim until repeatable floorplan qualification |
| Clearance | Existing Rev A reference 33.5 mm only | Recalculate from controlled CAD and obstacle tests |

Existing envelope references are engineering references only. They do not establish that a complete robot has been built or that components fit.

## 4. Mandatory turnkey scope

The prime contractor's scope includes all work necessary for a complete, traceable, testable prototype:

1. Requirements review, use-case/operational-design-domain (ODD) clarification and Technical Query register.
2. Mechanical architecture, industrial design, chassis, enclosure, wheel guards, bumpers, service panels, cable routing, lifting/handling and docking interfaces.
3. Complete native parametric CAD assembly, part drawings, tolerances, material callouts, STEP and dimensioned PDF/DXF exports.
4. DFMA review, structural calculations, wheel loads, mass properties, centre of gravity and static/dynamic stability analysis.
5. Drive train selection, motor/gearbox/wheel/braking design, speed limiting, stopping-distance model and independent emergency-stop path.
6. Electrical architecture, schematics, PCB/harness design as needed, connector pinouts, grounding, fuses, overcurrent/short-circuit protection and isolation.
7. Battery, BMS, charger and charging interface design, cell/pack traceability, thermal monitoring, protection and safe isolation.
8. Compute/control electronics, firmware and software integration, watchdogs, fault handling and configuration/version control.
9. Sensor selection and mounting, exact field-of-view coverage, blind-zone analysis, calibration and timestamp/synchronisation interface.
10. Local AI/perception integration only with approved software/model/data provenance; no unapproved model download or cloud dependency.
11. Wi-Fi/RF/antenna architecture, coexistence, range and security test plan.
12. Prototype fabrication, finishing, procurement, assembly, wiring, bring-up and supervised debugging.
13. Verification procedures, calibrated test equipment, raw test results, nonconformance reports, corrective actions and regression tests.
14. Operator/service instructions, maintenance schedule, spare parts list, repair access and complete engineering handover.

No discipline may be excluded merely because the contractor intends to subcontract it. The prime remains accountable.

## 5. Safety gates — mandatory stop conditions

The current qualification baseline has a critical drive/stopping-distance FAIL. Stability is waiting for complete mass/CG data. Battery/BMS, electrical, electronics, AI, RF, sensors and durability have not completed qualification.

**The factory must stage the work as follows:**

### Gate A — design and evidence review (before fabrication)
- Confirm requirements, interfaces, CAD, materials, component candidates and BOM maturity.
- Submit risk assessment, hazard analysis, FMEA/FTA as appropriate, stop architecture and verification plan.
- Submit mass ledger, CG prediction, wheel loads, stability calculations and drive/brake calculations.
- Submit exact component datasheets, manufacturer part numbers, origin/manufacturing-site evidence and proposed substitutes.
- PUI89 written approval required before design freeze or procurement.

### Gate B — unpowered mechanical prototype
- Fabricate and assemble chassis/enclosure and mechanical parts.
- Verify dimensions, fit, clearances, fasteners, cable paths, service access, wheel geometry and mass.
- No battery energisation or powered mobility at this gate.
- Deliver measured mass and CG evidence; revise stability calculations.

### Gate C — electrical/battery pre-power review
- Submit approved schematics, wiring inspection, polarity/continuity, insulation/grounding and protection review.
- Verify battery chemistry, cell provenance, BMS, fuses, charger, thermal sensors, charge limits and safe isolation.
- PUI89 written gate acceptance required before first energisation.
- Any unknown or nonconforming electrical/battery item remains isolated.

### Gate D — restrained, supervised subsystem tests
- Test compute, sensor, communication, watchdog, fault handling and thermal behaviour without unrestricted movement.
- Validate emergency-stop circuit and stop-state behaviour independently of application software.
- Use a controlled test fixture, qualified personnel, physical restraints and approved procedure.

### Gate E — controlled mobility test (currently blocked)
- Do not perform until drive/stopping-distance failure is corrected and independently reviewed.
- Define test-cell controls, maximum speed, surface, mass, payload, obstacle, stopping-distance acceptance limits and independent emergency stop.
- Begin with restrained/low-energy tests; expand only after each recorded pass.
- No autonomous or unattended mobility.

### Gate F — integrated prototype verification and handover
- Run the agreed verification matrix, log all failures and corrective actions, rerun regressions.
- Handover complete source, CAD, drawings, BOM, firmware, configuration, calibration, test raw data, reports, service docs and open-item register.
- PUI89 signs acceptance only for the exact tested configuration and bounded intended use.

Passing one gate does not waive any later gate. A failed test cannot be removed from the record; it requires an NCR, root cause, corrective action and regression evidence.

## 6. Required engineering and manufacturing deliverables

| ID | Deliverable | Minimum acceptance content |
|---|---|---|
| D01 | Requirements & Technical Query register | Requirement ID, source, owner, answer, revision, disposition |
| D02 | System architecture & ICD | Mechanical/electrical/software/sensor/RF interfaces, pinouts, timing, power |
| D03 | Native CAD master | Full assembly, all components, fasteners, wiring envelopes, service clearances |
| D04 | Manufacturing drawing pack | Dimensioned 2D, GD&T/tolerances as justified, material/finish/process |
| D05 | STEP/PDF/DXF exports | Checked against native revision; no missing bodies or obsolete parts |
| D06 | Engineering calculations | Mass/CG, wheel loads, stability, structural, thermal, power and stopping |
| D07 | Controlled BOM | Exact manufacturer, MPN, qty, material, origin, site, ownership, rights, evidence, lifecycle |
| D08 | Electrical pack | Schematics, harness, connectors, fuse/protection, grounding, PCB files where applicable |
| D09 | Battery pack | Cell/pack datasheets, BMS, charger, safety and transport evidence |
| D10 | Firmware/software release | Source, build instructions, dependencies, versions, hashes, licences and SBOM |
| D11 | Sensor/RF pack | Datasheets, calibration, FOV, timing, antenna and coexistence reports |
| D12 | Assembly & QC | Work instructions, torque schedule, inspection points, serial/lot traceability |
| D13 | Verification pack | Approved test cases, calibrated equipment, raw data, expected/observed, pass/fail/blocked |
| D14 | Safety & risk pack | Hazard log, FMEA, safe states, E-stop, misuse, residual risks and restrictions |
| D15 | Service/handover pack | Maintenance, repair, spares, troubleshooting, training and final configuration |
| D16 | Final open-item register | All TBD, deviations, failed/blocked tests, owner, due gate and disposition |

## 7. BOM and China-free supply-chain rules

PUI89 requires zero China-origin components/materials/subassemblies/manufacturing inputs/equipment for this product and no China-based ownership/control, beneficial control, JV or strategic partner in the approved supply chain.

For every BOM line, provide:
- actual manufacturer and exact manufacturer part number;
- material grade and manufacturing process;
- country of origin of the item and actual manufacturing site;
- upstream sub-tier origin for critical materials/subassemblies;
- ownership/control screening evidence;
- datasheet, commercial-use rights/licence, lifecycle/obsolescence status;
- quantity, unit, unit mass, source evidence and SHA-256 where applicable;
- approved inspection method and criticality.

A distributor's shipping country is not proof of origin. A brand headquarters address is not proof of manufacturing location. **Unknown, mixed, unverifiable or China-origin status = HOLD / reject for this project.** No substitute, alternate factory, firmware/model, material or manufacturing process may be introduced without written PUI89 approval.

Current master BOM is a placeholder register, not a selected-component BOM. It has ten subsystem placeholder lines with TBD manufacturer/MPN/origin fields. The current CAD source-control audit records 28 part records but zero verified manufacturer parts and zero verified non-China-origin parts. The factory must close this gap with exact evidence; it must not populate invented part numbers.

## 8. Cost and quotation format

Quote one complete engineering prototype as a turnkey package. Break out:
- NRE / engineering hours by discipline;
- CAD/DFM and analysis;
- each component/subassembly with manufacturer, MPN, origin and quantity;
- fabrication, finishing and assembly;
- electrical/PCB/harness and firmware/software integration;
- test fixtures, calibrated equipment and verification;
- tooling (separate one-time and recurring);
- subcontractor scope and margin;
- freight, taxes and other exclusions;
- warranty, service, spares and repair;
- schedule, dependencies, payment milestones and quote validity.

Offer at least one cost-optimised build option and explain every trade-off. Prefer standard parts, modular subassemblies, common fasteners, low-volume processes and minimal custom tooling. Do not optimise cost by removing safety devices, reducing test coverage, using untraceable components or lowering the approved envelope/material/safety requirements.

No target price or delivery date is invented in this RFQ. The factory must state assumptions and identify long-lead items.

## 9. Prime contractor capability and governance

The bidder shall identify:
- legal entity, registered address, ownership and beneficial ownership;
- engineering/build facility locations and subcontractors;
- named project manager and accountable technical lead;
- mechanical, electrical, embedded/software, AI/sensor, quality and test personnel;
- relevant prototype examples and verifiable build/test evidence;
- quality system, calibration control, traceability and nonconformance process;
- insurance, confidentiality/IP terms, data handling and cybersecurity;
- willingness to comply with all origin/control restrictions.

A Ph.D. is not a mandatory qualification. Practical CAD, fabrication, wiring, integration, fault diagnosis and test competence are more important than academic title alone.

PUI89 retains design authority and approval of requirements, CAD freeze, BOM, substitutions, safety gates, test acceptance and release. Factory cannot self-approve deviations.

## 10. Contract milestones and acceptance

| Milestone | Required output | Acceptance authority |
|---|---|---|
| M0 — Kick-off | Team, plan, schedule, risks, Technical Queries | PUI89 |
| M1 — Design review | Architecture, CAD concept, calculations, preliminary BOM and origin evidence | PUI89 design review |
| M2 — Design freeze proposal | Full CAD/drawings, electrical/sensor ICD, BOM and risk controls | Written PUI89 design freeze |
| M3 — Mechanical build | One unpowered mechanical prototype, dimensional/mass/CG evidence | Mechanical inspection |
| M4 — Pre-power approval | Electrical/battery design review and inspection evidence | Written PUI89 gate approval |
| M5 — Controlled subsystem tests | E-stop, sensors, compute, thermal, communications and fault reports | Test review |
| M6 — Controlled mobility | Only after Q03 closure; stopping-distance and stability evidence | Written PUI89 safety approval |
| M7 — Final handover | Complete tested unit, source, CAD, BOM, raw evidence, service pack, open items | PUI89 configuration acceptance |

Payment milestones should be tied to accepted deliverables and documented gate outcomes, not calendar dates alone. Contract, IP ownership/licence, confidentiality, warranty and liability terms must be agreed before award.

## 11. Factory response checklist

Please return:
1. Acceptance or exception against each scope item.
2. Proposed system architecture and design options.
3. Technical Queries and missing inputs.
4. One-unit turnkey price with itemised cost breakdown.
5. Schedule with dependencies and long-lead items.
6. Exact proposed BOM candidates with full origin/control evidence.
7. CAD, analysis, electrical, firmware and test deliverable list.
8. Risk assessment and gate-by-gate verification plan.
9. Prime/subcontractor organisation and relevant build evidence.
10. Warranty, service, spares and final handover terms.

## 12. Document control and release statement

This RFQ is based on the existing PUI89 AI HOME factory handoff, factory engineering specification, CAD/BOM audit, capability audit and 12-domain qualification matrix. Those documents remain the detailed source records.

**Current release decision:**
- Feasibility/engineering RFQ: may be issued after PUI89 review.
- Design and cost proposal: may be prepared.
- Procurement and fabrication: only after written design/BOM approval.
- Battery energisation: HOLD pending Gate C.
- Powered mobility: HOLD pending closure of the critical stopping-distance failure and Gate E approval.
- Production release, commercial sale and safety certification: NOT AUTHORISED.

No factory has been selected or approved by this document. No external RFQ has been sent, no quote accepted and no purchase order placed.

---

## Thai executive instruction

PUI89 ต้องการผู้รับผิดชอบหลักเพียงรายเดียว (Prime Contractor) เพื่อออกแบบ วิศวกรรม จัดหา ผลิต ประกอบ รวมระบบ ทดสอบ และส่งมอบ AI HOME ต้นแบบจริงจำนวน 1 เครื่อง โดยผู้รับเหมาหลักสามารถจ้างช่วงได้ แต่ต้องรับผิดชอบผลลัพธ์ทั้งหมดต่อ PUI89

ให้เสนอราคาตามวิธีที่ประหยัดที่สุดโดยไม่ลดความปลอดภัย ไม่ลดคุณภาพ ไม่ใช้ชิ้นส่วนที่ตรวจสอบแหล่งกำเนิดไม่ได้ และไม่ใช้วัสดุ/ชิ้นส่วน/อุปกรณ์/ปัจจัยการผลิตจากจีน ข้อมูลที่ไม่ทราบหรือพิสูจน์ไม่ได้ให้ HOLD ห้ามเดาหรือเปลี่ยนชิ้นส่วนเอง

ขณะนี้เอกสารเป็น RFQ/Engineering Baseline เท่านั้น ระบบขับเคลื่อนและระยะหยุดยังมีประเด็น FAIL จึงห้ามทดสอบวิ่งแบบอิสระหรือไม่ควบคุม จนกว่าจะออกแบบแก้ไขและผ่านการอนุมัติด้านความปลอดภัยก่อน
