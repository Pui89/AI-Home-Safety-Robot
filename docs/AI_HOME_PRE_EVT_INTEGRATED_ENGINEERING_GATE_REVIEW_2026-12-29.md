# AI HOME — Pre-EVT Integrated Engineering Gate Review

**Review date:** 29 December 2026  
**Status:** PRE-EVT / INTEGRATED ENGINEERING BASELINE IN PROGRESS  
**Decision:** NOT READY FOR EVT BUILD; NOT FOR MANUFACTURE  
**Evidence rule:** documentation, candidate architecture, scripts and CAD previews do not prove selected hardware, integrated operation, physical performance, certification or manufacturing readiness.

## 1. Current roadmap position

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
| Mobility / stopping | ARCHITECTURE ONLY | Exact motors, gearboxes, wheels, braking/stop method, torque/current/thermal calculations and tests. | G2–G6 |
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


## Software verification update — 29 December 2026

- AI HOME main commit after PR #192: `b5d07e17f5a21f550f43fe1f485490cdd140fd40`.
- The complete checked-in AI HOME Python unit suite executed on GitHub Actions: **44/44 tests PASS**.
- `python -m compileall -q src pui89_models tools tests`: **PASS**.
- Repository quality audit and security baseline: **PASS**.
- The full unit-test workflow is now retained in `.github/workflows/ai-home-full-unit-tests.yml` and runs on relevant pull requests and main pushes.

**Interpretation:** These are software-source verification results only. They do not verify FreeCAD native geometry, component fit, BOM identity, non-China COO, ownership, mass/CoG, stability, drive/braking, battery, electrical, thermal, sensors, privacy shutter, ROS 2/Gazebo model fidelity, area coverage or any physical safety function.

**Gate decision unchanged:** PRE-EVT / NOT READY FOR EVT BUILD / NOT FOR MANUFACTURE. The 13 CAD inputs remain HOLD; the BOM and assembly instance registers still contain 10 subsystem placeholders each; no item is APPROVED/RELEASED; the Rev X2 42 mm height discrepancy remains open; physical EVT remains NOT STARTED.


## Founder execution priority update — 30 December 2026

**Commercial/storefront decision:** Defer the PUI89 AI HOME Official Store build and all paid-order implementation until a physical AI HOME prototype has been built and has passed the applicable engineering verification. The existing website storefront work is a non-transactional preview only. Do not collect customer details or payments, publish a sale price, promise a delivery date, or represent the product as available.

**Immediate engineering priority:** close the Rev X1 integrated engineering baseline before authorising EVT. This is a controlled work order, not a claim that the listed work has been completed.

### A. Reconcile all CAD revisions before editing geometry

1. Obtain and checksum the complete CAD source package and every linked dependency, source drawing, STEP export and revision manifest.
2. The latest Library source is AI_HOME_CAD_Rev0.4_Parametric.py (CadQuery 2.8.0). I independently executed this exact source and re-imported its outputs. The regenerated Assembly STEP contains 35 valid solids (0 invalid) and measures 270.0 × 314.0 × 300.8 mm; the regenerated Exploded STEP contains 35 valid solids (0 invalid) and measures 326.0 × 358.0 × 552.8 mm. The source reports 35 conceptual components. The Library QA_Rev0.4.md instead reports Assembly height 303.93 mm. **The QA report and reproducible source output therefore disagree by 3.13 mm in assembly height** and must be reconciled against the exact source/output pair before treating the 303.93 mm result as valid. The reproducible geometry is 6 mm below the 320 mm depth target and 3.2 mm below the 304 mm height target. Internal components are provisional envelopes, not selected hardware.
3. Rev0.3.1 is the prior 27-solid development geometry (264 × 314 × 303 mm), not the latest CAD concept. The repository's separate Rev X2 exported STL record reports 270 × 320 × 262 mm, 42 mm below the 304 mm nominal target height. Do not silently treat Rev0.4, Rev0.3.1, repository Rev X2, Rev X1 or historical R05 as the same model; reconcile all revision lineage and source checksums.
4. Preserve each original revision unchanged. Select one controlled CAD source only after comparing source provenance, geometry, dimensions, solids/instances, dependencies and checksums. The project CAD standard identifies FreeCAD as the primary mechanical CAD authority; the Rev0.4 source is CadQuery, and no verified native FreeCAD FCStd master is established by the available QA record. Decide and document the migration/authority strategy before creating another competing master.
5. Reopen and inspect the selected Assembly and Exploded STEP; record bounds, solid validity, unique part definitions versus assembly instances, interference/clearance, component keep-outs, mass-property inputs and SHA-256. Meshes and renders are not substitutes for native editable source or STEP. Generate controlled 2D drawings only after the source and interfaces are reconciled.

