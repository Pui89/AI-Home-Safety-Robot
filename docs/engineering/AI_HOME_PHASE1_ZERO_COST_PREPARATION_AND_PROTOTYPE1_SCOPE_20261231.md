# AI HOME — Phase 1 Zero-Cost Preparation & Prototype 1 Scope

**Document ID:** PUI89-AIH-PH1-001 | **Revision:** 1.0 | **Date:** 31 December 2026  
**Authority:** PUI89 Founder / Product Design Authority  
**Status:** ACTIVE INTERNAL PREPARATION — ZERO COST / NO EXTERNAL CONTACT  
**Decision:** NO PURCHASE / NO CONTRACT / NO CAD DISCLOSURE / NO PROTOTYPE BUILD / NO EVT

## 1. Binding Phase 1 boundary

Phase 1 is internal preparation only. It must incur **zero new cost and zero external commitments**.

Prohibited during Phase 1:
- Contacting factories, suppliers, distributors, engineering-service providers or laboratories, including capability, information, price or quotation enquiries.
- Factory/supplier payments, deposits, purchase orders, component/parts orders or purchases.
- Paid factory design, paid engineering services, consulting, testing, tooling, fabrication or assembly.
- Contracts, supplier onboarding, account registrations or purchase commitments.
- Sending or uploading confidential/proprietary CAD, drawings, BOMs, source code, circuit designs, product-security details or resident data to any external party.
- Prototype fabrication, physical assembly, battery-pack assembly, charging, energising, powered movement or EVT.
- Pre-order/payment collection, fundraising commitments, customer deposits or revenue claims.

A public supplier website, draft RFQ, factory shortlist or successful software/CAD-reference CI run does not create an exception. A later phase change requires explicit written Founder approval.

## 2. Prototype 1 — maximize planned functionality; defer no more than three functions

P1-F01 to P1-F03 below are three high-level capability groups, not a three-function cap. Prototype 1 must implement as many already-planned, technically achievable product functions as practicable. Before P1 design freeze, create a complete function-level register, map every planned function to requirements, interfaces and objective evidence, and prioritize implementation. If any planned functions cannot be completed in Prototype 1, the total number formally deferred must be no more than three. Each deferral requires a documented technical reason, safety/privacy impact, dependency, mitigation or workaround, and planned disposition for Founder review. Do not reduce material, electrical, battery, mechanical or safety quality to fit the scope. Do not add unapproved scope merely to inflate the function count.

### P1-F01 — Local home activity and appliance-state estimation
- Use a minimum justified set of local, camera-independent, low-voltage/SELV sensing inputs.
- Candidate inputs may include motion, door/contact, temperature, humidity, water-leak/moisture and non-invasive appliance-state indicators, only where exact sensor capability and electrical isolation are evidenced.
- Report observed state with sensor ID, timestamp, units, quality and provenance.
- Do not switch mains appliances, breakers, valves, locks or certified alarms.

### P1-F02 — Hazard indication and sensor-health/fault detection
- Identify configured environmental anomalies such as water-leak indications and temperature/humidity deviations only within verified sensor capability.
- Detect and explicitly report sensor disconnection, stale data, invalid values, drift, contradictory readings and controller/network faults.
- Keep hazard indications separate from sensor faults; a failed sensor must never be presented as a normal or safe reading.
- AI HOME remains an awareness layer, not a certified smoke/fire/CO/gas alarm or replacement for certified household protection.

### P1-F03 — Local dashboard, alerts, offline operation and manual override
- Show current state, source/sensor, timestamp, data quality, uncertainty, sensor health and event history locally.
- Continue essential local sensing, status and alerts during internet/cloud loss; clearly indicate unavailable remote notification.
- Provide human acknowledgement/dismissal and manual safe-stop/power-isolation controls as appropriate to approved hardware.
- AI/model output must not directly control an actuator or override deterministic safety functions.

**Function-count rule:** F01-F03 are top-level capability groups; each may contain multiple separately testable functions. The controlled working master inventory is `engineering/prototype-1/AI_HOME_PROTOTYPE_1_MASTER_FUNCTION_REGISTER_V1.0.md` (MFR-001–MFR-095), with the supporting system gap and traceability audit at `engineering/prototype-1/AI_HOME_PROTOTYPE_1_GAP_AUDIT_AND_TRACEABILITY_MATRIX_V1.0.md`. The 31-row `AI_HOME_P1_FUNCTION_COVERAGE_REGISTER.csv` is a narrower F01-F03 subregister and is not a replacement for the 95-function master register. The maximum of three applies only to functions formally deferred from Prototype 1, not to the number of functions implemented. No function may be marked implemented without objective evidence. Safety, privacy, offline/fault-reporting and manual safe-stop boundaries remain mandatory; any camera-specific shutter and hardware capture-inhibit requirements apply if a camera is introduced.

**Platform prerequisites, not additional product functions:** the four-wheel indoor robot architecture, supervised low-speed movement only after a separate hazard review, independent physical emergency stop, safe-stop/braking strategy, stability, obstacle/drop-off protection and service access.

**Camera policy:** Prototype 1 does not require a camera or face recognition. If any camera is later added, every camera must have its own manually operated opaque physical lens shutter and independent hardware capture-inhibit path. This is mandatory and cannot be replaced by software-only disable.

## 3. Acceptance criteria to lock before any external work

