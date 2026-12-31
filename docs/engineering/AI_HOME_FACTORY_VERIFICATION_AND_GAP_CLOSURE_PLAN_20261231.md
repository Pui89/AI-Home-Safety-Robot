# AI HOME — Factory Verification, Engineering Gap Closure & EVT Readiness Package

**Document ID:** PUI89-AIH-FACTORY-GAP-001  
**Revision:** 1.0  
**Date:** 31 December 2026  
**Baseline:** `main` at `dfe98e0c75b27c088ef44c90dec4dc1c408c368f`  
**Product:** AI HOME / AIH-X1-001  
**Status:** FACTORY-ENGAGEMENT PREPARATION ONLY — NOT AN RFQ AWARD, PURCHASE ORDER, EVT AUTHORIZATION OR MANUFACTURING RELEASE  
**Decision:** PRE-EVT / HOLD_NOT_FOR_MANUFACTURE

## 1. Purpose and decision

**Active Phase 1 boundary:** `docs/engineering/AI_HOME_PHASE1_ZERO_COST_PREPARATION_AND_PROTOTYPE1_SCOPE_20261231.md` governs current work. No factory/supplier/lab contact, capability/price inquiry, RFQ, NDA, CAD disclosure, purchases, paid engineering, prototype fabrication or EVT is authorized. All factory documents and shortlist entries remain internal preparation only.

This package converts unresolved engineering items into a controlled factory work scope. It is intended for evaluation of one capable Thai prime contractor with mechanical design, CAD, mechatronics integration, prototype fabrication and test coordination capability. The prime contractor may propose qualified specialist subcontractors or accredited laboratories for work outside its own capability.

The factory is not authorized by this document to buy parts, fabricate hardware, energize a prototype, conduct powered-motion tests, commit PUI89 to a fee, or represent the product as certified. Any paid engagement requires a separate approved scope, quotation, schedule, risk allocation and written founder authorization. No deposit or production payment is implied.

**Design authority and responsibility split:** PUI89 + GPT own product requirements, system/product architecture, engineering decisions, native FreeCAD master CAD, STEP/STL/DXF/PDF product drawings, exploded assembly, product BOM/MPN/COO screening, electrical architecture/schematics/PCB source, wiring definitions, firmware/software integration specifications, test plans and acceptance criteria. The factory is a **Manufacturing & Physical Validation Partner**: it performs source intake, DFM/DFA review, manufacturing-process planning, tooling/jig/fixture preparation, fabrication, assembly, inspection, physical tests and as-built reporting. The factory may recommend changes but must not independently redesign, substitute, scale, reinterpret or alter the product design. PUI89 retains final design authority and approves every engineering change. GPT/software may close only work supported by available evidence and executable tools; no missing physical input may be invented.

**Evidence principle:** Close a gate only with objective evidence. If a test or specialist capability is unavailable, record the gap, propose a qualified independent provider and preserve HOLD. Do not convert a supplier statement, CAD preview, calculation or visual inspection into a PASS.

## 2. Controlled product constraints

| Parameter | Current controlled target / rule | Evidence status |
|---|---|---|
| Product | AI HOME / AIH-X1-001, indoor four-wheel mobile assistant | Product concept; integration not verified |
| Envelope | W 270 × D 320 × H 304 mm | Target only; approved Rev X1 native CAD not established |
| Complete mass | Target 4–6 kg; absolute design ceiling 10 kg including battery and installed parts | Not measured; payload TBD |
| Mobility | Indoor only; four-wheel concept; drive/support topology and suspension not frozen | Not validated |
| Privacy | No face recognition or identity inference; physical camera shutter and independent hardware capture inhibit required | Requirements documented; physical implementation not verified |
| Safety role | Not a certified smoke/fire/CO/gas alarm; must not replace certified household protection | Product limitation |
| Origin policy | No China-origin or China-controlled components; unknown/unverified COO or control = HOLD / exclude | Evidence required for every purchased line |
| Manufacturing | One prototype EVT only after approved build gate | Not authorized |

Do not use R03/R04/R05 reference geometry as approved Rev X1 manufacturing geometry. The R04 concept baseline has a 270 × 320 × 304 mm envelope and a 20-part / 190-pair static geometry audit (0 collisions, 0 non-contact clearance failures, minimum clearance 3.22 mm, four declared mating contacts). This is a **reference-geometry screening result only**. It does not prove Rev X1 production assembly, dynamic swept volumes, suspension travel, tolerance stack, material strength, mass/CoG, electrical safety or physical performance.

The main-branch engineering review records the Rev X2 exported STL at 270 × 320 × 262 mm, 42 mm below the 304 mm target. That discrepancy remains OPEN/HOLD. The factory must not silently stretch, scale, substitute or redesign geometry to hide the discrepancy. Propose a controlled correction and obtain written approval before changing the baseline.

## 3. Source package intake — first mandatory factory task

Before quoting fabrication, the factory shall perform a source-intake audit and issue a written gap report. Required inputs from PUI89/source owner:

1. Latest native FreeCAD master assembly and all linked source parts, if available.
2. Native parametric source, STEP AP242 or equivalent solids, STL/3MF meshes for reference only, and current 2D drawings.
3. Revision manifest, SHA-256 checksums, units, global coordinate system, datum scheme and change history.
4. Current PRD, engineering gate review, Rev X1.1 correction addendum, R04 reference report and this package.
5. Existing CAD input closure register and master BOM templates.
6. Existing software/firmware interface and safety requirements.
7. Known discrepancies, missing files, suppressed bodies, unresolved joints and assumptions.

For each received file record filename, revision, source, hash, format, unit system, import result and disposition. Identify missing linked references. Do not reconstruct missing geometry from screenshots or renders without marking it as newly engineered and requesting approval.

**Source intake acceptance:** a signed inventory, missing-file list, CAD authority statement, source revision map and discrepancy register. No fabrication at this stage.

## 4. Work packages and acceptance evidence

### WP-01 — Requirements and configuration control

PUI89 + GPT create and maintain the product requirements and verification baseline. The factory reviews it for manufacturability, testability, process capability and assembly risk; it does not author or redefine product requirements.

**PUI89 + GPT deliverables:**
- Controlled product requirements register with unique IDs and measurable acceptance criteria.
- Product Interface Control Document (ICD), datum/coordinate scheme and configuration tree.
- Assumption/deviation register and design decision log.
- Change-impact assessment linking product requirements to CAD, BOM, electronics, firmware/software, safety and tests.

**Factory deliverables:**
- Written source-intake and DFM/DFA findings mapped to PUI89 requirement IDs.
- Manufacturing capability limits, proposed process route, inspection method and identified assembly/test risks.
- Proposed deviations or design changes as formal change requests only; no direct edits to the product baseline.

Acceptance: PUI89 approves the requirements and every product change. Every critical requirement has an owner, verification method, acceptance criterion, evidence artifact and disposition. Unknowns remain TBD/HOLD.

### WP-02 — Native CAD reconstruction and assembly

FreeCAD native `.FCStd` is the PUI89 mechanical design authority. **PUI89 + GPT create, own and validate the product master CAD and its engineering derivatives.** The factory receives the controlled package only after PUI89 has released it for DFM review. The factory does not create or take ownership of the product master assembly.

**PUI89 + GPT product-design deliverables:**
- Native `.FCStd` master assembly and all linked native part files.
- STEP AP242 assembly and individual part exports from the same approved design revision.
- STL/3MF only as secondary mesh exports.
- Exploded assembly view, assembly tree, unique part-definition list and separate instance/quantity list.
- Controlled 2D drawings (PDF and editable DXF where appropriate) with units, datums, dimensions, tolerances, material, finish, revision and approval status.
- Recompute log, geometry-validity report, STEP read-back report and SHA-256 manifest.
- Native FreeCAD close/reopen evidence on the declared FreeCAD release.

