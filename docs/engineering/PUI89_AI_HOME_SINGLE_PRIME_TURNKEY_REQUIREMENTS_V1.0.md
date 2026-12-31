# PUI89 AI HOME — Single Prime Contractor / Turnkey Prototype Requirements

**Document ID:** P89-HOME-PRIME-REQ-001  
**Revision:** 1.0 | **Date:** 29 December 2026  
**Status:** INTERNAL ZERO-COST PREPARATION BASELINE — NOT FOR DISTRIBUTION / NOT AN RFQ  
**Authority:** PUI89 Founder / Design Authority

## 1. Binding execution decision

The active Phase 1 plan limits Prototype 1 to three functions: local home activity/appliance-state estimation; hazard indication and sensor-health/fault detection; local dashboard/alerts with offline operation and manual override. Prototype 1 is camera-independent by default; no camera or face recognition is required. Any later-added camera must have its own physical shutter and independent hardware capture inhibit.

PUI89 will pursue **one accountable manufacturing and physical-validation prime contractor** to build, integrate, inspect, test and hand over the approved AI HOME prototype as one integrated engagement. PUI89 + GPT retain product design authority and prepare the product design package before any factory release. The prime may subcontract specialist work, but remains fully accountable to PUI89 for every interface, subcontractor, supplier, schedule, quality record, safety case, origin declaration, test and final handover.

This supersedes recruiting separate individual technicians or contracting separate disciplines for the first prototype. Practical capability remains an evaluation criterion for the prime and its named team; it does not create separate PUI89 engagements.

**Internal preparation only.** This document does not authorise external contact, RFQ release, NDA/data-room access, disclosure of proprietary CAD, supplier onboarding, purchase, deposit, contract award, fabrication, assembly, energisation or movement testing. Each requires explicit Founder approval and applicable gate clearance.

## 2. Contract objective and integrated scope

Deliver one supervised, indoor AI HOME engineering prototype with evidence-backed design, integration, verification and handover. The prime's scope includes:
1. controlled source intake, revision/hash verification and missing-input report;
2. DFM/DFA review of PUI89-released native CAD, drawings, ICD and assembly definitions;
3. manufacturing-process planning, tooling/fixture proposals and capability disclosure;
4. supply-chain execution against the PUI89-approved BOM and Non-China evidence rules;
5. fabrication, assembly, wiring/PCBA integration and inspection within the approved scope;
6. named specialist/laboratory coordination for work not performed in-house;
7. controlled bench and supervised physical verification only after separate Founder authorization;
8. as-built BOM, serial/lot traceability, inspection records, test raw data, NCR/corrective action and retest;
9. maintenance, recovery, spares and service documentation;
10. complete handover of all editable as-built records, tooling data, test data and manufacturing documentation.

**PUI89 + GPT product-design deliverables before factory release:** requirements/ODD, product/system architecture, six ICDs, native FreeCAD master CAD, STEP/STL/DXF/PDF drawings, exploded assembly, editable BOM/MPN/COO evidence, electrical architecture/schematics/PCB source, wiring definitions, firmware/software source, safety/privacy/cybersecurity requirements, verification plan and acceptance criteria. The factory may review and propose changes but does not own or independently alter these product design sources.

The prime is the single point of responsibility. PUI89 may approve named critical subcontractors and supply-chain sources. The prime may not transfer accountability to a subcontractor.

## 3. Design authority and current product constraints

PUI89 retains requirements, design authority, approval rights, final acceptance authority and contractually defined IP rights. The contractor may not silently reinterpret or relax requirements.

Current targets (not manufacturing tolerances or released dimensions). Prototype 1 is limited to the three functions and zero-cost Phase 1 rules in `docs/engineering/AI_HOME_PHASE1_ZERO_COST_PREPARATION_AND_PROTOTYPE1_SCOPE_20261231.md`; no external contact or RFQ is authorized during Phase 1:
- target envelope: W 270 × D 320 × H 304 mm; target only, not validated/frozen or released for manufacture;
- complete mass target 4–6 kg including battery and all installed hardware;
- complete mass ceiling 10 kg;
- four-wheel indoor configuration;
- payload **TBD** pending structural, traction, braking and stability calculations;
- no face recognition, face identification, identity profiling or persistent cross-session identity;
- local safety/stop functions must not depend on cloud access or AI availability;
- AI HOME is not a replacement for certified smoke, fire, CO, gas, electrical or water-protection devices.

