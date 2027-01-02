# PUI89 AI HOME — Prototype 1 Engineering Closure Plan

**Document ID:** AIH-P1-ECP-001  
**Revision:** 0.1 — engineering work package, not a design release  
**Date:** 2027-01-02  
**Product:** AIH-X1-001  
**Controlled baseline:** PR #206, branch `engineering/ai-home-prototype1-premium-nonchina-20261231`, refreshed head `0f768761ad9f46ab65e1b351467195b416faa26c`  
**Disposition:** PRE-EVT / HOLD — NOT FOR MANUFACTURE  
**Authority:** PUI89 Founder

## 1. Purpose and status semantics

This plan converts the six critical gaps into controlled engineering work packages with explicit inputs, outputs, verification and release effects. It supplements existing CAD/BOM/release-gate records; it does not replace them or declare any gate closed.

Use only these statuses:
- **VERIFIED:** repeatable check executed against controlled inputs, with retained evidence.
- **DESIGN DEFINED:** requirements and design intent documented; implementation and verification may still be open.
- **PARTIAL:** only the explicitly stated subset is evidenced.
- **HOLD:** required source, component, review or test evidence is missing.
- **NOT RUN:** a defined test has not been executed.
- **NOT APPLICABLE:** supported by documented rationale and approval.

Never convert a missing input into a design assumption without recording the assumption, owner and approval. Never convert a simulation or software test into physical product validation.

## 2. Baseline facts retained

- Architecture A development candidate: exactly four wheels; two powered fixed wheels and two passive casters.
- Reference envelope: 270 × 320 × 304 mm (W × D × H); this is a target/reference envelope, not a frozen manufacturing drawing.
- R04 reference geometry: 20 STEP reference parts, 190 static pairs, zero reported static collision/clearance failures and minimum non-contact clearance 3.22 mm. These results apply only to that reference geometry.
- Drive interfaces remain open: reference motor-to-wheel gap 25.831 mm and motor-to-chassis gap 43.382 mm; neither establishes a connected shaft, bearing, coupling, mount or load path.
- Caster fork, swivel bearing, axle retention and chassis load path are not modelled.
- Existing master BOM contains ten subsystem placeholders, all HOLD.
- Native FreeCAD master assembly and controlled product-level CAD release are not established.
- No physical E-stop, motor inhibit, shutter, mobility, charging, thermal, structural or environmental test is claimed.

## 3. Work package WP-CAD — Native CAD authority

### Objective
Establish one editable, reproducible native mechanical master assembly and make every downstream export derive from that exact revision.

### Mandatory inputs
1. Authoritative source CAD and all linked parts, including R05 source if that is the intended baseline.
2. Original revision/date, author/source provenance, export settings and SHA-256 inventory.
3. Approved datum coordinate system and dimensional definition.
4. Exact selected component CAD and manufacturer drawings for motors, gearboxes, wheels, casters, bearings, battery, compute, sensors, connectors and fasteners.
5. Material grades, density sources, manufacturing processes, tolerances and finishes.
6. Interface-control approvals from WP-IFACE.

### Execution sequence
1. Intake source without editing; hash every file and record missing links.
2. Open/recompute in the declared FreeCAD version; record version, workbench/add-on dependencies and console output.
3. Resolve broken links and duplicate/unstable object identifiers without changing design intent; record every change.
4. Establish named global datums: robot origin, floor/contact plane, longitudinal centreline, front/rear axle axes, chassis mounting planes and subsystem interface datums.
5. Build the assembly tree with unique part IDs and unique instance IDs. Purchased parts must reference exact MPN/revision and source evidence.
6. Fully constrain design-critical sketches and assembly joints. Record intended contact, clearance, fastener and service relationships.
7. Run recompute, shape validity, static pairwise interference, moving swept-volume, tolerance-extreme clearance, mass/CoG/inertia and service-access checks.
8. Generate native drawings from the controlled model; include units, datums, dimensions, tolerances, material, finish, revision, CTQs and inspection method.
9. Export STEP AP242 (where supported) and per-part STL/3MF only from the approved native revision; round-trip import and compare solid counts, units, dimensions and hashes.
10. Publish a manifest mapping native files, parts, instances, drawings, STEP, meshes and BOM lines.

