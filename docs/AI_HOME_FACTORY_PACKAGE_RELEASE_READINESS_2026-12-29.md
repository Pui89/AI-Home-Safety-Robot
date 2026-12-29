# AI HOME — First Prototype Factory Package Release Readiness
**Revision:** Internal preparation index, 2026-12-29  
**Status:** <strong>INTERNAL ONLY — NOT FOR EXTERNAL RELEASE — NOT AN RFQ — NOT BUILD AUTHORISATION</strong>

## 1. Purpose and sourcing decision

Prepare one controlled, complete engineering package for a **single accountable prime contractor** to develop and deliver the first integrated AI HOME prototype. The prime may use named subcontractors, but remains accountable for every interface, supplier, fabrication step, assembly, integration, verification record and final handover.

The procurement model is not a collection of separate discipline contractors. It is one turnkey engagement with objective milestone acceptance, change control, payment holdbacks for unaccepted work, editable-source handover and explicit Founder approval at each release gate.

This document is an internal release-readiness index. It does not authorise factory contact, NDA/data-room access, RFQ release, disclosure of proprietary CAD, supplier onboarding, quotation solicitation, procurement, deposit, contract award, fabrication, assembly, battery energisation or movement testing.

## 2. Current source-of-truth documents

Use the following current-main documents as the authority. Do not revive stale branch-only packages or create a duplicate RFQ.

1. [Single Prime Contractor / Turnkey Prototype Requirements v1.0](engineering/PUI89_AI_HOME_SINGLE_PRIME_TURNKEY_REQUIREMENTS_V1.0.md) — accountable prime scope, D-01 to D-12 deliverables, no-China supply-chain evidence, G1–G5 gates and explicit external-release restrictions.
2. [AI HOME Pre-EVT Integrated Engineering Gate Review — 2026-12-29](AI_HOME_PRE_EVT_INTEGRATED_ENGINEERING_GATE_REVIEW_2026-12-29.md) — current release decision and open blockers.
3. [Unified Engineering, CAD & Signal Integration v1.0](AI_HOME_UNIFIED_ENGINEERING_CAD_SIGNAL_INTEGRATION_V1.0.md) — target architecture and interface intent; not proof of implementation.
4. [R05 CAD Source-Control & 28-Part Audit v1.0](AI_HOME_R05_CAD_SOURCE_CONTROL_AND_28_PART_AUDIT_V1.0.md) — native-source intake and part-count limitations.
5. [CAD Input Closure Register](../cad/ai_home_v0_2/CAD_INPUT_CLOSURE_REGISTER.csv) — critical design inputs and HOLD state.
6. [Master BOM](../engineering/one-person-build/MASTER_BOM.csv) — subsystem placeholders requiring exact, evidence-backed parts and origin records.
7. [Shared AI Core portfolio test audit](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/feat/gpt-six-product-test-audit-20261229/reports/PUI89_GPT_TEST_EXECUTION_AND_EVALUATION_REPORT_2026-12-29.md) — partial isolated test reproductions only; not a product release or safety approval.

## 3. Founder-approved product baseline to carry into contractor engineering

- Indoor, supervised, four-wheel mobile home-safety robot; no face identification.
- Target envelope: width 25–28 cm, depth 30–33 cm, height 30–35 cm. The current nominal height reference is 304 mm.
- Complete mass target: 4–6 kg including battery and installed hardware; absolute design ceiling 10 kg. Payload remains TBD until structural, traction, braking, stability and mass budgets close.
- 150 m² per accessible indoor floor is a planning target only; each floor is calculated independently using ceiling(area ÷ 150). Physical 50/100/150 m² coverage trials remain NOT RUN.
- Physical privacy controls are mandatory: manual physical camera cover/shutter and hardware microphone disconnect where a microphone is installed. No face ID.
- Safety controls must remain independent of AI: emergency stop, motor inhibit, protective battery/electrical controls, deterministic fault handling and human authority.
- Strict Non-China supply chain: no China-origin parts, materials, subassemblies, manufacturing inputs, hardware, sensors, compute, software/model weights, cloud/AI service dependencies or prohibited China-controlled suppliers/partners. Every BOM line needs evidence of origin, manufacturing site and ownership/control. Unknown = HOLD.
- Design-to-cost means standard components, modular interfaces, minimal custom tooling and efficient fabrication—not reducing safety, reliability, traceability or required performance.