**Factory manufacturing-review deliverables:**
- Source-file intake inventory, hash/revision verification and import/recompute findings; identify broken links or manufacturing blockers without silently repairing the master.
- DFM/DFA report covering process feasibility, tolerances, tooling access, assembly sequence, serviceability, inspection access and manufacturability.
- Proposed fixture/jig/tooling design and manufacturing process documents needed for the agreed build scope.
- As-built deviations, inspection results and updated manufacturing records. Any product CAD change must be submitted to PUI89 as a change request; PUI89 + GPT update the master source after approval.

**Acceptance controlled by PUI89:**
- No missing external links; all critical bodies recompute without errors in the PUI89-controlled native source.
- Every exported STEP reads back; solid count, units, orientation and bounding dimensions reconcile to the native source.
- No uncontrolled duplicate part IDs.
- Drawing-to-model and BOM-to-assembly traceability is complete.
- Envelope is checked against the controlled target; any deviation is a documented engineering change, not silently accepted.
- Factory DFM acceptance does not transfer design authority or authorize fabrication.

### WP-03 — Six physical interfaces

PUI89 + GPT define the six product interfaces and produce the controlled ICD/drawings from approved native CAD, component datasheets and requirements. The factory reviews each interface for DFM/DFA, tool access, inspection, assembly and service constraints, then returns documented findings. Dimensions, datums, tolerances and loads must never be invented by either party.

| Interface ID | Interface | Required definition and evidence |
|---|---|---|
| IF-01 | WheelContactAndAxis | Wheel axis datum, contact patch, wheel envelope, ground plane, wheel load, runout, traction surface, guard and swept envelope |
| IF-02 | DriveMotorMounting | Exact motor/gearbox MPN, mounting face/pattern, shaft/coupling, torque reaction, retention, wiring exit, service path and thermal envelope |
| IF-03 | BatteryPackEnvelope | Exact pack/cell/BMS/connector/charger identity, mechanical envelope, restraint, access, vent/thermal clearances, polarity and protected cable path |
| IF-04 | ComputeAndControl | Exact compute/controller/PCB identity, mounting, connector/pinout, cooling, grounding, EMC separation, service access and firmware interface |
| IF-05 | SensorMounting | Exact sensor MPN, coordinate frame, FOV/range, occlusion, vibration, calibration target, cable path and privacy boundary |
| IF-06 | ServiceAccess | Tool approach, fastener access, removable panel sequence, cable bend radius, battery isolation, replaceable-unit removal and pinch/sharp-edge review |

Acceptance: all six interface records are complete, dimensioned, cross-referenced to part IDs/BOM lines and reviewed. A screenshot or render alone is not an interface definition.

### WP-04 — Supplier, material and non-China traceability

For every bought-in component, material, subassembly and safety-critical process, provide:
- Legal manufacturer name and exact MPN / revision.
- Actual manufacturing site and country of origin for the supplied item (not distributor address).
- Manufacturer ownership/control country and evidence basis.
- Official manufacturer datasheet, STEP/2D model where available, lifecycle/status and declared mass.
- COO/manufacturing-site evidence and SHA-256 of retained source documents.
- Distributor chain, lot/batch traceability and commercial-use rights where relevant.
- Written disclosure of sub-tier suppliers and country of manufacture for cells, motors, electronics, PCB, sensors, connectors and critical materials.

PUI89 + GPT maintain the candidate BOM and perform the initial manufacturer/MPN/COO/ownership evidence review. The factory supplies exact proposed source, actual manufacturing site, batch/lot traceability and sub-tier evidence for anything it proposes to buy or process. PUI89 policy: China-origin or China-controlled parts are rejected. Unknown, contradictory or unverifiable origin/control is HOLD and is not eligible for purchase. A distributor declaration alone is insufficient when the manufacturer/site cannot be independently identified. Factory shall not substitute an item without a change request and renewed screening.

Acceptance: 100% of proposed purchased BOM lines have complete evidence and pass PUI89 origin/control screening before founder approval. No placeholder or generic part may be represented as selected.

### WP-05 — BOM, mass, centre of gravity and packaging

**PUI89 + GPT deliverables:**
- Complete product hierarchical BOM with unique part IDs, parent/instance quantities, make/buy, manufacturer/MPN, material, process, drawing, source hash, COO, unit mass and inspection method.
- Design mass ledger separating datasheet mass, estimated design mass and measured physical mass.
- Native CAD mass/CoG/inertia report with material density evidence.

**Factory deliverables:**
- Confirmed manufacturing material/process weights and any process-added hardware/consumables.
- Physical weighing record for each major assembly and complete prototype, including scale ID/resolution, calibration status, battery state, accessories and configuration.
- CoG measurement or validated method and uncertainty statement, with raw data for PUI89 review.

Acceptance:
- Target complete mass 4–6 kg; absolute design ceiling 10 kg including all installed parts and battery.
- Any design exceeding 6 kg requires explicit redesign/exception review; never exceed 10 kg.
- Payload remains TBD until load, traction, braking and stability evidence supports a value.
- CAD mass properties are not accepted when material/density is unknown; estimated mass is never labelled measured.

### WP-06 — Mobility, dynamic clearance and mechanical verification

**PUI89 + GPT design deliverables:**
- Approved drive/support topology and suspension concept, with exact wheel, motor, gearbox, bearing, shaft, axle, coupling and brake/stop components.
- Torque, speed, wheel-load, current, thermal, traction, grade, floor-transition and stopping calculations with source inputs and assumptions.
- Full wheel rotation and steering/suspension swept-volume checks across all allowed travel and tolerances.
- Bearing/axle/fastener joint definitions, retention and service instructions.
- Worst-case tolerance stack for all critical interfaces and moving clearances.
- Stability/tipping analysis for turns, slopes, acceleration and emergency stop.

**Factory / qualified specialist evidence:**
- DFM review of joints, materials, tolerances, assembly and service process.
- Material/process certificates and actual process capability.
- Independent or qualified analysis/test reports where required, with controlled inputs and raw evidence. The factory may coordinate this work but cannot declare a design PASS solely from its own capability statement.

Acceptance:
- No interference throughout the approved motion envelope.
- Clearance criteria include manufacturing tolerance, assembly variation, runout, bearing play, deflection, wear and thermal expansion; static 3.0 mm reference screen is not a substitute for this calculation.
- No performance claim for rough floors, slopes, thresholds, wet/slippery surfaces or obstacle crossing until physically tested.
- The qualified analyst/provider records solver/model versions, assumptions, mesh/convergence or analytical method, loads, constraints and independent review; PUI89 reviews the report against the controlled design inputs.

### WP-07 — Electrical, battery and thermal engineering

**PUI89 + GPT design deliverables:**
- System power tree, wiring/harness definitions, connector/pinout schedule, wire gauge, length, current ratings, insulation, strain relief and fuse/protection coordination.
- Candidate battery/cell/pack/BMS/charger selection with cell/pack provenance evidence.
- Energy/runtime budget based on measured loads; no estimated runtime claim.
- Electrical schematics and PCB source files, ERC/DRC results where applicable, grounding/EMC plan and isolation/protection approach as applicable.
- Fault analysis for overcurrent, short circuit, reverse polarity, overcharge, over-discharge, over-temperature, stalled motor, disconnected sensor and charger fault.
- Thermal model and instrumented thermal test plan.

**Factory / specialist deliverables:**
- DFM review of PCB, harness, connector, enclosure and assembly design.
- PCBA/box-build and wiring assembly records for the authorized scope.
- Inspection, electrical test and thermal-test raw results. A qualified electrical reviewer/laboratory must be identified where the factory lacks the required competence.