### Acceptance
- All native dependencies resolve and the assembly recomputes on a clean supported installation.
- Every physical assembly instance maps to one approved part definition and BOM line.
- No unexplained geometry, interface, collision, tolerance or envelope discrepancy remains.
- Drawings and neutral exports are generated from the same approved revision.
- A second operator can open/recompute/export using the documented steps.
- Review and approval records are present.

### Current disposition
**HOLD — SOURCE CAD / COMPONENT GEOMETRY NOT CLOSED.** The repository contains reference geometry and scripts, not a verified native product master. Do not create a fictitious production assembly from the R04 envelope solids. The next executable action is controlled source intake and hash inventory. If the Founder’s authoritative native files are outside the repository, they must be placed in an accessible controlled source location before this gate can close.

## 4. Work package WP-IFACE — Drive and caster interfaces

### Architecture boundary
Keep exactly two powered fixed wheels and two passive caster wheels. The 200 mm wheelbase, 240 mm track and 80 mm wheel envelopes are R04 reference values only; retain them as provisional until verified against selected components and packaging. Do not infer motor shaft, gearbox output, wheel hub or caster mounting dimensions from the envelope gaps.

### Drive interface definition — each side, left and right
Each side requires a separately controlled interface record covering:
- Motor/gearbox manufacturer, exact MPN, variant, datasheet and revision.
- Output type, shaft diameter/profile, usable shaft length, key/flat/spline/thread and retention method.
- Permitted radial/axial loads, bearing arrangement, output speed/torque, backlash and duty cycle.
- Wheel hub bore/profile, material, retention, runout and concentricity.
- Coupling or direct-drive definition, fastener grade/size, thread engagement and torque.
- Motor mount datums, bolt pattern, pilot/centering feature, anti-rotation feature and adjustment range.
- Chassis interface thickness/material/load path and local reinforcement.
- Cable exit, connector/pinout, strain relief, bend radius and swept envelope.
- Brake/holding method and safe-state behaviour; do not assume motor shorting or gearbox friction is a brake.
- Tolerance stack and assembly inspection gauges.

**Drive acceptance:** manufacturer drawings and selected exact MPN agree with the interface; shaft/hub retention is positively defined; torque and radial/axial loads are within published limits; tolerance stack is positive at worst case; full wheel/motor/cable swept volume clears all adjacent parts; measured prototype runout and retention meet approved drawing limits.

### Caster interface definition — front left and front right
Each caster requires:
- Exact wheel diameter/width/material/load rating and manufacturer MPN.
- Swivel bearing type, mounting pattern, stack height, offset/trail and rotation envelope.
- Fork geometry/material/thickness, axle diameter, bearing/bushing and retention method.
- Mounting plate datum, bolt pattern, fastener grade/thread engagement and anti-loosening method.
- Chassis load path, local bearing pressure, impact load and fatigue assumptions.
- Wheel contact plane alignment with drive wheels and floor clearance.
- Full 360-degree swivel swept volume including fork, wheel, cables, guards and chassis.
- Debris/ingress exposure, service access and replacement procedure.

**Caster acceptance:** exact selected caster drawing/datasheet and CAD match; axle and bearing retention are defined; mounting load path is calculated; full swivel sweep clears at tolerance extremes; installed caster carries declared design loads without permanent deformation or loosening in approved physical tests.

### Prohibited shortcuts
No generic motor or caster dimensions, no unverified shaft coupling, no inferred load rating, no omitted retaining hardware, no assumption that static clearance proves dynamic clearance, and no substitution of a drawing/render for a manufacturer drawing.

### Current disposition
**HOLD — exact MPNs and manufacturer interface drawings are absent.** The interface register added with this plan is a controlled closure register, not evidence of a completed interface.

