# AI HOME — Pre-EVT Integrated Engineering Gate Review

**Review date:** 29 December 2026  
**Status:** PRE-EVT / INTEGRATED ENGINEERING BASELINE IN PROGRESS  
**Decision:** NOT READY FOR EVT BUILD; NOT FOR MANUFACTURE  
**Evidence rule:** documentation, candidate architecture, scripts and CAD previews do not prove selected hardware, integrated operation, physical performance, certification or manufacturing readiness.

## 1. Current roadmap position

**Active preparation constraint:** Phase 1 is zero-cost internal preparation only. No factory/supplier/lab contact, capability or price inquiry, RFQ, NDA, CAD disclosure, purchase, paid design, prototype fabrication or EVT is authorized. Prototype 1 must maximize implementation of the complete 95-function master register; no more than three functions may be formally deferred after evidence-based feasibility review and Founder approval. The three F01–F03 entries are capability groups, not a function cap. See `engineering/prototype-1/AI_HOME_PROTOTYPE_1_MASTER_FUNCTION_REGISTER_V1.0.md`.

The project is in **Pre-EVT: Rev X1 integrated engineering baseline closure, with partial Rev X2 mechanical development**. A Rev X2 file label is a revision identifier, not proof that Rev X1 is closed or Rev X2 has passed design verification.

| Roadmap gate | Current disposition | Evidence / remaining closure |
|---|---|---|
| Rev X1 integrated baseline | IN PROGRESS | Requirements and architecture docs exist; exact hardware interfaces, complete source CAD, electrical design and integrated software evidence remain open. |
| Rev X2–X3 advanced design | PARTIAL | Preliminary wheel-clearance geometry and selected pairwise checks exist in a separate engineering workspace; not the controlled complete source assembly, not full tolerance/DFMA validation. |
| Rev Ω1–Ω5 verification | NOT CLOSED | Safety, reliability, cybersecurity and digital-twin requirements are documented; complete verification evidence is not available. |
| EVT | NOT STARTED | No integrated physical prototype or approved EVT build package. |
| DVT | NOT STARTED | No design-validation prototype or representative test evidence. |
| PVT | NOT STARTED | No production-process validation. |
| Final manufacturing release | HOLD | BOM, drawings, supplier/origin evidence, inspection plans and approvals are incomplete. |
| Mass production | NOT AUTHORIZED | No release approval, production qualification or market compliance evidence. |

## 2. Workstream completeness register