Acceptance: reviewed schematics and protection calculations, supplier datasheets and verified ratings. No battery assembly, charging, energizing or powered motion until electrical and battery safety gates are approved.

### WP-08 — Safety, privacy and cybersecurity

Required architecture:
- Physical emergency stop and independent motor power/inhibit path; AI/software must not override it.
- Defined safe state, stop response, reset/restart interlock and fault recovery.
- Independent watchdog and safe response to loss of compute, communication, localization or sensor health.
- **One dedicated physical lens shutter per image-capturing camera**; a shared cover is not acceptable. The owner must open each shutter manually at the device; software, AI, voice, apps, automation and remote operators cannot open it.
- **One independent hardware capture-inhibit path per camera**, separate from software permissions. Software-only camera disable is insufficient.
- Closed, unknown or faulted shutter state must fail closed and block that camera's capture, visual processing, recording, storage, transmission and remote viewing. No face recognition or identity inference.
- PUI89 + GPT define the per-camera inventory contract, one-to-one camera/shutter/inhibit mapping, product schematic/geometry requirements, failure-mode analysis and acceptance tests. The factory implements the approved physical assembly and supplies a separate test record for every camera. Test closed/open/unknown/fault states, attempted software/remote reopening, power-cycle/reboot and hardware-inhibit failure; retain raw evidence proving no image frame is captured or propagated when inhibited.
- No AI output directly commands hazardous actuators or certified household protection devices.
- Secure update/recovery, access control, signed artifacts where supported, minimal data collection, retention/deletion and audit logs.

**PUI89 + GPT design deliverables:** hazard analysis/FMEA, product safety requirements, safety-state architecture, privacy/data-flow and threat models, camera/shutter/inhibit design requirements, fault-injection protocols and measurable acceptance criteria. **Factory / qualified specialist deliverables:** DFM findings, manufacturing/assembly records, physical test setup, executed fault-injection and per-camera test reports with raw evidence; all design changes remain subject to PUI89 approval.

Acceptance: every safety-critical requirement has an executed verification record. Camera privacy acceptance is 100% camera-by-camera: physical shutter fitted to each lens, independent hardware capture inhibit verified for each camera, fail-closed behavior demonstrated, and no image data captured or propagated in inhibited states. If the factory cannot validate a safety function, it must nominate an independent competent test provider; do not self-certify by declaration.

### WP-09 — FEA, thermal, environmental and durability tests

PUI89 + GPT define the analysis inputs, acceptance criteria and evidence format. A qualified analyst or laboratory performs analyses/tests within demonstrated competence; the factory may coordinate or provide specimens and build records. Reports must include solver/version, mesh, convergence/sensitivity, boundary conditions, material provenance, loads, constraints, result interpretation and reviewer.

Physical test plan shall address, as applicable:
- Static structural load and deformation.
- Wheel/axle/mount fatigue and fastener retention.
- Impact/bumper/guard and tip stability.
- Thermal steady-state and fault conditions.
- Dust/ingress only against a separately approved target; no IP rating may be claimed without the applicable test.
- Vibration/transport and connector retention.
- Repeated service/removal cycles.

Acceptance criteria must be proposed before testing and approved by PUI89. No numeric safety factor, IP rating, fatigue life or environmental rating may be invented after results are seen.

### WP-10 — EVT build and supervised verification

EVT is one controlled engineering prototype, not production. Before build:
- All applicable design inputs, CAD, BOM, electrical and safety reviews are approved.
- Known residual risks and deviations are explicitly accepted in writing.
- A build traveler, inspection plan, calibrated measurement equipment list and abort criteria exist.
- No unverified component substitutions are allowed.

Test sequence:
1. Incoming inspection and identity/origin verification.
2. Mechanical assembly inspection without power.
3. Electrical continuity, polarity and insulation checks as applicable.
4. Battery/BMS and charging verification in a controlled setup.
5. Static E-stop and independent motor-inhibit checks.
6. Sensor calibration and coverage checks; for every camera, separately verify its manual shutter and independent hardware capture inhibit in CLOSED/OPEN/unknown/fault states, including attempts to reopen by software, AI, voice, app, automation and remote control.
7. Supervised low-energy mobility tests in a controlled test area.
8. Fault injection and safe recovery.
9. Thermal and endurance tests under approved conditions.
10. Defect log, corrective action, retest and configuration freeze recommendation.

Acceptance: signed test records, raw logs, instrument calibration records, photos/video where safe and privacy-approved, nonconformance reports, retest evidence and an as-built BOM. Passing EVT does not automatically authorize DVT, PVT or mass production.

## 5. Factory capability matrix — declare honestly

The prime contractor shall mark each capability **IN-HOUSE / SUBCONTRACTED / NOT AVAILABLE**, identify the responsible organization and provide evidence:

| Capability | Minimum evidence |
|---|---|
| Native CAD intake / DFM review | Evidence the factory can import and inspect customer-owned FreeCAD/STEP files, identify manufacturing issues, preserve source revisions and return controlled DFM findings |
| Drawing inspection / GD&T capability | Sample inspection report, measurement method, calibrated metrology capability and ability to report deviations against PUI89-controlled drawings |
| CNC / sheet metal / additive / enclosure | Process list, materials, tolerances, equipment and sample inspection report |
| Mechatronics assembly | Comparable assembly examples, ESD/workmanship controls and build traveler |
| Electrical/PCB/harness | Schematic/PCB workflow, test fixtures and qualified reviewer |
| Battery/BMS safety | Relevant competence, safe test area and traceable instruments |
| FEA/thermal | Solver/version, analyst qualifications, sample report and independent review |
| Safety testing | E-stop, braking, fault-injection protocols, safe test enclosure and calibrated equipment |
| Environmental/durability | In-house or named independent laboratory, scope and accreditation where applicable |
| Quality and traceability | QMS evidence, incoming inspection, calibration system, NCR/CAPA and lot traceability |
| Non-China supply chain | Manufacturer/site/COO/control evidence process and sub-tier disclosure |
| EVT project management | Named prime lead, schedule, risk register, change control and acceptance sign-off |

A factory may be selected for a limited scope even if it cannot cover every item. Unavailable specialist tests must be explicitly subcontracted or remain NOT RUN. Do not claim a complete turnkey capability if the evidence does not support it.

## 6. Factory engagement stages and stop gates

| Stage | Work allowed | Exit evidence | Stop condition |
|---|---|---|---|
| F0 — Capability screening | NDA discussion if approved, capability questionnaire, sample evidence review | Capability matrix, conflicts/disclosure, preliminary gap report | No evidence of engineering competence or traceability |
| F1 — Source audit / feasibility | Review files, CAD intake, risk review, non-binding estimate | Source inventory, discrepancy report, proposed work breakdown and quote | Missing source/unclear authority or unsafe assumptions |
| F2 — DFM / manufacturing closure proposal | Review PUI89-controlled CAD/ICD/BOM/safety/test package; propose process, tooling, inspection and manufacturing corrections only; no physical build | DFM report, controlled change requests, process route, resource/schedule/cost proposal | Critical requirements remain undefined or factory assumes design authority |
| F3 — Prototype manufacturing readiness review | Review the PUI89-approved design baseline, supplier evidence, build traveler and test plan; no procurement until authorized | DFM closure record, approved manufacturing BOM proposal, inspection plan, hazard/test readiness review | Any unresolved critical interface, supplier origin or safety gate |
| F4 — EVT authorization | Only after separate written PUI89 authorization | Approved EVT build release, capped BOM, build traveler, acceptance plan | No written authorization or failed pre-build gate |
| F5 — EVT execution | One supervised prototype build and approved tests | As-built records, test data, NCR/CAPA, EVT report | Safety failure, undocumented substitution, failed critical test |
| F6 — DVT/PVT decision | Planning only until EVT review accepted | Independent review and separate authorization | EVT evidence incomplete or residual risk unacceptable |