## 5. Work package WP-BOM — Physical BOM closure

Use the existing `engineering/one-person-build/MASTER_BOM.csv` as the current baseline; do not silently replace or delete its ten subsystem rows. Expand it only with evidenced part-level lines and a separate assembly-instance register.

Every purchased or manufactured line must have:
- Stable PUI89 part ID and revision; parent and instance quantity.
- Exact manufacturer and MPN/variant (not family name alone).
- Manufacturer datasheet/drawing revision and SHA-256.
- Material/grade/process/finish and mass with source.
- Dimensions and controlled interface/drawing references.
- Electrical ratings, thermal limits, mechanical loads and lifecycle status where relevant.
- Commercial-use rights / licensing where relevant.
- Actual manufacturing site and COO evidence.
- Ownership/control evidence and upstream/sub-tier screen.
- Supplier and price/lead time only when verified; no guessed commercial data.
- Inspection method, criticality and approved alternatives.

**Acceptance:** zero unresolved TBD/placeholders in the release BOM; 100% of CAD physical instances resolve to a BOM line; 100% of BOM lines have primary evidence and approval; no unapproved alternate; quantity and mass reconcile to assembly and measured prototype.

Current status: **HOLD — 10 subsystem placeholders remain.**

## 6. Work package WP-PROV — Non-China provenance (ZCOR-6)

Apply ZCOR-6 to every purchased part, raw material, PCB, cell, cable, connector, fastener, coating, adhesive, manufacturing process and relevant sub-tier input.

Evidence hierarchy:
1. Official manufacturer declaration naming exact MPN, actual manufacturing site and country of origin.
2. Official product-specific certificate or traceable batch/lot documentation.
3. Official corporate ownership/control records and subsidiary/JV disclosures.
4. Official material mill certificates and process-site declarations.
5. Independent corroborating records where primary evidence is incomplete.

Brand nationality, sales-office address, distributor listing, marketplace country, shipping origin, “designed in” statement or a generic corporate website is not proof of COO or ownership.

Disposition:
- Confirmed China origin or China control: **REJECT / EXCLUDE** under the Founder’s rule.
- Unknown, conflicting, incomplete or stale evidence: **HOLD**.
- Verified non-China origin and ownership/control: **ELIGIBLE FOR TECHNICAL REVIEW**, not automatically approved.
- Evidence must be rechecked when MPN, manufacturing site, ownership, supplier, process or revision changes.

Current status: **HOLD — no part-level complete provenance dossier is approved.** Public research may identify candidates but cannot replace missing manufacturer/lot evidence.

## 7. Work package WP-SAFE — Safety hardware architecture

This is a functional safety architecture requirement, not a released schematic or safety certification.

### Required independent drive safety chain
1. Physical, manually actuated, latching emergency stop accessible without app/network access.
2. E-stop acts through a hardwired safety path that removes/inhibits hazardous motor-drive energy independently of the main compute, AI, ROS 2, application and wireless network.
3. A separate motor-enable/drive-inhibit path defaults to disabled when control power is absent, safety-chain continuity is lost, watchdog expires or a safety fault is detected.
4. Restart is inhibited after E-stop, brownout, power restoration, watchdog fault or safety-chain fault. Recovery requires local deliberate reset and a separate deliberate start command; reset alone must not move the robot.
5. Main compute can request stop but cannot bypass, mask, reset or override the hardware safety chain.
6. Safe-state behaviour must be analysed for slopes and power loss. If loss of drive torque could create a new hazard, specify and validate an appropriate passive/independent holding strategy; do not assume a de-energised motor is always safe.
7. Provide diagnostic state, fault logging and inspection access without making safety dependent on software reporting.

The circuit designer must select and justify topology, component ratings, redundancy/diagnostic coverage, contactor/relay/drive inhibit method, fusing, isolation, wire gauge, connector, creepage/clearance and fault response using actual selected electrical components and applicable standards. This document intentionally does not invent component ratings or a safety integrity level.