| Workstream | Current evidence state | Blocking items | Gate |
|---|---|---|---|
| Product requirements / PRD | DOCUMENTED / OPEN | Freeze operating domain, measurable acceptance criteria, exclusions and traceability to tests. | G1 |
| System architecture | DOCUMENTED / IMPLEMENTATION NOT VERIFIED | Controlled interface contracts, timing, data quality, failure modes and subsystem integration evidence. | G1–G3 |
| Mechanical CAD | SOURCE CLOSURE HOLD | Native master assembly and linked parts unavailable in inspected default-branch tree; geometry and BOM cannot be reconciled. | G2–G3 |
| Mobility / stopping | ARCHITECTURE A DEVELOPMENT CANDIDATE | Two powered fixed wheels + two passive casters (four wheels total); exact motors, gearboxes, caster swivel/fork, braking/stop method, torque/current/thermal calculations and tests remain HOLD. | G2–G6 |
| BOM / procurement | ALL PLACEHOLDERS HOLD | Exact MPN, manufacturer, factory, mass, datasheet, price, lifecycle, origin and ownership evidence. | G2–G7 |
| Non-China supply chain | NOT VERIFIED | Country-of-origin and manufacturing-site evidence for every part/material/process input; ownership/control screening. | G2–G7 |
| Battery / power / charging | HOLD | Pack/cell/BMS/charger selection, protection architecture, energy budget, wiring, thermal and fault analysis. | G2–G6 |
| Compute / electronics / PCB | HOLD | Exact controller/compute, schematics, PCB, drivers, interfaces, thermal design and EMC plan. | G2–G6 |
| Sensors / signal | CANDIDATES ONLY | Select minimum justified modalities; datasheets, FOV/range, calibration, privacy and origin verification. | G1–G6 |
| Camera privacy | REQUIREMENT DOCUMENTED | Physical shutter and independent capture inhibit design, fault-state and verification evidence. | G2–G6 |
| AI / perception / fusion | TARGET ARCHITECTURE DOCUMENTED | Implemented sensor adapters, timestamped observation schema, uncertainty, abstention, fault injection and benchmarks. | G3–G6 |
| Software / ROS 2 | PARTIAL / NOT END-TO-END VERIFIED | Reproducible build, drivers, configuration, logs, recovery, security controls and hardware-in-loop evidence. | G3–G6 |
| Safety / cybersecurity | REQUIREMENTS AND TEST PLANS | Hazard analysis, safety requirements, threat model, secure boot/update, permissions, interlocks and executed tests. | G1–G7 |
| Simulation / digital twin | NOT VERIFIED | Model fidelity, parameter provenance, scenario coverage, correlation to bench/physical results. | G3–G6 |
| Thermal / structural / stability | OPEN | Material evidence, load cases, FEA assumptions/convergence, CG/inertia, tipping, impact and thermal tests. | G2–G6 |
| DFMA / serviceability | GUIDANCE ONLY | Controlled drawings, process plans, tool access, service sequence, inspection and observed build walkthrough. | G3–G7 |
| Verification / quality | PLANNED; EXECUTION NOT EVIDENCED | Frozen test protocols, calibrated instruments, acceptance limits, results, defects and retest records. | G4–G7 |
| Area capacity | PLANNING TOOL ONLY | 50/100/150 m² trials NOT RUN; 150 m² is not a validated capability or sales claim. | G4–G6 |
| Prime contractor package | REQUIREMENTS IN DOCUMENTS | Single accountable contractor scope, deliverables, milestone acceptance, costed quote and contract not executed. | EVT readiness |
| Regulatory / market access | NOT APPROVED | Target-market classification, applicable standards, conformity route, labeling, manuals and country-specific review. | Final release |

## 3. Source-of-truth findings

1. `docs/AI_HOME_UNIFIED_ENGINEERING_CAD_SIGNAL_INTEGRATION_V1.0.md` describes a target architecture; it explicitly does not prove an implemented end-to-end pipeline. Sensor entries are candidates, not selected SKUs.
2. `docs/AI_HOME_R05_CAD_SOURCE_CONTROL_AND_28_PART_AUDIT_V1.0.md` records that the R05 source geometry was not present in the inspected default-branch tree. The reported 28-part count is not a verified part/instance/BOM audit.
3. `cad/ai_home_v0_2/CAD_INPUT_CLOSURE_REGISTER.csv` has 13 critical input rows, all HOLD.
4. `engineering/one-person-build/MASTER_BOM.csv` contains 10 subsystem placeholders, all HOLD; no exact manufacturer part numbers or verified origins.
5. `docs/VERIFICATION_AND_VALIDATION_PLAN.md` is a planned test strategy, not executed product validation.
6. The area coverage verification plan lists all 50/100/150 m² trials as NOT RUN.


### Latest release-artifact inventory (GitHub Actions audit)

The latest completed release-artifact inventory on the previously verified PR head reports **zero files** in each of these required release categories:

- Native FreeCAD master assembly (.FCStd)
- Controlled STEP release exports
- Per-part mesh exports
- Editable 2D drawings
- Controlled 2D drawing PDFs
- KiCad schematic
- KiCad PCB

The three regenerated reference envelope sets are not substitutes for these missing release artifacts. The R04 reference set contains 20 conceptual solids, while the Rev X1 and v0.1 smoke tests are single envelope solids. None establishes a complete physical robot assembly.

The integrated release audit remains **13 gates / 0 closed / 6 partial / 7 HOLD or NOT RUN**, with 13 blockers. The audit itself validates register completeness and evidence-reference syntax; it does not independently fetch evidence or execute FEA, electrical, supplier, safety or physical tests.

These are repository-snapshot findings. They do not prove that files do not exist outside the inspected repository or branches.