## 7. Commercial and contractual protections

Before any paid work, obtain:
- Fixed-scope quotation with itemized engineering, materials, tooling, tests, subcontractors, taxes, shipping and exclusions.
- Milestone-based payment tied to accepted deliverables, not calendar promises alone.
- Written ownership/assignment of custom CAD, drawings, source files, test data and project-specific IP to PUI89, subject to pre-existing tools disclosed in advance.
- Editable native files and neutral exports delivered at each accepted milestone.
- No substitution, outsourcing, design change, data transfer or use of PUI89 materials without written approval.
- Confidentiality, access control, data deletion/return, security incident notification and no use of project data for training/marketing.
- Warranty/defect correction, rework responsibility, schedule delay, cancellation and dispute terms.
- Clear statement that factory design review is not regulatory certification or independent safety approval.

No paid engagement or borrowing is assumed. Apply PUI89 zero-cost policy until founder explicitly authorizes a defined expenditure from available funds. This document itself authorizes no spending.

## 8. Required factory response package

A prospective prime contractor must return:
1. Completed capability matrix (in-house/subcontracted/not available), focused on manufacturing, assembly, DFM and physical validation.
2. Named project lead and responsible manufacturing/test engineers.
3. Source-intake findings and missing-input list; no expectation that the factory authors PUI89's product master CAD.
4. Proposed manufacturing work breakdown and deliverable acceptance matrix.
5. Non-China manufacturer/site/COO/ownership evidence method.
6. Safety and independent-lab capability statement.
7. Risk register, assumptions, exclusions and dependencies.
8. Non-binding schedule with critical path and review milestones.
9. Itemized non-binding quotation, including optional subcontracted tests.
10. Sample customer-owned CAD intake/DFM report, manufacturing drawing inspection, as-built BOM, assembly traveler and physical test-report artifacts with confidential details removed.

PUI89 evaluates evidence, technical fit, ownership/control transparency, safety competence, editable deliverables, total cost, schedule realism and willingness to report limitations. Lowest price is not the selection criterion.

## 9. Factory evidence record template

Use one record per part, interface, test or deviation. Minimum fields:

`record_id, requirement_id, work_package, part_or_interface_id, revision, manufacturer, exact_mpn, manufacturing_site, actual_coo, ownership_control_country, evidence_uri, evidence_sha256, test_method, instrument_id, calibration_due, environment, acceptance_criteria, raw_result_uri, raw_result_sha256, result_status, deviation_id, reviewer, review_date`

Allowed result states: `PASS`, `FAIL`, `HOLD`, `NOT_RUN`, `NOT_APPLICABLE`. Do not use an unqualified “complete” state.

## 10. Current gap disposition

| Gap | Can GPT/software close now? | Factory / external evidence needed | Current disposition |
|---|---|---|---|
| Branch divergence of legacy PR #203 | Yes, by starting clean from current main; do not merge old divergent branch blindly | No | Legacy PR remains open/draft pending disposition |
| Native FreeCAD master / FCStd reopen | Can prepare scripts/checklists and inspect source text | FreeCAD execution, source assembly and linked parts | HOLD / NOT RUN |
| Actual supplier STEP/datasheet/COO | Can define schema and screen supplied documents | Manufacturer primary evidence and exact proposed parts | HOLD / NOT VERIFIED |
| Six physical interfaces | Can define ICD structure and requirements | Exact part geometry/datasheets and reviewed drawings | HOLD / NOT VERIFIED |
| Static R04 reference geometry | Existing 190-pair report is available | Reproduce from controlled source if used as baseline | PASS for reference audit only |
| Rev X1 dynamic clearance/tolerance | Can design algorithms and calculations once inputs exist | Full source assembly, joints, tolerances and motion envelope | HOLD / NOT RUN |
| Mass/CoG | Can validate calculations once masses/materials are known | Exact component masses and physical weighing | HOLD / NOT VERIFIED |
| FEA/thermal | Can prepare analysis plan and review assumptions | Material properties, loads, solver runs and independent review | HOLD / NOT RUN |
| E-stop/braking/sensor coverage | Can write protocols and software tests | Hardware circuit, selected sensors, calibrated instruments and physical tests | HOLD / NOT RUN |
| Physical EVT | Cannot be performed in a text-only repository workflow | Approved factory build, controlled test site and test records | NOT STARTED |
| Certification / market access | Can map questions after intended markets and final design are known | Competent conformity assessment / test laboratory | NOT APPROVED |

## 11. Release and safety rules

- Current decision remains **PRE-EVT / NOT READY FOR EVT BUILD / HOLD_NOT_FOR_MANUFACTURE**.
- No purchase, fabrication, battery assembly, charging, energizing or powered movement until the applicable gates are reviewed and separately authorized.
- A factory capability statement, quotation or visual prototype is not a passed test.
- Factory tests are labelled by actual level: inspection, bench, supervised physical, independent laboratory or certification.
- Any critical safety failure, unknown origin, uncontrolled substitution or missing traceability returns the affected gate to HOLD.
- Certification and regulatory claims require the applicable independent conformity process; a prototype factory cannot self-declare market approval without authority.
- No sales, coverage, runtime, reliability, ingress or safety claim may exceed the evidence obtained.

## 12. Next controlled action

Use the current main branch as the source of truth. PUI89 + GPT first close the product-design package and software/source audit. Then screen one accountable Thai manufacturing prime and require a source-intake/DFM/feasibility response against PUI89's controlled files. The factory is not commissioned to redo PUI89's product architecture, master CAD, BOM or electrical design. Keep specialist laboratory work separate where the prime lacks capability. Do not fabricate until the founder has reviewed the complete proposed scope, costs, risks and evidence gates.

---

**End of controlled factory preparation package.**


## 13. Preliminary Thailand factory / engineering partner screening — research only

**Screening date:** 31 December 2026  
**Status:** Candidate leads only; no audit, site visit, quotation, capability confirmation, ownership clearance or supplier approval has occurred. Do not describe any candidate as selected or approved.


### 13.1 Preferred capability-screen candidate: Synergy Technology Co., Ltd. (Thailand)

**Disposition: PUI89's preferred candidate for the first non-confidential capability screen; NOT an approved factory, appointed prime contractor, or verified manufacturing source.** The assessment below is based on public company statements and external directory records, not a site audit or certificate verification.

**Legal identity and contact**
- Legal name: บริษัท ซีนเนอร์ยี่ เทคโนโลยี จำกัด / Synergy Technology Co., Ltd. (brand SYNTECH).
- Company registration / tax ID shown publicly: 0105551074004.
- Publicly stated founding year: 2008; registered capital shown in public company directories and MedIU: THB 20 million.
- Plant and office address stated by the company: 96 Moo 1, Khlong Nueng, Khlong Luang, Pathum Thani 12120, Thailand.
- Phone: +66 2 516 1594; +66 81 849 9937.
- Email: sales@syntechnology.com.
- Official service page: https://www.syntechnology.com/service/
- Official contact page: https://www.syntechnology.com/en/contact/

**Publicly described capabilities relevant to AI HOME**
- Mechanical design and simulation; embedded hardware, firmware and software development.
- PCB design, PCBA, SMT/THT, box-build and system integration.
- Testing, quality assurance, supply-chain management and product certification support.
- Company-published EMS details include SMT placement capacity above 80,000 CPH, 3D SPI/AOI/X-ray, conformal coating/potting, NPI prototypes stated as 5–50 units and a 5–10 business-day lead-time claim subject to component availability.
- Company pages list ISO 9001:2015, ISO 14001:2015, IATF 16949:2016 and IPC-A-610F Class 2 / Class 3 workmanship claims. These are public claims until full current certificates, scope, site and validity are independently checked. IPC-A-610 is an electronics workmanship acceptance standard, not a substitute for a factory QMS certificate.