| ID | Requirement | Pass evidence |
|---|---|---|
| P1-AT-01 | Sensor identity and observation provenance | Every observation contains sensor ID, timestamp, units, zone, quality and provenance. |
| P1-AT-02 | Missing/stale/disconnected/invalid input | System reports UNKNOWN/UNAVAILABLE/FAULT; never silently substitutes NORMAL/SAFE. |
| P1-AT-03 | Drift and conflicting inputs | Fault/uncertainty is exposed; hazard and sensor-fault states remain separately identifiable. |
| P1-AT-04 | Concurrent home states | Simultaneous valid sensor states are represented without overwriting or losing events. |
| P1-AT-05 | Local dashboard and alerts | Current state, event history, source and uncertainty are visible locally. |
| P1-AT-06 | Offline behaviour | Loss of internet/cloud does not disable local sensing, local status or essential local alerting. |
| P1-AT-07 | Power/controller recovery | After interruption, system restarts into a known safe state; no silent capture, actuation or false normal state. |
| P1-AT-08 | Manual override and safety boundary | Human control remains available; no AI-to-actuator path and no direct mains switching. |
| P1-AT-09 | Mobility platform safety | Only after separately approved bench procedure: E-stop, motor inhibit, braking/stopping, obstacle/drop-off response and supervised low-speed test records. |
| P1-AT-10 | Privacy | No camera is required for P1; if any camera is installed, camera-specific physical shutter and hardware capture-inhibit tests are mandatory. |

Numeric latency, accuracy, false-alarm, runtime, power and stopping thresholds remain TBD until exact hardware and operating domain are controlled. Do not invent thresholds or claim PASS before repeatable testing.

## 4. Zero-cost internal work sequence — parallel only where inputs are independent

1. Review the complete MFR-001–MFR-095 master register and its gap/traceability audit; reconcile every row against `engineering/one-person-build/AI_HOME_P1_FUNCTION_COVERAGE_REGISTER.csv` under P1-F01 to P1-F03; map every planned function to acceptance criteria and objective evidence; identify no more than three justified deferrals (zero preferred).
2. Audit existing CAD/assembly sources, revision consistency, native file presence, dimensions, mass/CoG, clearances, fasteners, mounts, circuit/PCB fit, cable routing and service access.
3. Audit every candidate BOM line for exact manufacturer, MPN, datasheet, actual manufacturing site, COO, ownership/control, sub-tier provenance, dimensions, mass, power, thermal and lifecycle evidence. ZCOR-6: China-origin/control is rejected; unknown or unverifiable evidence = HOLD.
4. Verify circuit/PCB, sensor, motor, battery and mounting compatibility using only verified source data. Do not fabricate missing dimensions or assume generic footprints.
5. Prepare PUI89-owned and portable native source files, drawings, editable BOM, interface definitions, test plans, evidence hashes and change records. Missing files remain missing/HOLD.
6. Prepare internal factory DFM/DFA questions, capability matrix and specialist test scope. These remain internal and are not sent during Phase 1.
7. Produce an itemized cost/risk model from verifiable public information only. No price ceiling is currently approved. A 20–30% rework reserve is planning-only and is not spending authority.
8. Issue a written Go / HOLD / STOP recommendation with exact evidence and unresolved gaps.

## 5. CAD, BOM and design-authority rules

- PUI89 + GPT retain product requirements, system architecture, design decisions, native master CAD, drawings, BOM/MPN/COO screening, electrical architecture/schematics/PCB source, firmware/software source, test plans and acceptance criteria.
- All source and editable deliverables must remain PUI89-owned or contractually transferable with full export rights before any later engagement.
- A future prime contractor may perform DFM/DFA, fabrication planning, manufacturing, assembly, inspection, as-built documentation and supervised physical validation. It may recommend changes but may not silently alter or substitute product design.
- Every product change requires a controlled change request and written PUI89 approval.
- No PDF-only handover where editable native source exists.
- A successful unit test, static reference geometry report or artifact inventory does not prove a production-ready design.

## 6. Phase 1 exit gate

Phase 1 may be recommended for a later phase-change decision only when:
- The MFR-001–MFR-095 master register and system gap/traceability audit have been reviewed against all planned Prototype 1 capabilities; the F01-F03 CSV subregister is reconciled; every function maps to measurable acceptance criteria and verification evidence; and no more than three functions are formally deferred with documented reasons and Founder approval.
- Existing CAD/assembly and electrical/circuit/mount compatibility are audited with source hashes and explicit gaps.
- Exact candidate BOM evidence is complete enough to support engineering decisions; unresolved origin/control remains HOLD and no part is approved.
- PUI89-owned portable deliverables and factory capability/test questions are internally prepared.
- Cost/risk analysis is complete with no spending or commitment.
- A written Go / HOLD / STOP report is presented to the Founder.

**Phase 1 completion does not authorize external contact, RFQ, NDA, CAD disclosure, procurement, paid work, fabrication, assembly, charging, energising, powered movement or EVT.** Each requires a separate explicit Founder-approved phase change and relevant engineering gates.

## 7. Current status

- P1 function policy: **FOUNDER-DIRECTED — maximize implementation of planned functions; no more than three may be deferred. Detailed function-level inventory and feasibility evidence remain OPEN.**
- CAD/native assembly: **HOLD / NOT PRESENT in current repository snapshot**.
- Circuit/mount compatibility: **NOT VERIFIED**.
- Exact BOM/MPN/COO/ownership: **HOLD / NOT VERIFIED**.
- Factory shortlist: **DESK RESEARCH ONLY — NO CONTACT**.
- Cost ceiling: **NOT SET / NO SPENDING AUTHORITY**.
- Prototype build / EVT: **NOT AUTHORIZED**.