## 4. Factory package contents required before external issue

The package is not complete until every item below has an approved revision and evidence owner.

### A. Requirements and acceptance
- Frozen product requirements and operating design domain.
- Requirement-to-design-to-test-to-acceptance traceability matrix.
- Explicit exclusions, assumptions, interfaces, hazards and unresolved decisions.
- Objective acceptance thresholds, measurement methods, test preconditions and required raw evidence.

### B. Mechanical and manufacturing definition
- Native editable master CAD assembly and every linked part, with revision manifest and SHA-256 hashes.
- Neutral STEP exports, 2D manufacturing drawings, datums, dimensions, tolerances, fits, GD&T where applicable and material/finish specifications.
- Assembly tree, fasteners, wheel/motor mounts, guards, cable routing, service access, docking/charging interfaces and repair/replacement procedures.
- Verified mass properties, centre of gravity, stability, load cases, structural calculations and interference/clearance checks.
- DFM/DFA, fabrication process, fixtures, work instructions, assembly traveller and inspection plan.

### C. Electrical, power and battery
- System block diagram, electrical architecture, schematics, PCB files, harness drawings, connector pinouts, wire gauge, protection coordination and grounding/isolation details.
- Exact battery cell/pack, BMS, charger, fuses, contactors/protection, temperature sensing and fault response.
- Power/energy budget, current peaks, thermal analysis, charge/discharge limits, short-circuit/overcurrent/overvoltage/undervoltage protection and safe shutdown.
- No energisation until electrical and battery safety reviews and the applicable build gate are approved.

### D. Compute, sensors, firmware and AI
- Exact controller/compute and sensor part numbers, datasheets, interface/driver versions, power/thermal requirements and provenance.
- Sensor placement, field of view, blind spots, calibration, synchronisation, quality/freshness handling and degraded-mode behavior.
- Firmware/software source, reproducible build instructions, configuration, ROS 2 interfaces, logs, cybersecurity controls and recovery behavior.
- AI outputs remain advisory. They cannot override emergency stop, motor inhibit, certified alarms or deterministic protective controls.

### E. Safety, privacy and verification
- Hazard analysis, FMEA/FTA as appropriate, risk controls, safety requirements and residual-risk acceptance.
- E-stop, motor inhibit, braking/stopping, collision/obstacle handling, tip/stability, battery/electrical, thermal, charging and fault-injection test plans.
- Physical camera privacy cover, microphone hardware disconnect, data minimisation, local-first handling and access controls.
- Bench, software simulation, controlled mobility and HIL plans clearly separated; calibrated instruments, objective limits, raw data, deviations, corrective actions and retests.
- No hazardous testing in an occupied home; no life-safety reliance or certification claim without evidence.

### F. Supply chain and quality
- Complete line-level BOM with stable item ID, exact manufacturer legal name, MPN/revision, description, datasheet, manufacturing site, COO, material/grade, supplier and sub-tier identity, ownership/control evidence, lifecycle, quantity, price/date, lead time and traceability records.
- Named subcontractors and factories; origin and ownership evidence for every critical input.
- Approved incoming inspection, supplier quality, lot/serial traceability, nonconformance, technical-query, change-control and configuration-management processes.
- No substitution, factory transfer, material change or sub-tier change without prior written PUI89 approval.

### G. Commercial and handover
- One integrated, itemised quotation with labour, engineering, parts, tooling, fabrication, assembly, testing, contingency and taxes/shipping separated.
- Milestones tied to deliverables and objective acceptance; payment holdbacks for unaccepted work; correction/retest obligations.
- IP/source-file ownership, confidentiality, data security, warranty, liability allocation, spares, maintenance, exit assistance and subcontractor flow-down.
- Editable native CAD, STEP, drawings, machine-readable BOM, source code, firmware, test scripts, raw test data, as-built configuration, serial/lot records, maintenance/recovery manuals and open-issue register.