**Publicly described product / project examples**
- Case-study pages describe PCBA for Provincial Electricity Authority (PEA) smart-meter/communications equipment, AC•THOR solar-thermal controller PCBA, automotive lighting/sensor PCBA, and full box-build assembly with firmware loading and functional testing.
- The company also lists a UVC autonomous disinfection robot patent, a GPS-tracker patent application and a smart refrigerated vending system. These are company-published examples; obtain sample deliverables and clarify which legal entity/site actually designed and manufactured each item.
- Case-study source: https://www.syntechnology.com/case-study/

**Ownership and standards evidence boundary**
- Synergy's own About page describes the company as 100% Thai-owned. The public MedIU profile for registration 0105551074004 also records Thai shareholding at 100%, founded 2008, registered capital THB 20 million, and lists ISO 9001, ISO 13485 and medical-device GMP. These records are useful screening evidence, but they do not replace a current DBD affidavit, shareholder list, beneficial-ownership/control review or the original valid certificates and scopes.
- Obtain current DBD documents and identify the ultimate beneficial owners, parent/related entities, directors with control rights and any subcontracted manufacturing entities.
- Confirm the exact AI HOME manufacturing and assembly site, including whether any work is routed to another domestic or overseas site. Require a project-specific Thailand site plan and full non-China COO/control evidence for every purchased part, material and sub-tier. A Thai legal entity or Thai assembly site alone does not prove the origin of its components.

**Fit against the PUI89 responsibility split**
- PUI89 + GPT retain product design authority and create the product architecture, native CAD, STEP/STL/DXF/PDF drawings, exploded assembly, BOM/MPN/COO screening, electrical schematics/PCB source, wiring definitions, firmware/software integration specifications and test acceptance criteria.
- Synergy is evaluated as a Manufacturing & Physical Validation Partner: customer-owned CAD intake, DFM/DFA review, process planning, mechanical fabrication, PCBA, wiring, box-build, assembly, inspection and physical test coordination.
- Do not ask Synergy to recreate PUI89's master design or transfer design authority. Any proposed product change must be a written change request for PUI89 approval.
- Critical capability question: can the named Pathum Thani site manufacture and assemble the complete AI HOME prototype—including mechanical structure, wheel/drive mounting, electronics/PCBA, harness, sensors, safety hardware and final integration—against PUI89's released files? If not, identify every subcontractor, site, work package, data/IP flow and cost separately.

**Mandatory evidence request before any appointment**
1. Full, current ISO 9001:2015, ISO 14001:2015 and IATF 16949:2016 certificates, including certificate numbers, issuer/accreditation, expiry, scope and covered address.
2. Any ISO 13485 / GMP evidence only if relevant to the proposed AI HOME work; do not treat medical-device certification as proof of mobile-robot safety.
3. Current factory licence, legal entity affidavit, latest shareholder list and ownership/control disclosure.
4. Equipment and test-instrument list with calibration records and actual site locations.
5. An anonymised example of a customer-owned-design prototype showing native customer CAD intake, DFM report, as-built BOM, wiring/PCBA traceability, assembly traveler and functional-test evidence.
6. A written declaration of in-house vs subcontracted work, actual manufacturing sites and sub-tier COO/control traceability.
7. Confirmation that it accepts PUI89's design-authority, no-substitution, no-China-origin/control, IP ownership, zero-cost screening and written-approval rules.

**Current decision:** Preferred candidate for a non-confidential capability screen only. No contact, NDA, CAD disclosure, quotation, site audit, purchase or appointment has occurred.

### 13.2 Alternate integrated EMS / mechanics candidate: GPV Thailand

**Why it is the strongest publicly evidenced integrated manufacturing lead:** GPV publicly describes two nearby Thailand facilities: GPV Electronics TH (PCBA, cable/wire harness, box-build, NPI and functional testing) and GPV Mechanics TH (metal/sheet-metal fabrication, machining, welding, painting and assembly). GPV states its Thailand operation includes specialized mechatronic solutions and box-build. Official site details:
- Electronics: 834 Moo 4, Bangpoo Industrial Estate, Soi 11–12, Sukhumvit Road, Preaksa, Mueang Samut Prakan 10280; +66 2 709 2550; gpv@gpv-group.com.
- Mechanics: 854 Moo 2, North Bangpoo Industrial Estate, Soi 9A, Preaksa Mai, Mueang Samut Prakan 10280; shared main contact +66 2 709 2550.
- Official capability/location page: https://gpv-group.com/locations/gpv-thailand/
- GPV describes its broader engineering offer as design, mechanics, cable harness, mechatronics, box-build, test development and prototyping: https://gpv-group.com/faq/

**Critical PUI89 condition:** GPV is headquartered in Denmark and is majority owned by Danish Schouw & Co. (80%), but its group manufacturing footprint includes China as well as Thailand. This is not evidence that a proposed AI HOME build would be China-origin; it is a supply-chain risk that must be explicitly controlled. GPV may proceed to capability screening only if it provides a written project-specific commitment that all AI HOME manufacturing operations, parts, materials, sub-tier suppliers and data handling will comply with PUI89's non-China origin/control requirements, with manufacturing-site and COO evidence per BOM line. Any China-origin or China-controlled input, undisclosed sub-tier or unverifiable COO means reject/HOLD. No assumption of approval from Danish parent ownership alone.

### 13.3 Prototype engineering alternative: DMIC Lab / DMIC Solution Engineering

DMIC publicly offers single-piece to repeat-run 3D printing, 3D CAD/scan, electronic-device prototypes spanning enclosure/electronics/software, PCB/firmware, custom machinery and prototype testing. It says it serves Thailand-wide and offers NDA / customer design ownership terms on its service pages. This appears better aligned with early single-prototype engineering and iterative feasibility than a high-volume EMS plant, but its full mechanical, electrical safety, FreeCAD, metrology and manufacturing quality capabilities must be demonstrated.

- Address: 438 Tiwanon Road, Tha Sai, Mueang Nonthaburi, Nonthaburi 11000, Thailand.
- Phone: +66 62 404 0898; email: contact@dmiclab.com.
- Prototype services: https://dmiclab.com/en/services/3d-printing-prototype/
- Custom machinery: https://dmiclab.com/en/services/custom-machinery/

### 13.4 Robotics specialist candidate: Fullstack Robotics

Fullstack Robotics publicly designs/builds industrial AMR/AGV systems, controllers, navigation and turnkey factory material-handling projects. This is relevant for mobility architecture, controls and integration expertise, but its industrial logistics platform is not evidence of suitability for a small home-awareness robot, nor evidence that it will provide a source-owned, vendor-neutral design. Request a technical capability interview only; require editable CAD/source handover and no forced proprietary controller lock-in.

- Address: 14 m.2 Soi Bearing 48/1, Sukhumvit 107, Samrong Nuea, Samut Prakan 10270, Thailand.
- Phone: +66 85 810 9572; email: rachot@fullstackrobotic.com.
- Official site: https://www.fullstackrobotic.com/

### 13.5 Regional Korat manufacturing candidate: Benchmark Electronics — Korat

Benchmark Korat is a local EMS / contract-manufacturing site in Nakhon Ratchasima. Public sources indicate electronics manufacturing and an automation engineering team with experience in robotics/custom automation equipment across Benchmark's Thailand operations. This makes it useful to screen for local electronics integration, test fixtures and automation support; public evidence does not establish that it is a complete mechanical product-design prime contractor for AI HOME.

