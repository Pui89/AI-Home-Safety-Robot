# PUI89 AI HOME — GPT Engineering Master & Physical Prototype Build Handoff

**Document ID:** P89-AIHOME-ENG-HO-001  
**Controlled file:** `docs/PUI89_AI_HOME_FACTORY_ENGINEERING_HANDOFF_V1.0.md` (existing single source of truth; updated in place)  
**Version:** 1.5
**Last revised:** 31 December 2026  
**Issued:** 29 December 2026  
**Status:** GPT engineering/documentation execution baseline; physical prototype build remains HOLD  
**Product:** PUI89 AI HOME — AI Home Assistant Robot

## 1. Binding responsibility decision

**GPT/PUI89 performs and owns all product engineering and all work that can be completed digitally. The factory's scope is limited to physically building one prototype from the complete, approved GPT/PUI89 design-release package.**

The factory is not the product engineering department, CAD designer, electrical/mechanical design house, AI integrator, sourcing decision-maker or product design authority. Do not quote, assign or transfer those design responsibilities to the factory.

### 1.1 GPT/PUI89 — complete digital engineering and documentation owner

GPT/PUI89 is responsible for the complete product-development workstream, including:

1. Product requirements, use cases, operating design domain, system architecture and interface control.
2. Mechanical engineering, mechanical architecture, parametric 3D CAD, assemblies, 2D drawings, tolerances and service access.
3. Electrical/electronic engineering: power architecture, schematics, PCB design specifications, harness drawings, pinouts, protection, grounding and electrical interface definitions.
4. Embedded software, firmware architecture, application software, AI architecture, model/runtime evaluation, perception logic and system/software integration.
5. Component research, exact manufacturer/MPN candidate selection, datasheet review, technical comparison, sourcing research, supplier due diligence and Non-China provenance assessment.
6. Master BOM, approved-vendor/candidate register, cost/mass ledger, lifecycle and obsolescence review.
7. Manufacturing engineering: fabrication drawings, material/process specifications, tolerances, joining/fastening definitions, tooling/fixture concepts, process sequence and inspection characteristics.
8. Assembly architecture, exploded views, assembly sequence, work instructions, wiring/connection instructions and service procedures.
9. Engineering calculations, simulation, software verification, risk analysis, safety architecture, cybersecurity/privacy design and evidence review.
10. Complete test strategy: verification matrix, procedures, setups, instruments, calibration needs, acceptance limits, fault injection, data templates and retest rules.
11. Analysis of factory measurements, physical test data, defects, deviations and as-built records; disposition recommendations and controlled design changes.
12. Final documentation configuration, revision/checksum manifest, acceptance review and technical handover package.

GPT/PUI89 must not claim that a physical operation has been performed merely because its procedure, drawing, simulation or test plan has been produced.

### 1.2 Factory — physical prototype builder only

The selected factory/contractor is responsible only for physical execution against the approved release package:

- Receive and inspect the released drawings, BOM, materials and build instructions; raise a technical query if anything is missing or contradictory.
- Purchase/receive only the exact parts and materials expressly approved for the prototype, from the approved supplier and manufacturing site, after written G2 authorization and purchase approval.
- Physically fabricate the specified parts using the approved materials and processes.
- Physically assemble and wire one prototype according to GPT/PUI89 work instructions.
- Perform incoming, in-process and final physical inspections.
- Execute the specified physical test procedures using suitable calibrated equipment; preserve and return raw data, logs, photographs/video where permitted, failures and retest records.
- Record actual manufacturer, MPN, lot/serial, country/site of manufacture, supplier, process, deviations and as-built configuration.
- Deliver the one physical prototype and the as-built evidence/records requested in the release package.

The factory may explain manufacturing constraints and submit technical queries or proposed deviations. It must not create or own substitute product designs, independently choose components, change CAD/BOM/materials/software/models/suppliers/processes, or waive a test. Every proposed change requires an engineering impact assessment and written Founder approval through the controlled ECN process.

**Physical fabrication, assembly, purchasing and physical test execution cannot be performed by GPT.** These are the only categories in the above workflow that require the factory or another authorised physical operator. GPT/PUI89 remains responsible for the engineering definition, instructions, criteria and evidence review.