### Per-camera privacy hardware
For each actual camera: one dedicated opaque manually operated shutter, a visible physical state, and a separate independent hardware capture-inhibit channel. CLOSED/UNKNOWN/FAULT must inhibit sensor capture at the hardware boundary; software cannot reopen or override. A camera shutter does not mute a microphone; any microphone requires its own separate physical/electrical mute.

### Required verification
- E-stop actuation from every powered operating state prevents drive torque within an approved measured limit.
- Open circuit, short circuit where safely injectable, stuck input, power loss and controller crash do not restore motor enable.
- Power cycling and brownout cannot cause automatic restart.
- Reset alone cannot initiate movement.
- AI/app/network commands cannot override E-stop or motor inhibit.
- Each camera shutter physically blocks the lens and its inhibit prevents capture/recording/storage/transmission; test open/closed/unknown/fault states independently per camera.
- Inspect wiring, connector retention, enclosure access and service bypass prevention.

Current status: **DESIGN REQUIREMENTS DEFINED / HARDWARE NOT IMPLEMENTED / NOT TESTED.** No energisation or movement is authorised by this document.

## 8. Work package WP-PHYS — Physical verification

Physical tests require an approved prototype, safe test plan, competent operator, calibrated instruments and separate authorisation. No physical test is represented as executed.

Before powered tests:
- Complete hazard analysis and signed safe-test method.
- Verify E-stop, motor disable, restart interlock, guards, electrical insulation/protection and battery safety.
- Secure robot on a restrained fixture for first energisation; use current-limited bench supply where appropriate and an independent emergency disconnect.
- Establish exclusion zone, fire response and battery incident plan.
- Verify sensor/privacy state before installing or enabling cameras.
- Record instrument make/model, serial, calibration status/date, operator, ambient conditions, configuration, firmware and source revisions.

Required EVT test families:
- Dimensional inspection and mass/CoG measurement.
- Static fit, fastener torque/retention, caster swivel and drive interface.
- Wheel runout, traction, controlled low-speed movement, stopping and fault-stop.
- E-stop, independent motor inhibit, restart interlock and power-loss tests.
- Battery/BMS/charger functional and fault tests under qualified supervision.
- Thermal steady-state and transient tests.
- Camera shutter and hardware capture inhibit fault-injection tests.
- Cable strain, bend, abrasion and connector retention.
- Floor transitions, slopes, tip stability, obstacle and collision tests within a declared operating domain.
- Sensor coverage, calibration, false-positive/false-negative and environmental tests.
- Serviceability and assembly repeatability.
- Reliability cycling and post-test inspection.

Every test needs a frozen procedure, measurable acceptance limits, raw data, photos/video where appropriate, defect record, corrective action and witnessed retest. Limits must be derived from product requirements and risk analysis before execution, not adjusted after seeing results.

Current status: **NOT RUN — NO PHYSICAL PROTOTYPE.**

## 9. Integrated release effects

| Gate | Work package | Current disposition | Release effect |
|---|---|---|---|
| G01 | Native CAD authority | HOLD | Blocks CAD release |
| G02 | Static/dynamic interfaces and clearances | HOLD / PARTIAL REFERENCE ONLY | Blocks CAD and EVT |
| G03 | Per-part mesh integrity | NOT RUN | Blocks manufacturing geometry |
| G04 | Assembly/serviceability | HOLD | Blocks EVT package |
| G05 | BOM | HOLD | Blocks procurement and EVT |
| G06 | Instance register | HOLD | Blocks assembly instructions |
| G07 | COO/ownership | HOLD | Blocks sourcing |
| G08 | Battery/BMS | HOLD | Blocks energisation/charging |
| G09 | Electrical/harness | HOLD | Blocks energisation |
| G10 | Structural/thermal | HOLD / PLAN ONLY | Blocks EVT release |
| G11 | Safety hardware | HOLD / NOT TESTED | Blocks powered EVT |
| G12 | Physical verification | NOT RUN | Blocks EVT acceptance |
| G13 | Compliance/release | HOLD | Blocks market and manufacturing release |