## 5. Current blockers — no build release

The current pre-EVT review records the following:

| Workstream | Current evidence | Release status |
|---|---|---|
| EVT / physical prototype | No integrated physical prototype; EVT not started | HOLD |
| Native mechanical CAD | Native master assembly and linked parts unavailable in inspected current-main tree | SOURCE CLOSURE HOLD |
| Critical CAD inputs | 13 critical input rows in the CAD input closure register | ALL HOLD |
| BOM / procurement | 10 subsystem placeholders; no exact verified MPN/manufacturer/origin evidence | ALL HOLD |
| Envelope | Rev X2 STL 270 × 320 × 262 mm; 42 mm below nominal 304 mm height | OPEN / HOLD |
| Mobility / stopping | Architecture only; exact motors, gearboxes, wheels, brake/stop method, torque/current/thermal calculations and tests missing | HOLD |
| Battery / power / charging | Pack/cell/BMS/charger, protection, wiring, thermal and energy budget not closed | HOLD |
| Compute / electronics / PCB | Exact compute, schematics, PCB, drivers, interfaces, thermal and EMC plan missing | HOLD |
| Software / ROS 2 | Partial; no end-to-end integrated hardware evidence | HOLD |
| Area capacity | 50/100/150 m² trials not run | PLANNING ONLY |
| Manufacturing release | BOM, drawings, suppliers, inspection plans and approvals incomplete | HOLD |

The prior qualification matrix also marked drive/stopping-distance closure as a critical failure. The current-main pre-EVT review still records mobility/stopping as architecture-only; no closure evidence is accepted here.

## 6. Release gates

- **G0 — Requirements freeze:** approved PRS, ODD, exclusions, assumptions, requirement IDs and acceptance criteria.
- **G1 — Architecture/design review:** native CAD, interfaces, mass/CoG, structural/stability, power/electrical, mobility/stopping, thermal and risk calculations reviewed.
- **G2 — Supply-chain clearance:** complete BOM, exact parts, manufacturing sites, Non-China origin, ownership/control, rights and traceability verified.
- **G3 — Safety/build readiness:** battery/electrical protection, E-stop, motor inhibit, privacy hardware, software fault states, risk assessment, test procedures and controlled build plan approved.
- **G4 — Explicit prototype build authorisation:** separate written Founder approval after G0–G3. Only then may approved procurement, fabrication and assembly begin.
- **G5 — EVT verification and acceptance:** controlled prototype tests completed with raw evidence, deviations closed, corrective actions retested and handover accepted.

No file delivery, quotation, meeting, prototype or verbal assurance substitutes for a passed gate and written acceptance.

## 7. Current decision and next internal work

**Remain at PRE-EVT. Do not send this package to a factory yet.**

Next internal work, in order:
1. Recover and hash the native CAD master assembly and linked parts; establish one controlled geometry source.
2. Close all 13 critical CAD input rows and reconcile the exported STL, target envelope and assembly.
3. Replace the 10 BOM placeholders with exact candidate parts and complete Non-China origin/ownership evidence.
4. Close mechanical mass/CoG/stability, drive/braking/stopping, electrical/power, battery/BMS/charger, compute/PCB and sensor interfaces.
5. Complete safety risk controls and requirement-to-test acceptance traceability.
6. Prepare the costed, milestone-based turnkey contract and factory-ready drawing/BOM/test package.
7. Obtain explicit Founder release approval before any external contact or build activity.

**Release statement:** This document is a preparation and gap-control index only. It is not a quotation request, manufacturing specification, purchase order, contract, build instruction, certification or statement of physical readiness.

## 8. Integrated handoff package and automated structure gate — 2026-12-29