## 2. Contract model and limits

Engage one accountable physical prototype-build contractor for one integrated AI HOME prototype. The contractor may use disclosed sub-tier fabricators for physical operations but remains accountable for their workmanship, quality, traceability, schedule, safety and delivery.

The factory quotation must cover the physical prototype build scope only: approved materials/components, fabrication, physical assembly, physical inspection/testing, packaging/delivery and agreed as-built records. Do not charge or scope the factory as the owner of product architecture, CAD creation, electrical design, mechanical design, AI/software integration, BOM engineering or sourcing decisions; those are GPT/PUI89 deliverables.

This document is an engineering-controlled build handoff framework, not a purchase order, manufacturing release, certification, production authorisation or permission to start procurement/fabrication. External issue, supplier contact, purchase, disclosure of proprietary CAD and physical build require separate Founder approval.

## 3. Controlled product definition and evidence boundary

| Parameter | Current controlled input | Status |
|---|---:|---|
| Product revision | Rev X1 | Engineering baseline |
| Width | 270 mm | Provisional owner target |
| Depth | 320 mm | Provisional owner target |
| Height | 304 mm | Provisional owner target |
| Complete mass | 4–6 kg | Owner target; not verified |
| Maximum complete mass | 10 kg | Design ceiling; not verified |
| Mobility | Four-wheel indoor robot | Requirement; detailed topology TBD |
| Payload | TBD | HOLD pending structural/traction/braking/stability analysis |
| Face identification | Prohibited | Binding product constraint |
| Camera privacy | Physical opaque hand-operated shutter and independent capture inhibit if camera is used | Design requirement; implementation unverified |
| Supply chain | Strict Non-China origin and ownership/control policy | Evidence required for every installed item |

The geometry baseline is controlled by [GEO-DCN-001](AI_HOME_GEOMETRY_BASELINE_DECISION_GEO-DCN-001.md). The 270 × 320 × 304 mm envelope is a provisional owner target, not a frozen or validated product envelope. Historical R05 geometry is reference-only and must not be used for fabrication.

### 3.1 Existing GPT-authored CAD evidence

The current GPT-authored CAD increment 0.2 contains one reference-envelope solid only:
- one valid STEP B-rep solid;
- bounding box 270 × 320 × 304 mm;
- X/Y centred and floor datum Z=0;
- STEP round-trip and exact volume/datum checks passed;
- local CAD regression tests: 9/9 passed.

It is not a chassis, enclosure, wheel/drive assembly or component-level manufacturing package. No internal dimensions or component geometry have been guessed. Chassis, shell, wheel topology, motors/gearboxes/brakes, battery/BMS, compute, sensors, camera shutter, harness, fasteners, materials, tolerances, payload and mounting interfaces remain TBD/HOLD.

FreeCAD is not installed in the GPT authoring runtime. GitHub Actions Run #40 did execute the native FreeCAD macro and generated `AI_HOME_REV_X1_NATIVE_ASSEMBLY_HOLD.FCStd`; this is a HOLD evidence document, not a complete native product assembly. No approved native product assembly is claimed. No component fit, interference, clearance, tolerance stack, material, mass/CoG, wheel load, stability, structural, braking, E-stop, electrical, battery, thermal, mobility, manufacturability or physical-safety validation is claimed.

See [GPT-authored CAD increment 0.2](../cad/ai_home_rev_x1_cad_v0_2/README.md), [CAD model content register](../cad/ai_home_rev_x1_cad_v0_2/CAD_MODEL_CONTENT_REGISTER.csv), [CAD ownership boundary](../cad/ai_home_rev_x1_cad_v0_2/CAD_OWNERSHIP_AND_FACTORY_BOUNDARY.md) and [CAD validation report](../cad/ai_home_rev_x1_cad_v0_2/output/AI_HOME_REV_X1_CAD_VALIDATION_REPORT.json).

### 3.2 Software and AI evidence boundary