## 10. Work sequencing and exit criteria

Parallelise only independent document and analysis tasks. Do not create final geometry until selected component evidence and interface datums are controlled.

1. Recover and hash source CAD + component primary evidence.
2. Freeze product-level requirements and interface control records.
3. Select exact candidate components only after torque/speed/load/mass/power envelope calculations; provenance screen before approval.
4. Complete native CAD, BOM, instance register and drawings from those controlled inputs.
5. Complete electrical schematic, harness, safety chain and privacy hardware.
6. Run design analysis and independent review.
7. Obtain Founder authorisation for any external disclosure, procurement, factory engagement or physical test.
8. Build EVT under an accountable prime contractor only after all mandatory entry criteria are closed.
9. Execute physical EVT and close defects before DVT.

**No factory-ready claim is permitted while any critical interface, exact part, provenance, safety design or mandatory test remains HOLD.**


## 10. Exact-head refresh — 2027-01-02

The controlled PR #206 head is `e485d6366441de8b962aef140348e4cf7561eb03`. All six workflows triggered for this exact head completed successfully: runs 53222291761, 53222291726, 53222291685, 53222291767, 53222291999 and 53222291707. This confirms the automated repository checks only; it does not change any engineering work-package status or authorize EVT/manufacture.

The current closure evidence remains:
- 95 New Function rows exist; original Legacy 40 source not recovered, so the 135-function master trace remains HOLD.
- Interface register has seven controlled interface records; all remain HOLD pending exact component/interface evidence.
- BOM/provenance intake register is intentionally header-only; no part is approved by this register.
- Physical EVT matrix has ten test definitions; all remain NOT_RUN because no physical prototype and calibrated test evidence are present.
- The integrated gate matrix remains a separate authoritative release control and must not be marked closed by this package.


## 11. Existing Native FreeCAD and exploded-reference evidence recovered from sibling branches

A repository-wide branch review found an existing Native FreeCAD foundation branch; therefore the correct disposition is not "no native FreeCAD work exists". Reuse this verified work rather than recreating it:

- Branch: `feat/ai-home-rev-x1-freecad-native-foundation`
- Source commit: `1d6e4285aa02e37ad60add3df56074301cca0499`
- Workflow run: `52986430550` — Full Fast Track Run #57
- Artifact: `18338088331` — `ai-home-rev-x1-native-freecad-hold-evidence`
- Artifact ZIP SHA-256: `ec4d22685000ca5525cefdabd40656135dc6bb90707a6e3e04174af48e5de4a3`
- FCStd SHA-256: `a9970cf6c2b3cb7c037d37695ccbbadaec557f989eb4b17e2a431ebd72db3a47`
- Independent second-process reopen report: `reopen_verification_passed=true`; 4 document objects; 0 component-group objects; 0 verified components; 270 × 320 × 304 mm envelope; `HOLD_NOT_FOR_MANUFACTURE`; `manufacturing_approved=false`.

This is a genuine editable FreeCAD reference foundation, but it contains only the target envelope, reference groups and release-state properties. It has no chassis, wheels, motors, gearboxes, battery, sensors, fasteners, assembly constraints or vendor component geometry. It must not be described as a completed product master assembly. Its creation and reopen evidence is reusable as the native-document generation/verification method once exact component inputs exist.

A second sibling branch, `cad/ai-home-r04-exploded-20270101`, reports a 20-part R04 reference master/exploded assembly with STEP read-back. Its QA explicitly states that the geometry consists of reference envelopes, exploded offsets are presentation positions, and it has no native FCStd, tolerance analysis, mass/CoG, FEA, dynamic swept volume, physical EVT or manufacturing approval. Reuse it only as reference-layout evidence, not as a product manufacturing assembly.