R05 reference geometry (260 × 315 × 334 mm, 28-part reference) is preliminary CAD/export evidence only, not a manufacturing release. The prime must audit native source CAD, assembly tree, interfaces, clearances, wiring, fasteners, mass properties, manufacturability and revision integrity. No component, supplier, model, sensor, motor, battery, compute board, material or process is pre-approved.

## 4. Mandatory Non-China ownership and supply-chain policy

The engagement is subject to PUI89's strict Non-China policy. The prime must demonstrate and contractually warrant that:
- the prime and each approved subcontractor have no prohibited China-based ownership, beneficial control, parent control, joint venture or strategic partnership;
- every component, material, subassembly, PCB, cell, sensor, motor, cable, fastener, tool, machine and production input is non-China-origin;
- actual manufacturing site and country of origin are evidenced, not inferred from seller, distributor or brand address;
- sub-tier suppliers and manufacturing processes are disclosed sufficiently for traceability;
- no China-origin model weights, cloud, compute, hardware, firmware platform or critical software dependency is introduced;
- no substitution, alternate source, factory transfer or sub-tier change occurs without prior written PUI89 approval.

Every BOM line must include stable item ID, manufacturer legal name, exact MPN/revision, description, datasheet, manufacturing site, COO, material/grade where applicable, supplier/sub-tier identity, ownership/control evidence, lifecycle status, quantity, lead-time evidence, rights evidence where relevant and dated supporting records. Unknown, incomplete, conflicting or unverifiable evidence = **HOLD — NOT VERIFIED**. A distributor declaration alone is insufficient when actual manufacturer/site cannot be established. Maintain lot/serial traceability and flow these controls down to subcontractors.

## 5. Mandatory deliverables and acceptance evidence

| ID | Deliverable | Minimum acceptance evidence |
|---|---|---|
| D-01 | Requirements / operating design domain | Approved baseline, use cases, exclusions, assumptions, traceability matrix |
| D-02 | System architecture / interfaces | Block diagrams, ICD, power/data/control boundaries, failure-state definitions |
| D-03 | Mechanical package | Editable native CAD, assembly tree, drawings, tolerances, materials, fasteners, mass/CoG and stability calculations |
| D-04 | Electrical / power package | Editable schematics, PCB files, harness drawings, pinouts, power budget, protection calculations, fusing and test points |
| D-05 | Battery / charging | Exact cell/pack/BMS/charger evidence, protection, thermal analysis, isolation and charging instructions |
| D-06 | Mobility | Exact wheel/motor/gearbox/driver evidence, load/torque/current/thermal calculations, speed limits and stopping strategy |
| D-07 | Embedded / safety software | Source, build instructions, versioned binaries, watchdog, E-stop interface, motor inhibit, fault states, logs and offline behaviour |
| D-08 | Sensors / AI | Exact models/datasheets/origin, calibration, health contract, local inference, limitations, abstention/unknown behaviour and privacy tests |
| D-09 | Complete traceable BOM | Manufacturer/MPN, quantity, material, COO/site, ownership/sub-tier evidence, lifecycle and approved source for every line |
| D-10 | Manufacturing / assembly | Process plan, work instructions, fixtures, torque schedule, inspection plan, traveller, NCR/TQ records |
| D-11 | Verification / validation | Requirement-to-test matrix, procedures, preconditions, calibrated instruments, thresholds, raw data, results and deviations |
| D-12 | Prototype / handover | As-built configuration, serial/lot records, editable sources, CAD exports, maintenance/recovery manual, spares and open issues |

PDF-only handover is not acceptable where an editable native source exists. Every deliverable identifies revision, author, date, status, dependencies and evidence location. Provide machine-readable BOM and requirements/test traceability exports.

## 6. Gate-based technical and commercial control

No milestone is accepted merely because a file or prototype was delivered. Each requires PUI89 review and written acceptance against agreed criteria.

- **G0 — Requirements baseline:** use case, operating environment, constraints, privacy and safety requirements approved.
- **G1 — Architecture/design review:** CAD, interfaces, mass/CoG, structural/stability, electrical/power and mobility calculations reviewed; risks dispositioned.
- **G2 — Supply-chain clearance:** complete proposed BOM and named suppliers/subcontractors pass Non-China origin, ownership/control, rights and traceability review.
- **G3 — Safety/build-readiness:** electrical/battery protection, E-stop, motor inhibit, firmware fault states, risk assessment, test methods and controlled build plan approved.
- **G4 — Explicit prototype build authorisation:** separate written Founder approval after G0–G3; only then may procurement/fabrication/assembly proceed within approved scope and budget.
- **G5 — EVT verification/acceptance:** agreed bench, controlled mobility, privacy, reliability and recovery tests completed with raw evidence; failures corrected and retested.
- **G6 — Engineering handover/next-stage decision:** as-built package, traceability, maintenance, open risks and lessons learned accepted. EVT acceptance is not production release or regulatory certification.