GitHub Actions Full Fast Track Run #57 (tested head `1d6e4285aa02e37ad60add3df56074301cca0499`) completed successfully across all three jobs: 69 repository Python unit tests and 24 CadQuery/evidence-gate tests passed (93 automated tests total); reference drawing validation passed. Repository hygiene audit scanned 154 files with zero errors and zero warnings; the lightweight security baseline found no high-confidence secret patterns or workflow-hardening warnings. Native FreeCAD generated the HOLD document, and a second independent FreeCAD process reopened it and verified the document groups, 270 × 320 × 304 mm reference envelope and HOLD properties. Reopen report: `reopen_verification_passed=true`, `verified_in_separate_freecad_process=true`, `document_object_count=4`, `component_group_object_count=0`, `verified_component_count=0`, `manufacturing_approved=false`, `release=HOLD_NOT_FOR_MANUFACTURE`. CadQuery and FreeCAD now use the same strict provenance gate for exact MPN, datasheet, STEP source, lot/site COO, ownership/control chain and PUI89 Founder approval metadata; production paths reject test fixtures. Artifact: https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52986430550/artifacts/18338088331. Run: https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52986430550

Shared AI Core model candidates remain subject to provenance/licence review. No unapproved model weights or inference results are represented as validated. Camera/sensor selection, compute, antenna/radio, motor/gearbox/wheel configuration and installed component locations remain GPT/PUI89 engineering decisions supported by official evidence and written approval.

## 4. GPT-owned engineering work packages

All work packages below are owned and produced by GPT/PUI89. The factory is not the author or approver of these deliverables.

### WP-01 — Requirements and systems engineering
- Product requirements specification and requirement IDs.
- Use-case priority, operating design domain, exclusions and environmental assumptions.
- System architecture, subsystem boundaries, interface-control document and requirements traceability.
- Hazard log, risk controls, assumptions, decision register and open technical-query register.

### WP-02 — Mechanical engineering and CAD
- Parametric native CAD master, assembly tree, part models and controlled neutral exports.
- Dimensioned 2D drawings, datums, fits, tolerances, material/finish specifications and critical characteristics.
- Chassis, enclosure, wheel/drive mounts, guards, service access and cable-routing geometry based only on verified inputs.
- Exploded views, assembly sequence, fastener/joint definitions and CAD-to-BOM reconciliation.
- Mass properties, load paths, structural calculations and analysis models with explicit assumptions.

### WP-03 — Electrical, electronics, battery and power
- System power tree, rail budgets and operating/fault-current calculations.
- Schematics, PCB design files/specifications, harness drawings, connector pinouts and wire specifications.
- Fusing, isolation, reverse-polarity, overcurrent, short-circuit, undervoltage and charging-interlock architecture.
- Exact battery/cell/pack, BMS and charger research with datasheets, dimensional interfaces, thermal limits and provenance requirements.
- Electrical design review and bench-test procedures.

### WP-04 — Drive, mobility and mechanical analysis
- Drive topology trade study; no motor count, wheel size or layout assumed without evidence.
- Exact wheel, motor, gearbox, encoder, driver and bearing candidates with official drawings and MPNs.
- Torque, speed, duty, current, efficiency, thermal, stopping-distance and load calculations.
- Installed mass ledger, component coordinates, CoG, wheel reactions, stability and payload-case analysis.
- Manual recovery, floor transition, contact and serviceability requirements.

### WP-05 — Sensors, compute, AI and signal interfaces
- Sensor-to-use-case matrix and justification for every sensor.
- Compute and sensor candidates, interface/power/thermal budgets and official datasheet review.
- Local-first software and AI architecture, model/runtime dependency register and offline behaviour.
- Signal/antenna/radio interface definitions where wireless links are used: frequency, protocol, antenna, location, connectors, cable loss, EMC and link-loss behaviour.
- Model/data provenance, licence, privacy, cybersecurity and software bill of materials (SBOM).
- No face identification; no unapproved China-origin model/weights, compute, hardware, cloud or platform dependency.