## 4. Critical path to EVT readiness

Execute independent tasks in parallel, but do not release a dependent task until its inputs are controlled:

1. **Source intake and CAD authority:** obtain native R05 source, linked parts, STEP exports, drawings and revision manifest; hash and inventory; establish one master assembly.
2. **Requirements and interfaces:** freeze operating domain, product-level acceptance criteria, mechanical/electrical/software/sensor interfaces and traceability.
3. **Component and origin closure:** shortlist exact non-China parts only from primary manufacturer evidence; record manufacturer, MPN, manufacturing site, COO, ownership, mass, power, dimensions, lifecycle and commercial rights.
4. **Mechanical/electrical integration:** reconcile CAD, harness, connectors, mounts, battery, compute, sensors and BOM; calculate mass, CG, stability, thermal and power budgets.
5. **AI/software/safety integration:** implement sensor adapters and typed observations; ensure safety functions and motor interlocks are independent of AI; add privacy/capture inhibit and secure update/recovery controls.
6. **Simulation and bench plans:** define model assumptions, fault injection, measurement methods, acceptance thresholds and traceable results.
7. **EVT package:** issue controlled CAD/STEP/drawings, BOM, wiring, firmware/software, assembly instructions, inspection plan, risk file and acceptance test plan for one prototype under a single accountable prime contractor.

## 5. Release rules

- No component is approved until exact part identity, manufacturer evidence, manufacturing site and non-China origin/ownership checks are complete.
- No unknown or missing safety evidence is interpreted as PASS.
- No performance, coverage, reliability, battery runtime, detection or safety claim without reproducible test evidence.
- No EVT/DVT/PVT or manufacturing release label is granted by document completion alone.
- Certified life-safety devices remain independent primary protections.
- All changes require revision control, evidence links and impact review.

## 6. Decision

**Remain at PRE-EVT.** Continue Rev X1 integration closure and Rev X2–X3 engineering in parallel. EVT remains blocked by source CAD intake, complete component/interface selection, power/electrical closure, safety evidence and an approved integrated prototype build package.

## Controlled product baseline status update

- Nominal target dimensions: **270 × 320 × 304 mm (W × D × H)**.
- Rev X2 exported STL: **270 × 320 × 262 mm**; 42 mm below nominal target height — **OPEN / HOLD**.
- Complete mass target: **4–6 kg**; maximum design ceiling **10 kg**; payload **TBD**. No assembled physical mass is measured.
- Area planning target: **150 m² per robot per accessible floor**; 50/100/150 m² physical trials remain NOT RUN.
- Allocation: one robot per assigned floor; a floor may require multiple robots.

See [controlled dimensions and area-capacity baseline](AI_HOME_CONTROLLED_PRODUCT_DIMENSIONS_AND_AREA_CAPACITY_BASELINE_V1.0.md). This update is documentation alignment only; EVT remains NOT STARTED.

## Floor-by-floor capacity allocation — 150 m² planning target

Plan one robot per accessible indoor floor for up to 150 m² per robot per floor; calculate each floor independently with `ceil(floor_area_m2 / 150)`. Examples: one floor of 100 m² → 1 robot; two floors of 100 m² each → 2 robots total (one per floor); one floor of 300 m² → 2 robots on that floor. A robot is assigned to one floor only; larger floors may require multiple units. This is an unvalidated planning target, not measured coverage or a guarantee. Physical 50/100/150 m² trials are NOT RUN. Public/sales wording must disclose this limitation and must not claim proven or guaranteed 150 m² coverage.


## การจัดสรรพื้นที่แยกตามชั้น — เป้าหมายวางแผน 150 m²

