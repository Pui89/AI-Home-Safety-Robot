# AI HOME — 12-Domain Qualification & Release Gate Matrix V1.0

**Baseline date:** 29 December 2026  
**Status:** ENGINEERING QUALIFICATION INCOMPLETE — HARDWARE RELEASE HOLD  
**Purpose:** translate the current 12-domain status into evidence-controlled release gates. Statuses below are the supplied project baseline, not new test results.

## 1. Current 12-domain status

| ID | Domain | Baseline status | Minimum evidence required to close | Release gate |
|---|---|---|---|---|
| AIH-Q-01 | Mechanical strength | NOT TESTED | Controlled CAD/drawings, material and joint specifications, load cases, structural calculations, physical proof/load tests, inspection records | EVT build and safety review |
| AIH-Q-02 | Stability / centre of gravity | WAITING FOR DATA | Complete mass ledger, battery/component positions, measured CG in X/Y/Z, static tipping and dynamic stability tests at defined payload/slope/speed | Before powered mobility tests |
| AIH-Q-03 | Drive system / collision distance | FAIL | Root-cause analysis, motor/gear/wheel data, speed limits, stopping-distance model, independent braking/stop design, repeatable measured stopping-distance and obstacle tests | Critical blocker; no mobile EVT acceptance |
| AIH-Q-04 | Battery / BMS | NOT TESTED | Cell and pack provenance, chemistry, datasheets, BMS limits/protection, fuse, wiring, charge/discharge/thermal/abuse test evidence and transport documentation | Before battery-powered prototype qualification |
| AIH-Q-05 | Electrical safety | NOT TESTED | Schematics, voltage/current limits, insulation/creepage/clearance, grounding, overcurrent/short protection, ESD/EMC plan and applicable test reports | Before powered prototype acceptance |
| AIH-Q-06 | Electronics | NOT TESTED | Approved schematic/PCB, component datasheets and COO, power integrity, thermal, signal integrity, firmware revision, fault-injection and environmental tests | EVT electronics gate |
| AIH-Q-07 | AI | NOT TESTED | Frozen model/code/data hashes, licence and origin evidence, task-specific dataset/Auto-GT, leakage controls, independent metrics, robustness/OOD, latency/resource and privacy tests | AI performance and safety review |
| AIH-Q-08 | Wi-Fi / RF | NOT TESTED | Radio module and antenna identity/origin, frequency/power/antenna design, coexistence, range/throughput/roaming/packet-loss/security tests and market-specific radio compliance evidence | RF qualification and market gate |
| AIH-Q-09 | Sensors | NOT TESTED | Exact part numbers/datasheets, provenance, calibrated extrinsics/intrinsics, timestamp and sync, FOV/range/occlusion/blind zones, fault detection, HIL and physical sweep reports | Perception and safety integration gate |
| AIH-Q-10 | Durability | NOT TESTED | Defined duty cycle and lifetime profile, cycle/endurance, vibration/shock, thermal, ingress/dust/spill/cleaning, connector/cable fatigue and maintenance results | DVT gate |
| AIH-Q-11 | Manufacturing / QC | WAITING FOR DATA | Single accountable prime contractor, controlled drawings/BOM, process flow, inspection plan, traceability, calibration, acceptance criteria, nonconformance and rework records | Factory process and handover gate |
| AIH-Q-12 | Regulations | PENDING ASSESSMENT | Target-market applicability matrix, product classification, risk assessment, technical file, test reports, radio/battery/EMC/safety/cybersecurity evidence, labels/instructions and required declarations | Market-placement gate |

## 2. Stop-ship / stop-test rules

1. AIH-Q-03 remains FAIL: do not conduct unsupervised or unrestricted powered mobility tests. Any controlled motion test requires a documented test cell, physical restraints or equivalent risk controls, independent emergency stop, qualified personnel and approved test procedure.
2. AIH-Q-02 remains WAITING FOR DATA: do not approve speed, slope, threshold, payload or stability envelope.
3. Battery, electrical and electronics domains remain NOT TESTED: do not energize a complete prototype until electrical and battery pre-power checks are reviewed and signed off.
4. Unknown part, firmware, model, software, manufacturing site, beneficial ownership or upstream provenance remains HOLD under the Zero-China-Origin / Zero-China-Control policy.
5. No test plan, software simulation, CAD model or supplier statement alone may be represented as physical qualification.
6. Any failed test requires a tracked nonconformance, root cause, corrective action and regression test; do not overwrite the original failure.

## 3. Release definitions

| Release | Permitted content | Required status |
|---|---|---|
| Engineering Preview (software/docs only) | Versioned source, architecture, CAD status, limitations, authored tests and reproducible evidence labels | No implication of hardware readiness; source review and scope audit complete |
| EVT Prototype | Controlled first physical prototype for supervised engineering tests | All pre-power gates closed; drive/stop FAIL corrected; CG data available; risk controls and test procedures approved |
| EVT Validation | Prototype with repeatable engineering test evidence | All 12 domains have approved criteria and evidence; failures closed or explicitly bounded with approved disposition |
| DVT / Product Release Candidate | Design intended for production validation | Durability, manufacturing/QC, supplier traceability, service, cybersecurity and target-market regulatory evidence complete |
| Production / Market Release | Product authorised for intended market and production | All applicable legal and conformity obligations met; formal approvals and declarations completed |

## 4. Release-date policy

A calendar date is not assigned while critical evidence is absent. Release planning uses gate completion, not optimistic estimates. The next software/document Engineering Preview may be versioned separately after source review; it must not be called EVT, product release, safety-qualified, CE-compliant or production-ready.

## 5. Immediate critical work queue

- Q03-01: obtain exact drive train and wheel configuration; define worst-case speed, payload, floor and obstacle conditions.
- Q03-02: establish stopping-distance measurement method, sensor-independent stop path and safe test fixture.
- Q02-01: freeze mass ledger and coordinate reference; measure actual CG after assembly.
- Q05-01/Q04-01: complete pre-power electrical and battery/BMS design review before energisation.
- Q09-01: freeze exact sensor candidates only after datasheet, firmware, manufacturing origin and control-chain verification.
- Q11-01: identify one accountable prime contractor and define design authority, inspection, acceptance and handover evidence.
- Q12-01: perform target-market legal applicability assessment only against the final product configuration.

**Current decision:** Engineering development may continue. Hardware EVT acceptance, production release and market release remain HOLD.