### WP-06 — Safety, privacy and cybersecurity
- Hazard analysis and risk-control traceability for collision, pinch/crush, tipping, entanglement, electrical, battery, charging, thermal, fire, maintenance, transport, privacy and foreseeable misuse.
- Deterministic safety-state machine, E-stop interface/circuit, watchdog, motor inhibit and fault-injection strategy.
- Physical camera shutter and independent hardware capture inhibit design if imaging hardware is included.
- Threat model, access control, secure update/recovery, logging and dependency review.
- Demonstration that AI/advisory functions cannot override deterministic safety controls.

### WP-07 — BOM, sourcing research and Non-China due diligence
For every proposed BOM line, GPT/PUI89 records and reviews:
- exact manufacturer legal name, exact MPN/revision, official product page, datasheet and dimensioned drawing;
- quantity, unit mass, material/grade, finish, lifecycle and safety approvals;
- actual country/site of manufacture for the supplied item/lot and COO/lot/serial evidence requirements;
- subassembly, material, process and sub-tier origin evidence;
- manufacturer ownership, ultimate beneficial ownership/control, parent/subsidiary, JV and strategic-partner screening;
- distributor identity separately from the actual manufacturer and manufacturing site;
- firmware/software/model/cloud/compute/platform dependencies and their origin/control;
- price evidence, lead time, MOQ, warranty, alternatives and end-of-life risk.

**Non-China policy is mandatory:** no Chinese shareholders, beneficial ownership/control, joint ventures or strategic partners; no China-origin parts, materials, subassemblies, equipment, machines, tools or production inputs; no China-origin models/weights, cloud, compute, hardware, sensors or platform dependencies. Unknown, conflicting or unsupported evidence = HOLD / NOT VERIFIED. Brand nationality, seller address or distributor location is not proof of origin.

GPT/PUI89 performs research and technical qualification. The factory may physically order only the exact approved items from the approved supplier/site after G2 and separate purchase authorisation. The factory must not substitute a source or part.

### WP-08 — Manufacturing engineering and factory build instructions (GPT-owned)
- Fabrication drawings, material specifications, process constraints and workmanship requirements.
- Process sequence, fixture/tooling concepts, critical-to-quality characteristics and inspection plan.
- Assembly work instructions, torque values only where supported by released data, harness/crimp/connector instructions and ESD requirements.
- Incoming/in-process/final inspection templates, build traveller, serial/lot traceability and nonconformance process.
- DFM questions are reviewed by GPT/PUI89; factory feedback is a technical input, not a transfer of design ownership.

### WP-09 — Verification, testing and acceptance (GPT-owned test design)
GPT/PUI89 defines every verification method, setup, equipment requirement, calibration requirement, configuration, acceptance limit, data template and retest rule before testing. This includes:
- electrical, battery/BMS, charger, thermal, watchdog, E-stop and communications-loss procedures;
- controlled mobility, turning, stopping, floor transitions, stability, obstacle/contact and manual recovery procedures;
- sensor, AI, uncertainty, false-alarm/missed-event, privacy, local/offline and fault-response procedures;
- runtime, cleaning, connector retention, service access, replacement and repeated start/stop procedures.

The factory physically executes approved tests, records actual conditions and raw measurements, and returns the complete evidence. GPT/PUI89 analyses results, evaluates acceptance, records failures and recommends corrective actions. Numeric limits must be justified and approved before a test; they must not be invented after observing results.

### WP-10 — Technical handover (GPT-owned compilation and acceptance)
GPT/PUI89 compiles and controls the final handover package:
- native CAD, STEP, drawings, schematics, harness files, BOM and revision/checksum manifest;
- firmware/application source, build instructions, dependency lockfiles, SBOM and model/configuration provenance;
- calculations, simulation inputs/results, risk register, test procedures, raw results and reports;
- factory-provided as-built configuration, serial/lot/COO evidence, inspection records, deviations/NCR/TQ/ECN history and calibration records;
- assembly, operation, charging, maintenance, fault recovery, service and spare-parts manuals;
- known limitations, open defects, warranty/support records and handover acceptance checklist.

The factory supplies the physical prototype and the factual as-built/inspection/test records. GPT/PUI89 integrates, audits and controls the technical handover dossier.

## 5. Factory physical-work instructions