วางแผน 1 เครื่องต่อพื้นที่ภายในอาคารที่เข้าถึงได้ 150 m² ต่อชั้น คำนวณแยกแต่ละชั้นด้วย `ceil(floor_area_m2 / 150)` ตัวอย่าง: 1 ชั้น 100 m² → 1 เครื่อง; 2 ชั้น ชั้นละ 100 m² → รวม 2 เครื่อง (ชั้นละ 1); 1 ชั้น 300 m² → 2 เครื่องในชั้นเดียวกัน เครื่องหนึ่งรับผิดชอบชั้นเดียว ชั้นใหญ่กว่าอาจต้องใช้หลายเครื่อง เป้าหมายนี้ยังไม่ได้ทดสอบยืนยัน ไม่ใช่ผลครอบคลุมหรือคำรับประกัน การทดสอบจริง 50/100/150 m² ยัง NOT RUN สื่อสาธารณะ/สื่อขายต้องระบุข้อจำกัดนี้ และห้ามกล่าวอ้างว่าพิสูจน์หรือรับประกันพื้นที่ 150 m² แล้ว


## Software and requirements verification update — 31 December 2026

**Exact verified source head before this update:** `2071d214e2913bc13c9107276ab753b38be2009e` on PR #207 (OPEN / DRAFT / UNMERGED).

All six workflows succeeded on that exact head:
- Full Unit Test Suite: 166/166 PASS; integrated gate audit and CAD artifact inventory both ran and correctly retained HOLD (run [53002499161](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53002499161)).
- Controlled Component Input Package: 15/15 validator tests PASS; submitted package remains HOLD with 0 component, 0 interface and 0 evidence rows, plus 3 blockers (run [53002499146](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53002499146)).
- R04 Reference CAD: SUCCESS for reference geometry only — 20 solids, 190 static pairs, 0 collisions, 0 clearance failures, minimum non-contact clearance 3.22 mm; two powered-wheel drive interfaces and two passive-caster interfaces remain HOLD (run [53002499163](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53002499163)).
- Shared AI Core adapter SUCCESS (run [53002499156](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53002499156)).
- Static security baseline SUCCESS, not penetration testing (run [53002499191](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53002499191)).
- Repository quality gate SUCCESS (run [53002499168](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53002499168)).

The MFR-001–MFR-095 inventory has 95 ordered function rows and a separate 95-row traceability crosswalk. Disposition: 74 PLANNED — P1, 7 INTEGRATION REQUIRED, 12 RESEARCH / FEASIBILITY, 1 OUT OF SCOPE / PROHIBITED, and 1 microphone-dependent conditional requirement. All 95 remain NOT_VERIFIED / NOT_DECIDED; blank evidence and Founder approval references are intentional. A verification-method field is being added per function; it defines future test protocols and is not a test result.

**Interpretation:** These are software-source and reference-geometry verification results only. They do not verify FreeCAD native geometry, component fit, BOM identity, non-China COO, ownership, mass/CoG, stability, drive/braking, battery, electrical, thermal, sensor performance, physical privacy shutter, ROS 2/Gazebo model fidelity, area coverage or any physical safety function.

**Gate decision unchanged:** PRE-EVT / NOT READY FOR EVT BUILD / NOT FOR MANUFACTURE. The integrated 13-gate audit remains 0 closed, 6 partial, 7 HOLD/NOT RUN and 13 blockers. The component/BOM inputs remain unapproved; Rev X2's 42 mm height discrepancy remains open; physical EVT remains NOT STARTED.

## Latest software reference and exact-head Fast Track update — 1 January 2027

**Exact PR #207 head:** `c30ee2945a177343f3e91e9b95bc28edd994b4b9` — OPEN / DRAFT / UNMERGED.

Added dependency-free software reference layers:
- `src/pui89_home/observation.py`: schema, provenance flags, timestamp ordering/freshness, finite numeric values, uncertainty, declared sensor health and calibration checks; invalid/unsupported inputs HOLD.
- `src/pui89_home/privacy.py`: per-camera fail-closed policy; closed/unknown/faulted shutter, uncertain/active/faulted capture inhibit, missing independent inhibit or missing owner physical-open confirmation BLOCK. Even a complete software precheck never authorizes capture.
- `src/pui89_home/review_events.py`: evidence-linked severity, human-review, acknowledgement and dismissal reference objects; in-memory only.
- Regression suite: `tests/test_ai_home_software_reference_layers.py`; scope and non-claims: `docs/AI_HOME_SOFTWARE_REFERENCE_LAYERS_V1.0.md`.