A companion internal handoff package has now been drafted, with controlled machine-readable registers:
- [Integrated first prototype factory handoff package Rev A](factory/AI_HOME_FACTORY_HANDOFF_PACKAGE_REV_A.md)
- [32-requirement traceability register](factory/AI_HOME_REQUIREMENT_TO_TEST_TRACEABILITY_REV_A.csv)
- [58-procedure DVP&R](factory/AI_HOME_DESIGN_VERIFICATION_PLAN_DVP_R_REV_A.csv)
- [33-item technical query register](factory/AI_HOME_TECHNICAL_QUERY_REGISTER_REV_A.csv)
- [Factory document manifest](factory/AI_HOME_FACTORY_DOCUMENT_MANIFEST_REV_A.csv)
- [Structural package validator](../tools/validate_ai_home_factory_package.py)
- [Validator regression tests](../tests/test_ai_home_factory_package.py)
- [Factory package structural audit report](factory/AI_HOME_FACTORY_PACKAGE_STRUCTURAL_AUDIT_2026-12-29.md) — initial GPT-side structural checks 5/5; later GitHub Actions AI HOME unit-test, security and repository quality workflows passed.

The registers were read back from the feature branch and structurally checked in a GPT-side JavaScript audit: 32 unique requirement IDs; all linked test IDs resolve to the 58-test DVP&R; 33 TQs; 13 CAD inputs; 10 BOM placeholders; 10 assembly placeholders; all requirements/tests remain NOT_RUN and source CAD/BOM blockers remain HOLD. This is a content/structure audit, not execution of the committed Python validator or its unittest file.

**Current disposition remains NOT READY FOR EVT BUILD / NOT FOR MANUFACTURE / NOT FOR EXTERNAL RELEASE.** The package is complete as a controlled draft and gap register, not as a technically closed factory build pack. No actual supplier/MPN/COO/ownership evidence, released manufacturing CAD, approved assembly, power/electrical design, drive/stopping calculation, physical safety test or prototype is available in the inspected repository snapshot. Founder approval and G0–G3 closure remain prerequisites; G4 requires separate written build authorisation.


## 9. Documentation completion and controlled index — 2026-12-29

GPT has completed the documentation and control artifacts that can be authored from currently available evidence. The canonical index is [AI HOME Documentation Completion & Controlled Document Register](AI_HOME_DOCUMENTATION_COMPLETION_AND_CONTROL_REGISTER_2026-12-29.md). It identifies authoritative source documents, machine-readable registers, revision/status boundaries and evidence-dependent work that cannot truthfully be marked closed.

Additional controlled artifacts now indexed:
- [Founder cost-minimisation and pre-factory strategy](AI_HOME_FOUNDER_COST_MINIMISATION_PRE_FACTORY_2026-12-29.md).
- [GPT pre-factory execution backlog](AI_HOME_GPT_PRE_FACTORY_EXECUTION_BACKLOG_2026-12-29.md).
- [Non-China supplier evidence and prototype cost controls](AI_HOME_NON_CHINA_SUPPLIER_EVIDENCE_AND_PROTOTYPE_COST_CONTROL_2026-12-29.md).
- [30-row engineering calculation input register](../engineering/one-person-build/AI_HOME_ENGINEERING_CALCULATION_INPUT_REGISTER.csv).
- [Updated 27-entry controlled factory document manifest](factory/AI_HOME_FACTORY_DOCUMENT_MANIFEST_REV_A.csv).

The manifest is now the controlled index of 27 package artifacts. GitHub Actions for implementation commit `170691d6007adf7437b46dcdd42668cf80cecea1` completed successfully for the AI HOME Full Unit Test Suite, PUI89 Security Audit and PUI89 Automated Repository Quality Gate. These results are software/repository checks only.

**Documentation status:** COMPLETE for the currently defined internal Pre-EVT package.  
**Engineering status:** HOLD. The CAD, BOM, calculation inputs, assembly, electrical, mobility, battery, privacy, safety, supplier-origin and physical-validation blockers remain open.  
**External status:** NOT AUTHORISED. This index is not permission to contact a factory, issue an RFQ, disclose CAD, procure, fabricate, assemble or energise.