The factory shall:
1. Confirm receipt and revision of the approved build package.
2. Raise a technical query for any missing, conflicting or ambiguous input; do not guess.
3. Obtain written permission before ordering any approved BOM line.
4. Verify received items against exact MPN, supplier, site, lot and origin evidence.
5. Fabricate and assemble one prototype strictly to the released configuration.
6. Record all dimensions, lots, serials, process steps, inspections and deviations.
7. Execute only the GPT/PUI89-approved physical test procedures.
8. Stop work on any safety issue, provenance gap, nonconformance or unapproved change.
9. Deliver the physical prototype, raw evidence, as-built redlines and records.

The factory is not asked to create the design, choose components, write firmware/AI, invent acceptance criteria or close engineering gaps on PUI89's behalf.

## 6. Milestone and acceptance gates

| Gate | GPT/PUI89 output or decision | Factory activity permitted after gate |
|---|---|---|
| G0 — Requirements | GPT prepares requirements, ODD, architecture, hazard log and open-input register; Founder approves scope | No physical work; may provide capability/quotation information only if separately authorised |
| G1 — Engineering design | GPT prepares CAD, drawings, electrical/mechanical design, software/AI architecture, calculations, draft BOM and test plan | Review package for buildability and raise TQs only |
| G2 — Build readiness | GPT closes design inputs, BOM/MPN/datasheet/origin evidence, materials/processes, inspection/test plans and acceptance limits; Founder issues written build and purchase authorisation | Purchase approved items and fabricate/assemble one prototype |
| G3 — Physical build | GPT controls configuration and resolves TQs/ECNs | Fabricate, assemble, inspect and submit build records |
| G4 — Bench verification | GPT defines procedures and reviews evidence | Execute approved bench tests; return raw data |
| G5 — Integrated physical verification | GPT defines mobility/AI/sensor/safety tests and evaluates results | Execute supervised physical tests and return raw data |
| G6 — Handover | GPT compiles and audits the complete technical handover; Founder accepts or rejects | Deliver prototype, as-built records, raw evidence and agreed training |

A failed gate stops dependent work. No procurement or fabrication before written G2 authorisation. No production scale-up, unattended operation, customer deployment or certification claim is authorised by acceptance of one prototype.

## 7. Cost and manufacturing approach for one prototype

The target is the lowest technically responsible cost for one prototype without reducing safety, material integrity, traceability, test coverage or required performance.

GPT/PUI89 reduces cost through standard catalogue components with evidence, simple manufacturable geometry, minimal custom tooling, local/non-China physical processes, easy assembly/service and elimination of unjustified features. The factory quotes the physical build only, itemised into approved components/materials, fabrication, machining, PCBA/harness assembly if applicable, assembly, fixtures/tooling, physical inspection/testing, packaging, delivery, taxes and warranty/support.

No budget, purchase, debt, deposit or paid engagement is approved by this document. Any quote is informational until separately approved.

## 8. Factory capability response — physical build only

If and when external screening is authorised, the factory response should cover:
1. legal entity, ownership/control and actual physical build-site details;
2. disclosed subcontractors and suppliers for physical operations;
3. fabrication, machining, joining, wiring, assembly and inspection capabilities relevant to the released package;
4. equipment, measurement/calibration capability and quality controls;
5. examples of comparable prototypes physically built, with exact scope performed;
6. Non-China ownership, manufacturing-site, supplier and production-input evidence;
7. physical build schedule, itemised physical-build quotation, delivery, warranty and service;
8. ability to follow PUI89 drawings, instructions, test procedures and ECN controls.

No external contact or supplier engagement is authorised by this document.

## 9. Stop-work, configuration and change control

- GPT/PUI89 is the sole product design authority; the factory is the physical prototype builder.
- Do not infer a manufacturing dimension from an illustrative image or reference envelope.
- Do not fabricate from historical R05 geometry.
- No silent redraw, redesign, scaling, substitution or change to CAD, BOM, MPN, material, supplier, manufacturing site, process, firmware, model or test configuration.
- All proposed changes require a formal TQ/ECN, engineering impact assessment and written Founder approval before implementation.
- No purchase, procurement, fabrication or assembly before written G2 and separate purchase approval.
- Unknown, conflicting or unsupported origin is HOLD.
- A safety-critical failure, unknown state, missing evidence or unapproved deviation is a stop condition.
- Preserve failed tests and negative results; never delete or relabel them as passes.