### B. Close the Rev X1 product definition

- Four-wheel, indoor-only baseline; no stairs or lift traversal in the initial product.
- Provisional envelope target: W 270 × D 320 × H 304 mm; complete mass target 4–6 kg including battery and installed hardware; 10 kg maximum design ceiling; payload remains TBD.
- No face recognition, identity inference, demographic inference or persistent cross-session identity.
- Camera lenses require the owner-operated physical privacy shutter and independent capture inhibit specified by the product requirements.
- No China-origin hardware, components, materials, subassemblies, production inputs or prohibited supply-chain control/partnership. Unknown country of origin, manufacturing site or ownership evidence remains HOLD.
- No part may enter the approved BOM until exact manufacturer, MPN, manufacturing site, COO, ownership, datasheet, dimensions, mass, power, lifecycle, commercial-use rights and evidence references are recorded.

### C. Execute in dependency order

1. **Source intake and requirements:** CAD source manifest, requirements traceability, interface-control dimensions and measurable acceptance criteria.
2. **Mechanical packaging:** wheel topology, wheel sweep, guards, service access, cable paths, battery/compute/sensor envelopes, thermal paths, structure, mass budget and centre-of-gravity inputs.
3. **Drive and power:** exact candidate motor/gearbox/wheel/driver, torque-speed-current and braking calculations, battery/BMS/charger architecture, fusing, wiring, connector and thermal budgets. No invented motor count, torque or component SKU.
4. **Sensors and signals:** choose the minimum justified sensor set from official manufacturer evidence; document field of view/range, blind zones, calibration, timing, interfaces, power, privacy and origin. Camera-free does not mean signal-free; any radar/radio or other non-imaging modality still requires exact model and provenance verification.
5. **Software and safety:** sensor adapters, timestamped observations, stale/fault rejection, uncertainty and abstention, diagnostics, watchdog, emergency stop, independent motor disable, physical camera inhibit and secure recovery. AI must not directly control hazardous actuators.
6. **Simulation and bench verification:** deterministic scenarios, injected sensor/communication faults, stopping-distance and stability calculations, test fixtures, calibrated measurement methods, acceptance thresholds and recorded results.
7. **EVT readiness review:** reconcile CAD, drawings, BOM, wiring, firmware/software, assembly instructions, inspection plan, risk file, supplier-origin evidence and prototype test protocol. Only then decide whether one supervised EVT prototype build can be authorised.

### D. Hard stop / release rules

- Current project state remains **PRE-EVT / NOT READY FOR EVT BUILD / NOT FOR MANUFACTURE**.
- No factory outreach or procurement is authorised by this update.
- No physical prototype, integrated sensor performance, safety validation, 150 m² coverage validation, certification or manufacturing capability is claimed.
- Existing 44/44 software tests and compile/audit results are software-source evidence only; they do not close CAD, BOM, origin, power, safety or physical gates.
- Storefront work remains deferred. After a prototype passes the required tests, prepare the official single-brand PUI89 store integrated into the main PUI89 website. Live orders/payments require separately verified production cost/capacity, non-China BOM and suppliers, fulfilment plan, payment eligibility, customer terms, security/privacy and end-to-end tests.

**Next acceptance milestone:** reproduce and reconcile the Rev0.4 source/QA height mismatch, resolve the 6 mm depth shortfall through controlled design review (not arbitrary scaling), then produce one reconciled editable CAD master + STEP + 2D drawing + part/instance register + evidence-linked non-China BOM candidate package. This milestone is engineering evidence only; it is not prototype completion or manufacturing release.