- Address: 109 Moo 4, Chaimongkol, Mueang Nakhon Ratchasima 30000, Thailand.
- Phone: +66 44 233 800.
- Ask whether the Korat team accepts one-off prototype engineering and whether mechanical/mechatronic work is performed at Korat or subcontracted.
- Company site: https://www.bench.com/

### 13.6 Electronics / NPI alternative: Forth EMS

Forth publicly offers R&D product design, prototype delivery, PCBA, box-build, NPI and product testing, including system assembly. Its published capability is electronics-heavy; verify whether it can own mechanical CAD, four-wheel mobility, battery integration and complete safety verification, or whether it would need a mechanical prime/subcontractor.

- Main manufacturing contact shown on service page: 77 Moo 11, Phutthamonthon 5 Road, Rai Khing, Sam Phran, Nakhon Pathom 73210; +66 2 420 2888.
- Official service page: https://en.forth.co.th/service/

### 13.7 Recommended evaluation order — not a final award

1. **Synergy Technology:** preferred first non-confidential capability screen, conditional on current certificates, ownership/control, Pathum Thani site, full mechanical/mechatronic prototype capability and complete non-China supply-chain evidence.
2. **DMIC Lab:** parallel one-off prototype-engineering feasibility screen for CAD, electronics/software and rapid iteration.
3. **GPV Thailand:** alternate integrated EMS/mechanics candidate only with written Thailand-only execution and complete non-China sub-tier traceability.
4. **Benchmark Korat:** regional option for electronics/automation/test engineering close to PUI89's Korat region; verify one-off product prototype support.
5. **Forth EMS:** alternative electronics/NPI/box-build and test partner; verify mechanical prime capability.
6. **Fullstack Robotics:** specialist review for mobility/robotics architecture only; avoid adopting a closed proprietary stack without a documented export/ownership agreement.
7. **EMT Prototype / East Made Technology:** strongest publicly documented one-off mechanical prototype and fabrication lead (CNC, sheet metal, additive manufacturing, reverse engineering); evaluate as the mechanical manufacturing subcontractor, not as the sole system prime.
8. **Simathai Automation (Korat):** local mechatronics / machine-build capability-screen lead for mechanical-electrical integration, controls and test fixtures. Public site describes complete machine design/fabrication/testing, but its current legal entity profile and actual in-house robot-product capability need confirmation.
9. **CT Asia Robotics:** optional service-robot technical review lead only. It has a documented Thai service-robot history, but its healthcare/cloud product model is not a fit to adopt wholesale; AI HOME's local-only privacy boundary, per-camera physical shutters, hardware capture inhibit and PUI89 design authority must remain non-negotiable.
10. **Nippon Kikai Engineering (NKE):** alternate Thai automation/mechatronics integrator for feasibility, mechanical/electrical/software design and build trials; confirm whether it accepts a one-off mobile consumer robot and whether work is performed in-house or subcontracted.

Do not choose by online rating, location, company size or marketing claims. Ask each candidate the same capability matrix, request anonymized sample deliverables, verify legal entity/site and sub-tier provenance, and compare written scope, cost, ownership, schedule, evidence quality and exclusions. No contact, disclosure of confidential CAD, paid work or purchase is implied by this research.



## 14. Fast-track execution and evidence closure — 31 December 2026

This section is the current execution control for the remaining gaps. Work may proceed in parallel only where inputs are independent. A downstream task must not manufacture missing inputs or infer a PASS.

| Workstream | GPT/PUI89 work that can proceed now | Required external input / execution | Exit evidence | Current state |
|---|---|---|---|---|
| A. Repository / branch integrity | Compare PRs, audit diffs, preserve main as source of truth, run code/documentation tests and record exact head SHA | Human technical review before merge; legacy PR #203 must not be force-rebased or blindly merged | Main/head comparison, PR review, CI runs tied to exact SHA | PR #203 diverged; PR #204 clean-base Draft |
| B. Native CAD | Inspect scripts and requirements, prepare FreeCAD macro contract, STEP reconciliation and validation checklist | Qualified FreeCAD environment must open, recompute, save, close and reopen the complete source assembly | Native FCStd + linked parts, recompute log, reopen screenshots/log, STEP read-back and hashes | HOLD / NOT RUN |
| C. Component and provenance | Define evidence schema, search candidate manufacturers and screen documents | Exact manufacturer MPN, actual manufacturing site, datasheet, STEP, COO and ownership/control evidence for every BOM line and sub-tier | Approved BOM with 100% traceability and independent source evidence | HOLD / NOT VERIFIED |
| D. Interfaces and mechanical | Define six ICD structures, calculate once actual inputs exist, design reproducible dynamic checks | Actual component geometry, joints, tolerances, material and load data; qualified engineering review | Six signed ICDs, drawing/model reconciliation, swept-volume and worst-case tolerance reports | HOLD / NOT VERIFIED |
| E. Mass / CoG | Build mass ledger and check arithmetic when source data exists | Datasheet masses, native CAD material densities, physical calibrated weighing and CoG measurement | Reconciled CAD and as-built mass/CoG reports with uncertainty | HOLD / NOT VERIFIED |
| F. FEA / thermal / electrical | Prepare load cases, safety review checklists and test protocols | Qualified engineer, verified material properties, electrical schematics, calibrated instruments and suitable lab | Solver/convergence report, thermal/electrical test raw data, independent review | HOLD / NOT RUN |
| G. Safety / privacy | Prepare fail-safe state machine, fault matrix, unit tests and per-camera verification protocol | Real shutter, capture-inhibit hardware, E-stop, brakes, sensors and supervised bench | Per-camera shutter/inhibit evidence, E-stop/braking/sensor coverage records and fault-injection logs | HOLD / NOT VERIFIED |
| H. EVT | Prepare build traveler, acceptance matrix, configuration controls and abort criteria | Prime contractor and approved specialist/lab, after founder-approved build gate | As-built BOM, inspection records, signed test logs, NCR/retest and controlled EVT report | NOT STARTED |

### 14.1 Fast-track sequence

1. Keep the latest `main` as the engineering source of truth. Continue changes from the clean-base PR #204 branch; keep PR #203 isolated until a content-aware integration decision is made.
2. Run the dependency-free full test suite and repository quality/security checks only when relevant source changes warrant them. Reuse verified runs for an unchanged exact commit; do not burn Actions minutes on duplicate reruns.
3. Audit every existing geometry, BOM, drawing and report for source/revision consistency. Treat the R04 20-part/190-pair result as a static reference-only screen, never as Rev X1 dynamic or production validation.
4. Complete only computations supported by verified input data. If component dimensions, masses, material properties or tolerances are absent, output an explicit HOLD with the missing input list rather than guessed values.
5. Screen one accountable Thai prime contractor and parallel specialist providers. Require written capability disclosure for each work package and named subcontractors/labs where capability is not in-house.
6. Do not disclose confidential CAD or grant design authority before a non-confidential capability screen, NDA/IP terms and explicit founder approval.
7. Do not authorize purchasing, fabrication, battery assembly, charging, energizing, powered movement or EVT until the relevant technical gates and separate written founder approval are complete.

### 14.2 Camera privacy acceptance — mandatory

The camera count is not assumed by this package. Once the actual camera BOM is selected, assign a unique camera ID to every image-capturing camera. The acceptance denominator is the actual installed camera count; each camera must independently pass all checks below:

- One dedicated manual physical lens shutter physically blocks that camera's lens.
- The shutter can only be opened by the owner directly at the device.
- One independent hardware capture-inhibit path blocks capture even if application software requests it.
- CLOSED, UNKNOWN and FAULT states fail closed. No frames may enter AI/perception, recording, storage, network transmission or remote viewing.
- Attempts to override or reopen via AI, application, firmware command, voice, automation, remote operator or network must fail.
- Reboot/power-cycle and sensor disconnection must not silently enable capture.
- Record camera ID, shutter ID, inhibit channel, firmware/hardware revision, test setup, instrument/software version, raw result hashes, reviewer and date.