## 10. Controlled references

- [GPT-authored AI HOME Rev X1 CAD increment 0.2](../cad/ai_home_rev_x1_cad_v0_2/README.md)
- [CAD model content register](../cad/ai_home_rev_x1_cad_v0_2/CAD_MODEL_CONTENT_REGISTER.csv)
- [CAD ownership and factory boundary](../cad/ai_home_rev_x1_cad_v0_2/CAD_OWNERSHIP_AND_FACTORY_BOUNDARY.md)
- [Compressed STEP envelope reference](../cad/ai_home_rev_x1_cad_v0_2/output/AI_HOME_REV_X1_OWNER_TARGET_ENVELOPE_REFERENCE_ONLY.step.gz)
- [CAD geometry validation report](../cad/ai_home_rev_x1_cad_v0_2/output/AI_HOME_REV_X1_CAD_VALIDATION_REPORT.json)
- [GPT CAD generator and regression tests](../cad/ai_home_rev_x1_cad_v0_2/build_ai_home_rev_x1_cad.py)
- [Geometry Baseline Decision GEO-DCN-001](AI_HOME_GEOMETRY_BASELINE_DECISION_GEO-DCN-001.md)
- [Rev X1 Engineering Interface Register](AI_HOME_REV_X1_ENGINEERING_INTERFACE_REGISTER_V1.0.md)
- [Rev X1 BOM Research Register](AI_HOME_REV_X1_BOM_RESEARCH_REGISTER_V1.0.md)
- [Component & Supplier Provenance Research Dossier](AI_HOME_REV_X1_COMPONENT_RESEARCH_CANDIDATES_20261231.md)
- [Engineering Gap Closure Register](AI_HOME_REV_X1_ENGINEERING_GAP_CLOSURE_REGISTER_20261231.md)
- [Rev X1 CAD and Analysis Gate Plan](AI_HOME_REV_X1_CAD_AND_ANALYSIS_GATE_PLAN_V1.0.md)
- [Rev X1 Automated Test Report](AI_HOME_REV_X1_AUTOMATED_TEST_REPORT_20261229.md)
- [First Product Parallel Execution Plan](AI_HOME_FIRST_PRODUCT_PARALLEL_EXECUTION_PLAN_V1.0.md)
- [Thai Build-Team & Manufacturer Screening Standard](AI_HOME_BUILD_TEAM_AND_MANUFACTURER_SCREENING_V1.0.md)
- [Internal Layout and Mass Budget](AI_HOME_INTERNAL_LAYOUT_AND_MASS_BUDGET.md)
- [Power, Battery and Five-Sense Engineering Baseline](AI_HOME_POWER_AND_FIVE_SENSE_ENGINEERING_BASELINE.md)
- [Home/Away Privacy and Sensor Architecture](AI_HOME_HOME_AWAY_PRIVACY_AND_SENSOR_ARCHITECTURE_V1.0.md)

## 11. Document control and release statement

PUI89 is an independent founder-led initiative. This document does not represent a registered company, manufacturing authorisation, certification, product readiness or purchase commitment.

**Current status:** GPT/PUI89 engineering ownership and factory physical-build-only scope are defined. The current CAD is a reference envelope, not a complete build-to-print package. Component BOM, detailed CAD/ECAD, native FreeCAD assembly, design verification and G2 remain incomplete/HOLD.

**Current build decision: HOLD.** No external sending, supplier contact, purchase, procurement, fabrication, assembly or physical testing is authorised until the relevant written approvals are issued. The factory's only future role is to build the one physical prototype from the complete GPT/PUI89-approved release package.


## 11. Factory candidate desk-screen status — updated 31 December 2026