Exact-head GitHub Actions: **6/6 SUCCESS**.
- Full Unit Test Suite: **215/215 PASS**, compileall PASS; 13-gate audit intentionally HOLD (0 closed, 6 partial, 7 HOLD/NOT RUN, 13 blockers). [Run 53012218978](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53012218978).
- Controlled Component Input Package: 15 package-contract + 13 provenance tests PASS; actual production package HOLD (0 component, 0 interface, 0 evidence rows; 3 blockers). [Run 53012218968](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53012218968).
- R04 reference CAD: SUCCESS for reference geometry only (20 reference solids, 190 static pairs, 0 collisions, 0 clearance-fail pairs, 3.22 mm minimum non-contact clearance); two powered-wheel drive interfaces and two passive-caster interfaces remain unverified. [Run 53012219084](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53012219084).
- Shared AI Core adapter: 8 adapter + 3 shared-core tests PASS. [Run 53012219011](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53012219011).
- Static repository security baseline SUCCESS, not penetration testing. [Run 53012218977](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53012218977).
- Repository quality gate SUCCESS. [Run 53012219186](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53012219186).

**Function status:** MFR-001–MFR-095 remain NOT_VERIFIED / NOT_DECIDED. The new code provides software-only reference behavior for parts of the observation, privacy and human-review domains; it does not connect to sensors, cameras, shutters, storage, notifications, motors or other hardware. No MFR row is promoted to IMPLEMENTED or VERIFIED. Physical and product evidence remains outstanding.

**Engineering status remains PRE-EVT / NOT READY FOR EVT / NOT FOR MANUFACTURE.** No phase change or physical activity is authorized.


## Additional software supervision increment — 1 January 2027

Code baseline: `0104b35aa40940c0471de43f32b593a06aa4930b`.

Added `src/pui89_home/supervision.py` for configurable same-unit sensor disagreement assessment, calibration due-date status, heartbeat freshness, threshold-based informational environmental-change review, and declared software startup self-checks. Added `tests/test_ai_home_supervision.py`. Malformed units, invalid/missing thresholds, boolean-as-number values, non-finite/overflowing numbers and invalid/future/stale timestamps fail closed. These functions do not calibrate sensors, verify hardware watchdogs, operate startup/power controls, detect actual hazards, or authorise movement.

Related function areas include MFR-016–MFR-018, MFR-029, MFR-031, MFR-045, MFR-048, MFR-068, MFR-071, MFR-089 and MFR-090. This is software-reference coverage only. **All MFR-001–MFR-095 remain NOT_VERIFIED / NOT_DECIDED**; no product-level status is promoted.

The exact code baseline's Full Unit Test Suite reports **244 tests PASS** and compileall PASS; the 13-gate engineering audit remains correctly HOLD (0 closed, 6 partial, 7 HOLD/NOT RUN, 13 blockers). Full Fast Track results are recorded on PR #207 after completion of all six workflows.


## Architecture A mobility update — 2 January 2027

Founder-selected engineering-development candidate: exactly four wheels, comprising two powered fixed wheels and two passive caster wheels. The R04 reference layout uses a rear powered axle and front passive casters. Wheelbase is 200 mm and track is 240 mm; these are provisional CAD reference dimensions, not frozen manufacturing dimensions.

The R04 workflow [#53203832441](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53203832441) passed on PR #206 head 7fd7f7b86349da3110d1233b661911671176fa86: 20 reference parts, 190 static pairs, zero collisions, zero clearance failures, 3.22 mm minimum non-contact clearance, and valid generated URDF XML. Separate audits confirmed two powered-wheel interfaces and two caster-mount interfaces remain mechanically unmodeled and HOLD. The full AI HOME unit suite passed 846 tests on the same head.

The 13-gate engineering audit remains HOLD (0 closed, 6 partial, 7 open/NOT RUN; 13 blockers). The 10 placeholder BOM rows remain HOLD. No native FreeCAD master assembly, exact motor/gearbox/caster MPN, manufacturer drawings, FEA, physical EVT, procurement or manufacturing release is established.