No overall privacy PASS is permitted unless every installed camera passes. A missing camera record, shared shutter, software-only inhibit or uncertain state is a FAIL/HOLD.

### 14.3 Factory fallback and specialist coverage

No single factory is presumed to cover every discipline. The preferred arrangement is one accountable Thai prime contractor plus named specialists and independent laboratories for gaps. Synergy Technology is the preferred first non-confidential capability-screen candidate, subject to the Section 13.1 evidence request. DMIC Lab is a parallel one-off prototype engineering candidate. GPV Thailand remains an alternate integrated EMS/mechanics candidate, subject to project-specific Thailand execution and complete non-China supply-chain proof. Benchmark Korat, Forth EMS and Fullstack Robotics remain specialist/alternative leads, not approved providers. If the prime cannot perform a work package in-house, it must identify the subcontractor, scope, site, competence, accreditation (where applicable), data/IP flow and price separately. If no qualified provider can be verified, the affected gate remains HOLD; do not lower the acceptance criterion or silently accept a partial service.



## 15. Independent Thai testing and engineering specialists — research leads only

These are additional specialist routes to cover gaps that a single prime contractor may not have in-house. Public capability information is not proof that a particular AI HOME test is within the provider's current accredited scope, available at the desired scale, or commercially accepted. Before appointment, request the current accreditation certificate and scope, named site, method/standard, sample conditions, raw-data/report format, schedule and itemized quotation. No provider has been contacted or appointed.

| Provider | Publicly evidenced capability relevant to AI HOME | Best-fit work package to ask about | Limit / verification required |
|---|---|---|---|
| **PTEC — Electrical and Electronic Products Testing Center, NSTDA** | PTEC advertises Robot & IoT testing under ISO/IEC 17025; public NSTDA sources describe EMC, product safety, battery, machinery and environmental testing. | First independent test-lab enquiry for robot/IoT electrical safety, EMC, selected functional/performance and sensor/communications tests. | Obtain the exact current ISO/IEC 17025 scope and confirm the requested service-robot/mobile-robot test method, safety standard, E-stop and camera privacy test capability. Robot testing page: https://www.nstda.or.th/nac/2026/exhibition/toolsu06/ ; services: https://www.nstda.or.th/en/national-quality-infrastructure.html |
| **SGS Thailand** | Public EV/battery testing offer covers cells, modules and packs, including UN 38.3, lifecycle, safety/misuse, environmental and EMC tests; its laboratory service pages also list mechanical, metallurgical, endurance, vibration and calibration capabilities. | Battery pack/cell provenance-linked testing, vibration/shock/environmental testing, mechanical material tests and selected EMC. | Confirm which Thai site performs each method, whether the test is in its accredited scope, and whether the proposed AI HOME pack voltage/chemistry/size is accepted. https://www.sgs.com/en-th/services/ev-bev-and-phev-testing ; https://www.sgs.com/en-th/services/laboratory-testing-services |
| **TÜV SÜD Thailand** | Public Thailand laboratory pages describe battery safety/performance/durability, UN 38.3, IEC 62133/62619 and EV battery/components testing; the EV battery/components lab states ISO 17025 accreditation. | Independent battery safety and durability test route; ask separately about mechanical and electrical product test scope. | Confirm exact Thai site, current accreditation schedule, battery category limits and whether the selected AI HOME pack is in scope. https://www.tuvsud.com/th-th/about-us/tuv-sud-in-thailand/lab-capabilities/ev-battery-and-components-lab-english-version ; https://www.tuvsud.com/th-th/about-us/tuv-sud-ibp/lab-capabilities/level-1/battery-lab |
| **Eurofins Product Service (Thailand)** | Public company page lists electrical safety, EMC and energy-efficiency testing for electrical/electronic products and ISO/IEC 17025 testing accreditation. | Electrical safety, EMC and selected household-electronics conformity pre-assessment after design freeze. | Verify current certificate and exact product/standard scope; do not assume this lab covers robot mechanical or functional safety. https://location.eurofins.com/en/ele/eurofins-product-service-thailand-co-ltd |
| **Thai-German Institute (TGI)** | Public service page describes engineering/material-property analysis, product testing and ISO/IEC 17025 laboratory capability. | Material coupons, mechanical properties and selected product/material testing that support FEA inputs and verification. | Confirm the exact test method and accreditation scope; TGI is not assumed to provide the complete robot FEA or safety assessment. https://www.tgi.or.th/materialeng |
| **AIT Advanced Robotics Laboratory** | Public research page describes robot mechanism/controller research and development, prototype building and testing. | Research collaboration or specialist review for mobility, controls, robot test scenarios and simulation. | Academic/research capability only; external commercial access, independent accreditation and formal product certification are not established. https://ise.ait.ac.th/?page_id=16 |

### 15.1 Recommended split of responsibility

- **Prime contractor:** accountable for source intake, integrated CAD/DFMA, assembly, as-built traceability and coordinating the prototype work packages.
- **PTEC:** first independent enquiry for the robot/IoT and electrical/electronic test scope.
- **SGS or TÜV SÜD:** select one suitable battery test route only after exact chemistry, cell/pack manufacturer and ratings are known; do not duplicate costly test programmes without a standards-based reason.
- **Eurofins:** additional electrical safety/EMC option where PTEC's current scope or schedule is insufficient.
- **TGI / qualified engineering analyst:** material-property testing and analysis support where needed; FEA must still be performed and independently reviewed by a competent analyst using controlled geometry, materials and load cases.
- **AIT:** optional technical research collaboration, not a substitute for accredited testing or engineering sign-off.

A prime contractor may not claim that the project is fully verified merely because it coordinates a laboratory. Each test report must identify the exact sample configuration, test method, acceptance criteria, instruments, calibration status, raw results, deviations and responsible reviewer. If no provider confirms the required scope, preserve HOLD and record the gap; do not relax the requirement.



### 15.2 FEA and thermal-analysis specialists

The remaining FEA gap can be addressed through a qualified analysis provider once the native CAD, material properties, load cases, joint/contact definitions and duty cycle are controlled. These are engineering-service candidates, not accredited product-safety laboratories:

| Provider | Public capability | Proposed AI HOME scope | Required qualification before appointment |
|---|---|---|---|
| **NSTDA NFED — Fabrication and Engineering Service Division** | Official NSTDA service page lists structural strength/fatigue life, CFD, heat transfer and vibration analysis, plus engineering prototype services. | First FEA/CAE capability enquiry; ask whether they can handle small mobile-robot chassis, wheel mounts, camera/shutter brackets, thermal/electrical enclosure interfaces and prototype iteration. | Named professional engineer/analyst, relevant product case studies, solver/version, mesh convergence, material-data provenance, boundary conditions, validation/correlation plan and itemized scope. https://www.nstda.or.th/nfed/product-design-and-development/ |
| **Design Through Simulation Co., Ltd. (DTSim)** | Publicly offers outsourced CAE services and engineering consulting using finite-element expertise. | Independent structural/thermal simulation option if NFED cannot cover the exact scope or schedule. | Verify the actual analyst and solver, deliverables, validation evidence, peer review and ownership of native model/report. https://www.dtsim.com/new/services/ |
| **NRP / NRP Engineering Simulation** | Publicly lists structural/mechanical integrity, nonlinear contact/material behavior, fatigue/fracture and design verification services; located in Pathum Thani. | Focused mechanical FEA and contact/fatigue review after actual component interfaces are available. | Confirm the legal entity, analyst credentials, relevant small-robot/product references, solver/model validation, scope, price and IP/data handling. https://www.nrp.co.th/ |