The best current prime-contractor lead remains AIR-QC Co., Ltd. (Rayong) for apparent one-roof mechanical/electrical/automation integration. ANCA Manufacturing Solutions (Rayong) is a strong additional lead for precision fabrication, welding, assembly and QC. NKE is a Thai system-integrator alternative with a Nakhon Ratchasima branch. EVERCON publicly lists a matching Rayong address and telephone to AIR-QC; its legal/operating relationship is unverified, so it is not counted as an independent candidate. This is a research prioritisation only.

- AIR-QC: https://air-qc.co.th/about-us/ ; https://www.air-qc.co.th/our-services ; https://www.air-qc.co.th/manufacturing-process
- ANCA Manufacturing Solutions: https://manufacturing.anca.com/about/
- NKE: https://www.nipponkikai.com/automation?lang=en
- EVERCON: https://evercon.co.th/

No ownership/beneficial-control evidence, complete Non-China supply chain, current certificate scope, actual mobile-robot prototype capability, one-unit contract terms or willingness to accept PUI89's build-only boundary has been verified. No supplier has passed the hard gates. If a prime cannot cover every specialist process, it may propose disclosed and separately screened sub-tier builders; the prime remains accountable for physical quality and traceability. This does not permit the factory to take over product design or select/substitute parts. Do not contact, disclose controlled files, request quotations, purchase or authorise fabrication until the Founder explicitly approves the next external step.


## 12. Expanded factory due-diligence priorities — 31 December 2026

The Founder's first no-cost due-diligence candidate is **Synergy Technology Co., Ltd.** (96 Moo 1, Khlong Nueng, Khlong Luang, Pathum Thani 12120; legal entity 0105551074004). Public sources report 100% Thai ownership and describe PCB/PCBA, SMT/THT, embedded hardware/firmware, box-build, NPI prototype, testing and system integration. Sources: https://www.syntechnology.com/en/service/ ; https://www.syntechnology.com/en/about/ ; https://medicaldevices.oie.go.th/Company.aspx?cid=3537. This is a first candidate for free document review only, not a supplier approval or proof of complete mobile-robot build capability. Current ownership, certificates/scope, factory licence, sub-tier map, equipment/material/component COO, battery/drivetrain/E-stop/mobile safety capability and one-unit terms remain HOLD.

**Korat Matsushita Co., Ltd. (Sung Noen, Nakhon Ratchasima)** is added as a local mechanical fabrication/assembly lead. Its public company profile lists parent Matsushita Seisakusho (Japan), shareholders 65% Matsushita Seisakusho, 5% KANEMATSU KGK, 30% Thai shareholder, plus press/mold, welding, painting, sheet-metal, machining and assembly capabilities. Source: https://kmcthai.com/en/about/. Current legal ownership, all inputs' COO, certificates/scope and one-off prototype fit remain to be evidenced.

Additional research leads: TechLab Robotics (custom robotics, fabrication, panel assembly/testing; https://www.eriksen.co.th/index/supplier/detail/shop/1137.html), T.B.TECH (precision 5-axis CNC and prototype/assembly; https://tbtech.co.th/), ANT Robotics (industrial robotics/custom automation; https://www.antrobotics.in.th/en/performance), and A.I.Tech (industrial/warehouse automation and assembly/test; https://www.aitech.co.th/en). These are not selected, approved or contacted.

**Exclusions:** GPV/GPV Mechanics remains excluded by Founder instruction due to its China manufacturing footprint. EPower Corp is also excluded from the eligible shortlist because its own public materials describe manufacturing facilities in both China and Thailand (https://www.epowercorp.com/services). EVERCON is not counted independently from AIR-QC until its legal/operating relationship is clarified.

**Practical route:** Synergy first for no-cost electronics/box-build due diligence; AIR-QC as leading apparent mechanical/electrical prime-builder candidate; ANCA as precision fabrication/assembly alternative; Korat Matsushita as local mechanical sub-tier; NKE and other robotics integrators as secondary leads. If no one factory can cover all processes, use one accountable prime plus disclosed, independently screened sub-tiers. No external contact, CAD disclosure, RFQ, purchase or fabrication is authorised without Founder approval. PUI89 remains the sole product design authority.