Proposal should use milestones with defined deliverables, objective acceptance criteria, review periods, correction/retest obligations, payment holdbacks for unaccepted milestones, change control, exit assistance, IP/source-file rights, confidentiality, data security, warranty and liability allocation. This internal baseline authorises no payment, deposit or contract award.

## 7. Safety, cybersecurity, privacy and test restrictions

Perform documented hazard analysis and cybersecurity/privacy threat review. At minimum cover:
- battery short circuit, overcurrent, over/undervoltage, charging faults and thermal runaway;
- motor stall, unexpected motion, loss of control, communications loss and controller reset;
- E-stop accessibility, independent motor inhibit, watchdog and safe-state behaviour;
- tip-over, wheel entrapment, pinch/shear points, collision, edge/stair fall and manual recovery;
- sensor failure, stale data, drift, occlusion, contradictory signals and false confidence;
- camera/audio activation, physical privacy disable, access control, local storage, retention and deletion;
- malicious updates, credentials, network exposure, remote commands and software supply-chain risk.

AI must not override E-stop, hardware inhibit, speed limits or deterministic protective controls. Missing, stale or contradictory evidence leads to defined safe/unknown state, not fabricated confidence. No hazardous testing in an occupied home. No life-safety reliance or certification claim. Test procedures and thresholds must be approved before execution. Hardware energisation and movement tests require applicable gate and explicit authorisation.

## 8. Prime-contractor qualification

Evaluate one integrated manufacturing/physical-validation prime, not disconnected discipline quotations. Require evidence of end-to-end prototype build delivery; native CAD intake and DFM/DFA (not ownership of PUI89's master design); mechanical fabrication; electrical/PCBA/harness integration; battery and embedded-safety build competence; robotics/mechatronics integration; quality, test and configuration management; Non-China ownership/supply-chain traceability; cost transparency, serviceability and complete editable handover. PUI89 + GPT retain product architecture and design authority.

Require named project lead and accountable technical leads, organisation chart, legal entity/worksite evidence, completed-project evidence, capability/equipment list, named subcontractors, quality/test samples, safety competence, references where available and a redacted handover sample. Degrees are not substitutes for demonstrated capability.

Hard disqualifiers: refusal to disclose actual manufacturing sites/sub-tier sources; unapproved substitution; unverifiable ownership/origin; refusal to hand over agreed editable deliverables; falsified evidence; unsafe work; or refusal to accept single-point accountability.

## 9. Change, evidence and records

Changes to requirements, geometry, materials, parts, suppliers, manufacturing sites, subcontractors, firmware, models, data, tests or thresholds require controlled change request with reason, affected IDs, risk and origin/rights impact, verification required, approver and revision. Maintain live issue, risk, assumption, decision, technical-query, nonconformance and verification registers. Never delete failed test results or replace them with a later pass without preserving the original and corrective-action link.

## 10. Current status and next internal actions

- Single-prime/turnkey model: **DECIDED**.
- Prime identity and qualification: **OPEN — NOT SELECTED**.
- Requirements/design baseline: **IN PROGRESS — NOT FROZEN**.
- CAD/manufacturing release: **HOLD**.
- Complete Non-China BOM and supplier clearance: **HOLD — NOT VERIFIED**.
- G0–G3: **NOT APPROVED**.
- External outreach/RFQ, procurement, fabrication, assembly and energisation: **NOT AUTHORISED**.
- Physical prototype: **NOT BUILT / NOT VERIFIED**.

Next internal actions: reconcile legacy team-recruitment documents to this decision; freeze requirements and CAD revision; complete per-line BOM and ownership/origin evidence; complete safety and verification plans; prepare—but do not send—an integrated prime-contractor RFQ package.

**Thai summary:** AI HOME จะใช้ผู้รับเหมาหลักรายเดียวแบบ Turnkey รับผิดชอบตั้งแต่ requirements, CAD, กลไก/ไฟฟ้า, sourcing, fabrication, assembly, software/AI, testing จนถึง handover แม้มีผู้รับเหมาช่วงก็ยังต้องรับผิดชอบทั้งหมด เอกสารนี้เป็น baseline ภายใน ยังไม่อนุญาตให้ติดต่อโรงงาน ส่ง RFQ เปิดเผย CAD สั่งซื้อ ผลิต ประกอบ หรือจ่ายไฟ จนกว่าจะได้รับอนุมัติและผ่าน Gate ที่เกี่ยวข้อง