**FEA acceptance is not a software screenshot.** Require the controlled CAD revision and hash, material certificate/datasheet, mesh statistics and convergence study, loads/constraints/contact assumptions, solver settings/version, stress/strain/displacement/factor-of-safety outputs, sensitivity checks, limitations, independent engineering review and correlation against a suitable physical test. No provider is selected and no FEA has been performed.



### 13.8 Additional mechanical prototype and robotics integration leads — research only

These candidates were added after a further public-capability search. Their public pages describe relevant capabilities, but none has been contacted, audited, quoted, appointed or approved. Treat all capacity, quality, ownership, origin and certification statements as unverified until original evidence is reviewed.

| Candidate | Publicly described capability | Best AI HOME role to screen | Important limitation / mandatory verification |
|---|---|---|---|
| **EMT Prototype / East Made Technology Co., Ltd.** — Samut Prakan | Official pages describe one-piece/no-MOQ prototype services, industrial 3D printing (SLA/MJF/SLS/FDM/DLP/metal SLM), 3/4/5-axis CNC, turning, wire-cut/EDM, sheet-metal laser/bending/welding and engineering design/reverse engineering. | **Preferred mechanical prototype subcontractor candidate** for chassis panels, brackets, mounts, service covers, fixtures and dimensional first-article inspection. It may complement Synergy's electronics/box-build capability. | Obtain exact process/site capability, material certificates and non-China origin for every supplied material and sub-tier, metrology/calibration, tolerances achievable on the actual geometry, customer IP/NDA terms, CAD ownership and anonymized sample inspection reports. It is not evidenced as a complete electrical/robot-system prime. Official sources: https://emtprototype.com/ ; https://emtprototype.com/processes/cnc ; https://emtprototype.com/services/3d-printing |
| **Simathai Automation Co., Ltd.** — Nakhon Ratchasima | Official site describes multidisciplinary mechanical/electrical/mechatronics engineering, custom machine design and fabrication, PLC/HMI/PC-based control, vision integration, testing and after-sales support; the site lists a Korat address. | **Local Korat mechatronics and test-fixture candidate** for controlled mechanical-electrical integration, low-risk bench fixtures and engineering support, if it confirms product-prototype capability. | Public DBD-derived directories show a recently registered company profile classified primarily as industrial electrical installation, while website marketing describes automation-machine design/build. Confirm the exact contracting legal entity, whether the predecessor/related entity owns the machinery and staff, audited machine-building references, insurance, factory licence, site, and who performs mechanical fabrication. Do not infer company size or capacity from the website. Official: https://www.simathai.com/en ; public registration reference: https://www.dataforthai.com/company/0305567004769 |
| **CT Asia Robotics Co., Ltd.** — Bangkok | Official company material documents Thai-developed Dinsaw service-robot prototypes and deployments, autonomous navigation, robot/system integration and healthcare service robotics. | **Optional independent service-robot architecture / integration review**, particularly mobility, human-facing operation and field-service lessons. | Not currently recommended as the manufacturing prime. Its public elderly-care robot model includes camera/video and cloud/care-service functions that must not be copied into AI HOME. Any discussion must preserve no face recognition, no remote camera viewing, dedicated physical shutter and independent hardware capture-inhibit per camera, local-first data handling and PUI89 source/design authority. Confirm willingness to provide a vendor-neutral review without proprietary lock-in. Official: https://www.dinsaw.com/?dinsaw_view=company |
| **Nippon Kikai Engineering (NKE)** — Bangkok / Korat / Chonburi coverage | Official pages describe 100% Thai system integration, mechanical/electrical/software design, 3D simulation, custom machine build/trial with customer parts, installation and support. | **Alternate mechatronics integrator** if Simathai cannot meet the scope or independent review is needed. | It is an industrial automation system integrator, not proven as a small home-robot OEM. Confirm one-off prototype willingness, in-house vs subcontracted fabrication, IP/source handover, exact legal entity/site and non-China sourcing. Official: https://www.nipponkikai.com/automation?lang=en |

### 13.9 Recommended practical supplier architecture — conditional, not appointed

**Best currently evidenced arrangement for capability screening (not a supplier award):**

1. **Accountable prime candidate — Synergy Technology Co., Ltd.** Owns the project-level manufacturing interface, PCBA, harness/box-build, electronics traceability, integration planning, assembly records and coordination of named specialists. It must explicitly confirm whether the Pathum Thani site can perform mechanical chassis/drive fabrication in-house. If not, it must disclose and accept responsibility for the named mechanical subcontractor and its site.
2. **Mechanical prototype candidate — EMT Prototype.** Screen for actual one-piece chassis/brackets/enclosures, precision interfaces, material certificates, metrology, first-article inspection and as-built dimensional report. It is a subcontractor candidate only; do not let it alter the product master CAD.
3. **Local Korat integration candidate — Simathai Automation.** Screen as an optional local mechatronics/test-fixture partner. Use only if the exact legal entity, staff, equipment, references, insurance and scope are verified. It does not replace an independent safety laboratory.
4. **Independent robotics reviewer — CT Asia Robotics or NKE.** Select at most one for a narrow, vendor-neutral architecture review if it materially fills a demonstrated gap. Do not transfer AI HOME source, product design authority or camera/cloud architecture.
5. **Independent test and analysis providers — PTEC, SGS/TÜV SÜD, Eurofins, TGI and a qualified FEA analyst** as listed in Sections 15.1–15.2. Use only the tests actually required by the frozen design and verify current site-specific accredited scope.

**Fallback if Synergy cannot accept prime accountability:** compare GPV Thailand (subject to a binding Thailand-only/non-China supply-chain commitment) against a split prime arrangement led by a verified Thai mechanical/mechatronics integrator with Synergy as EMS/PCBA subcontractor. Do not award the role based on marketing claims. A split arrangement is preferable to forcing one factory to perform a discipline it cannot evidence.

**Mandatory non-confidential screen questions for every candidate:** (a) exact contracting entity and actual work site; (b) IN-HOUSE / SUBCONTRACTED / NOT AVAILABLE per work package; (c) one-off EVT support; (d) named engineering lead and competency; (e) customer ownership of all native CAD, drawings, source, tooling and test data; (f) no substitution without written PUI89 approval; (g) complete manufacturer/site/COO/ownership and sub-tier traceability with no China-origin/control; (h) ability to work from PUI89-controlled design without taking design authority; (i) sample anonymized DFM, first-article, inspection and as-built records; (j) zero-cost capability screening before any separate paid scope. Any answer not evidenced remains HOLD.



### 14.4 Automated release-artifact inventory

The repository now includes `cad/ai_home_v0_2/audit_cad_release_artifacts.py`. It inventories repository-owned release artifacts, records SHA-256 and file size for each discovered file, and returns exit code 2 with `HOLD` when a required category is missing. Required categories are native FreeCAD master (`.FCStd`), STEP/STP exports, STL meshes, editable DXF drawings, controlled PDF drawings, KiCad schematic and KiCad PCB source.

**Current exact repository-tree inventory at commit `dadfa98ee54a29af39b0058e826baf71cdc13981` (before adding this audit utility):** 0 files in each of the seven required categories. The Git tree contained 165 tracked files and no `.FCStd`, STEP/STP, STL, DXF, PDF, `.kicad_sch` or `.kicad_pcb` artifacts. This is an explicit absence finding, not a claim that no earlier untracked/local files exist.

The audit utility is designed to make this gap reproducible on GitHub Actions. File presence will only change the status to `PRESENT_REQUIRES_TECHNICAL_VALIDATION`; it will never return a manufacturing-release PASS. Native FreeCAD recompute/reopen, drawing/model checks, actual supplier evidence, electrical review, physical tests and founder release authorization remain separate gates.