The current PR branch still has no complete product-level Native FreeCAD assembly or controlled production CAD export set. The release effect for WP-CAD remains **HOLD / NOT FOR MANUFACTURE**.


## 12. Phase 2 local CAD reproduction evidence — 2027-01-02

A second relevant branch was inspected: `phase2/local-cad-reproduction-evidence-20270102` (head `e98a499788b86a1bafc5e099e087488cf242a07a`). Its committed evidence records a local CPU reproduction of the R04-derived concept CAD from the main-branch source snapshot without GitHub Actions:

- 20 individual STEP part exports; 20/20 STEP read-backs; each part one valid solid.
- Master compound STEP read-back: 20 valid solids; 270 × 320 × 304 mm.
- Master assembly STEP and derived STL generated locally with SHA-256 recorded in the report.
- Four wheel links and four wheel joints in the generated URDF; XML parse PASS.
- Static pairwise audit: 190 unique pairs, zero reported volumetric collisions, zero preliminary clearance failures, minimum non-contact clearance 3.22 mm against a 3.00 mm preliminary threshold.
- The reproduction report expressly retains HOLD for dynamic wheel/suspension sweep, cables, fasteners, tolerance stack, mass/CoG, FEA, suspension, exact MPN, COO, ownership, physical EVT and manufacturing.

Important limits:
- The generated STEP/STL files were in a temporary local workspace and were not committed by that evidence report; the report records hashes, not a currently controlled repository artifact set.
- The Phase 2.1 report states that the FreeCAD runtime was unavailable and native FCStd generation was **NOT TESTED**.
- `tools/build_native_assembly.FCMacro` exists on that branch, but source presence is not execution evidence. It imports R04 reference STEP geometry and cannot create approved product component geometry.
- The Phase 2.2 validator-path correction was committed, but its own report states full CAD package validation after the correction was NOT YET RE-RUN.
- The Rev X2 42 mm height discrepancy remains unexplained; no speculative geometry correction is permitted.

This local reproduction is useful reference-CAD evidence and demonstrates a reproducible concept geometry path. It does not close WP-CAD. The verified FreeCAD artifact from Section 11 remains an empty reference foundation with zero components; the Phase 2 native assembly macro remains unexecuted. The product-level Native CAD gate therefore remains **HOLD**.


## 13. Preservation of all 37 original physical verification procedures

The pre-existing controlled plan `docs/engineering/AI_HOME_PROTOTYPE1_PHYSICAL_VERIFICATION_MASTER_PLAN_20261231.md` defines **37** physical verification procedures. They are all preserved, without renaming or dropping IDs, in `AI_HOME_P1_PHYSICAL_VERIFICATION_37_REGISTER_V0.1.csv`. The 10 integrated EVT summary records in `AI_HOME_P1_PHYSICAL_EVT_VERIFICATION_MATRIX_V0.1.csv` are cross-linked to applicable PV test IDs; they do not replace the 37 original procedures.

The 37-test execution register adds controlled fields for procedure revision, test article and hardware/software/CAD revisions, exact MPN/lot and ZCOR-6 evidence, operator/reviewer, calibrated instruments, raw data, processing version, expected/actual result, uncertainty, deviations/CAPA and evidence SHA-256. Current initial state is preserved from the master plan: 10 HOLD and 27 NOT RUN. No physical PASS or physical test execution is claimed.


## 10. Current-head refresh — 2027-01-02

This work package was refreshed against PR #206 head `0f768761ad9f46ab65e1b351467195b416faa26c`. The exact-head software/repository workflow set completed 6/6 SUCCESS, including 849 unit tests. These checks do not close any hardware-dependent gate. The current 30-item deliverable register remains 16 HOLD / 14 PARTIAL; the 13 release gates remain 0 closed; the 37 physical verification procedures remain 10 HOLD / 27 NOT RUN; and the authoritative Legacy 40 source remains unavailable. Therefore this plan remains PRE-EVT / HOLD — NOT FOR MANUFACTURE.
