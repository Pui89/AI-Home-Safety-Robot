# PUI89 AI HOME — Integrated First Prototype Factory Handoff Package
**Document ID:** P89-HOME-EVT-HANDOFF-001  
**Revision:** A / 29 December 2026  
**Document owner:** PUI89 Founder / Design Authority  
**Procurement model:** One accountable Prime Contractor — Turnkey  
**Release status:** INTERNAL DRAFT — NOT ISSUED — NOT AN RFQ — NOT BUILD AUTHORISATION  
**Engineering maturity:** PRE-EVT / SOURCE CAD, BOM AND SAFETY CLOSURE HOLD

---

## 0. Release and use restriction

This is the controlled package cover and engineering scope for preparing one integrated AI HOME first prototype. It consolidates the existing Single Prime Contractor requirements; it does not replace or duplicate the existing RFQ document.

**Do not treat this package as authority to contact factories, request quotations, disclose proprietary CAD, sign an NDA, open a data room, onboard suppliers, purchase, pay a deposit, award a contract, fabricate, assemble, energise a battery, or run mobility tests.** It may be released externally only after the Founder explicitly approves a named recipient, exact package revision, disclosure scope and release purpose. Prototype procurement/fabrication requires a separate G4 written build authorisation after G0–G3 approval.

The present package is deliberately honest about unresolved design inputs. The contractor must not fill missing dimensions, parts, materials, ratings, tolerances or acceptance thresholds by assumption. Raise a Technical Query (TQ) and obtain written design-authority disposition.

## 1. Contract objective and accountability

Engage **one prime contractor** to deliver one integrated, supervised, indoor AI HOME engineering prototype and the complete evidence-backed handover. The prime may subcontract specialist work only with disclosure and approval of named critical subcontractors. The prime remains fully accountable for all interfaces, design integration, supplier/sub-tier control, fabrication, assembly, software/AI integration, verification, corrective action and handover.

PUI89 retains product requirements, design authority, change approval, supply-chain approval and final acceptance. The contractor is responsible for engineering means and methods, technical integrity, qualified personnel, safe facilities, accurate records and delivery against approved acceptance criteria.

The engagement is divided into:
- **Phase A — Engineering definition and closure:** requirements, ODD, architecture, native CAD, electrical/power, drive/stopping, safety, exact BOM candidates, sourcing evidence, drawings and DVP&R.
- **Phase B — Prototype build (G4 authorisation only):** approved procurement, fabrication, assembly, integration and as-built configuration for one prototype.
- **Phase C — EVT verification:** approved bench, guarded mobility, privacy, software, reliability and recovery tests; defects, corrective action and retest.
- **Phase D — Handover:** all editable sources, raw evidence, as-built BOM/configuration, maintenance/recovery, training and open-risk disposition.

The contractor must provide separate engineering-services, prototype material/fabrication, tooling, test and optional follow-on quotations. Do not bundle unknowns into a fixed-price manufacturing commitment.

## 2. Product intent and non-negotiable constraints

AI HOME is an indoor four-wheel home-awareness assistant concept. It reports selected observations, uncertainty and recommendations for resident review. It is not a certified alarm, emergency service, medical device, building inspector or autonomous home-protection system.

| Attribute | Controlled baseline | Status / rule |
|---|---|---|
| Use environment | Indoor residential floor; supervised operation | ODD not frozen; floor surfaces, thresholds, clutter, lighting and connectivity require definition |
| Mobility | Four wheels; one floor per unit; no stair climbing | Drive/support topology and movement envelope TBD |
| Nominal envelope | 270 × 320 × 304 mm (W × D × H) | Provisional target only; not a released drawing or tolerance |
| Complete mass | 4–6 kg target; 10 kg absolute design ceiling including battery and installed hardware | Not measured; payload TBD |
| Area planning | 150 m² per robot per accessible floor, calculated as ceil(floor area ÷ 150) independently per floor | Planning arithmetic only; 50/100/150 m² physical trials not run |
| Privacy | No face ID, face recognition, identity profiling or persistent cross-session identity | Mandatory |
| Camera | Manual opaque sliding cover; visible/tactile state; independent hardware capture inhibit; no motor/servo/remote/voice/AI opening | Physical implementation and tests not yet verified |
| Audio | Microphone state/control independent from camera shutter | Hardware implementation not yet verified |
| AI authority | Advisory only; no direct model-to-actuator path | Deterministic safety controller and hardware inhibit independent of AI |
| Life safety | Certified smoke/fire/CO/gas/electrical devices remain independent and primary | AI HOME must not disable, replace or delay them |
| Supply chain | Strict Non-China origin and ownership/control policy | Every BOM and sub-tier input requires evidence; unknown = HOLD |
| Cloud/compute | No China-origin models/weights, cloud/AI services, compute, hardware, sensors, software-platform dependencies or prohibited suppliers/partners | Exact dependency provenance and rights required |
| Commercial use | All software, model, data, CAD, firmware and dependency rights must permit intended commercial use | NC/ND/research-only/unclear rights are rejected or HOLD |

### Geometry discrepancy to resolve

The current controlled nominal owner target is 270 × 320 × 304 mm. The repository's Rev X1 STEP smoke-test artifact is one provisional bounding solid at 270 × 320 × 304 mm; it is **not** an assembly. Other current-main documentation records a Rev X2 exported STL at 270 × 320 × 262 mm, 42 mm below the nominal height. These artifacts are not interchangeable and do not establish which native source is authoritative. Resolve TQ-DIM-001, recover the actual native source and linked parts, issue a signed geometry decision, then regenerate and verify the complete CAD. Do not silently scale or stretch an export.

## 3. Existing source documents and package contents

The following are the source-of-truth documents available in the current AI HOME repository branch. The CSV registers in this folder are companion controls and do not supersede source documents.

| Source | Repository path | Use |
|---|---|---|
| Single Prime Contractor requirements v1.0 | `docs/engineering/PUI89_AI_HOME_SINGLE_PRIME_TURNKEY_REQUIREMENTS_V1.0.md` | Prime accountability, D-01…D-12 deliverables, G0–G6 gates and commercial controls |
| Pre-EVT integrated gate review | `docs/AI_HOME_PRE_EVT_INTEGRATED_ENGINEERING_GATE_REVIEW_2026-12-29.md` | Current technical maturity and blockers |
| Product requirements | `docs/PRODUCT_REQUIREMENTS.md` | 13 product requirements, product intent and controlled size/area rules |
| Safety/cybersecurity requirements | `docs/SAFETY_AND_CYBERSECURITY_REQUIREMENTS.md` | 9 safety and 10 cybersecurity requirements |
| CAD input closure register | `cad/ai_home_v0_2/CAD_INPUT_CLOSURE_REGISTER.csv` | 13 critical design-input blockers |
| Master BOM | `engineering/one-person-build/MASTER_BOM.csv` | 10 subsystem placeholders; none is an approved part |
| Assembly instance register | `engineering/one-person-build/ASSEMBLY_INSTANCE_REGISTER.csv` | 10 placeholders; none is a verified installed instance |
| Power and Five-Sense engineering baseline | `docs/AI_HOME_POWER_AND_FIVE_SENSE_ENGINEERING_BASELINE.md` | Power, sensor taxonomy, data contract and validation intent |
| Privacy and sensor architecture | `docs/AI_HOME_HOME_AWAY_PRIVACY_AND_SENSOR_ARCHITECTURE_V1.0.md` | Modes, privacy, sensor architecture and known limitations |
| Test and validation plan | `docs/TEST_AND_VALIDATION_PLAN.md` | Software tests and future bench-validation separation |
| Physical privacy requirements | `docs/PHYSICAL_PRIVACY_PROTECTION_REQUIREMENTS.md` | Physical privacy controls |
| CAD source intake / production CAD baseline | `docs/AI_HOME_R05_CAD_SOURCE_CONTROL_AND_28_PART_AUDIT_V1.0.md`; `cad/production-engineering/PRODUCTION_CAD_ENGINEERING_BASELINE_V1.1.md` | Native-source intake and CAD release rules |

### Controlled companion registers

- [Requirement-to-test traceability — 32 requirements](AI_HOME_REQUIREMENT_TO_TEST_TRACEABILITY_REV_A.csv)
- [Design Verification Plan & Report (DVP&R) — 58 proposed procedures](AI_HOME_DESIGN_VERIFICATION_PLAN_DVP_R_REV_A.csv)
- [Technical Query register — 33 open queries](AI_HOME_TECHNICAL_QUERY_REGISTER_REV_A.csv)
- [Factory document manifest](AI_HOME_FACTORY_DOCUMENT_MANIFEST_REV_A.csv)

All test statuses are NOT_RUN. These registers are plans and controls, not test results.

## 4. Prime contractor scope and deliverables

The prime must deliver each item in editable native form where a native source exists, plus neutral/open interchange exports and review PDFs. Each deliverable requires a unique ID, revision, author, checker, date, status, source hash, acceptance evidence and change history.

| Package | Minimum scope and deliverables | Acceptance evidence |
|---|---|---|
| D-01 Requirements / ODD | Confirmed use cases, environments, exclusions, hazards, privacy, human roles and measurable requirements | Approved PRS/ODD; all 32 requirements linked to design, test and acceptance |
| D-02 System architecture / ICD | Functional block diagram, mechanical/electrical/data/control interfaces, timing, states, failure responses, safety boundary | Reviewed ICD and interface compatibility matrix |
| D-03 Mechanical / CAD | Native master assembly, all linked parts, part IDs, STEP, dimensioned 2D drawings, materials, tolerances, datums, GD&T where justified, fasteners, guards, service access, cable routes | CAD opens from clean workspace; all links resolve; assembly/STEP/drawing/BOM reconciled; interference and tolerance checks recorded |
| D-04 Electrical / PCB / harness | Power tree, schematics, PCB native files, wiring diagrams, pinouts, wire gauge, connectors, fuses/protection, grounding/isolation, test points | ERC/DRC as applicable; rating and protection calculations; harness-to-BOM reconciliation; independent review |
| D-05 Battery / charging | Exact cell/pack, chemistry, BMS, charger, thermal sensors, protection, disconnect, dock interface and safe service procedure | Official datasheets, manufacturing-origin evidence, compatibility analysis, fault response and controlled test records |
| D-06 Mobility / stopping | Wheel/support geometry, motors, gearbox, drivers, encoders, brake/stop architecture, torque/current/thermal analysis, speed envelope and manual recovery | Exact MPN evidence; load/traction calculations; guarded simulation/bench stop evidence against frozen limits |
| D-07 Embedded / safety control | MCU/controller, watchdog, E-stop, motor inhibit, startup/shutdown, brownout, comms timeout, fault latch, recovery and logs | Source/build artifacts; deterministic state tests; no AI-to-actuator route; safety controller independence evidence |
| D-08 Sensors / AI | Minimum justified sensor set, exact part numbers, datasheets, FOV/range/accuracy, mounting, calibration, drivers, time sync, quality, uncertainty, local inference and privacy | Sensor ICD, source/driver inventory, calibration/health plan, synthetic and bench test evidence; unknown remains unknown |
| D-09 Complete BOM / provenance | Every manufactured and purchased part, raw material, PCB, cable, connector, fastener, tooling and sub-tier input | Machine-readable BOM reconciled to CAD and assembly; exact MPN/site/COO/ownership/rights and evidence per line |
| D-10 Manufacturing / assembly | DFM/DFA, process plan, fixtures, work instructions, torque schedule, traveller, inspection plan, QC checkpoints, NCR/TQ process | Controlled process documents and witnessed build/inspection record |
| D-11 Verification / validation | DVP&R, software/simulation/bench/physical test procedures, calibrated instruments, limits, raw data, defects, corrective actions and retests | Requirement coverage report and independently reviewable raw evidence |
| D-12 Prototype / handover | One as-built unit after G4, serial/lot records, native CAD, STEP, drawings, BOM, firmware/software, test data, maintenance/recovery, spares and training | Final manifest, SHA-256 checksums, clean open/rebuild verification, signed acceptance and open-risk list |

### Required CAD source package

1. Native master assembly and every linked native part; no screenshots-only or mesh-only delivery.
2. File inventory with relative paths, document/part IDs, revisions, units, author/checker/approver and SHA-256.
3. STEP export for every manufactured part and top-level assembly; export/reopen comparison of solid count, bounding boxes, volume and datums.
4. 2D manufacturing drawings with dimensions, datums, tolerances, material/grade, process, finish, critical features and inspection method.
5. Assembly tree and instance quantities; distinguish unique part definitions from installed instances and COTS items.
6. Interference, clearance, tolerance-stack, cable bend/access, service-removal and pinch-point reviews.
7. Verified mass properties and centre of gravity from component mass evidence and later physical measurement.
8. No invented material, wall thickness, fastener count, motor mount, wheelbase, tolerance or mounting location.

### Required electrical/power package

- System power block diagram and rail table with voltage, continuous/peak/startup/stall current, tolerance, sequencing and protection.
- Schematic source, PCB source, manufacturing outputs, BOM, design-rule reports and revision hashes.
- Battery/charger compatibility, BMS protections, isolation, fuse coordination, wire/connector sizing, thermal and short-circuit fault analysis.
- Power budget using measured/official component data; show operating modes and duty-cycle assumptions. Do not publish runtime before representative measurement.
- E-stop and motor inhibit must have a deterministic, independent hardware path. AI, ROS 2, network and cloud cannot override them.
- No energisation until G3 approval and separate G4 build/test authorisation.

### Required sensor, AI and software package

- Exact sensor inventory with modality, manufacturer, MPN, site/COO, field of view/range/accuracy, response/drift, mass, power, interface, calibration and limitations.
- Timestamped observation contract retaining observed time, receive time, sensor health, quality flags, uncertainty, provenance and privacy state.
- Explicit UNKNOWN/STALE/INVALID/CONFLICT handling; no fabricated confidence or false safe status.
- Local-first processing, no face ID, no persistent raw indoor video by default, separate camera shutter and microphone mute.
- Version-pinned OS, ROS 2 distribution, drivers, libraries, models, weights and licences; reproducible build and recovery.
- AI outputs remain advisory. Deterministic supervisor and physical protections own safety-critical decisions.

## 5. Non-China origin, ownership and rights — mandatory line-level evidence

No China-origin hardware, sensors, compute, model weights, cloud/AI service, software-platform dependency, raw materials, subassemblies, PCBs, cells, motors, wheels, cables, connectors, fasteners, tooling, machines or manufacturing inputs. No prohibited China-based ownership/beneficial control, parent control, JV or strategic partner in the prime, subcontractor or critical supplier chain.

For **every BOM line and relevant dependency**, supply:
- manufacturer legal name and exact MPN/revision;
- actual manufacturing site and country of origin, separately for subassemblies and critical silicon/cells where evidence exists;
- official datasheet and dated primary manufacturer source;
- material/grade, process, quantity and mass source;
- supplier and disclosed sub-tier identity;
- ownership/control and JV/strategic partnership declaration plus screening evidence;
- commercial-use rights/licence and software/model/data provenance as applicable;
- lifecycle/PCN/obsolescence, lead-time and dated price quotation;
- lot/serial traceability and inspection evidence.

A marketplace listing, reseller statement, brand nationality or shipping origin is not adequate proof of COO or manufacturing site. Conflicting, missing or unverified evidence = **HOLD / NOT APPROVED**. No substitution, factory transfer, process/material change or sub-tier change without prior written approval.

## 6. Design review and safety evidence

The prime must create and maintain hazard analysis, DFMEA/PFMEA as appropriate, safety requirements, threat model, risk controls, residual-risk decisions and a requirement-to-test matrix.

Minimum hazard coverage:
- unexpected movement, motor stall, runaway, communications loss, controller reset and failed stop;
- collision, pinch/shear, wheel entrapment, tipping, drop-off/stair approach, manual lifting/recovery;
- battery short/overcurrent/over/undervoltage, charging fault, overheating and isolation;
- electrical shock, wiring/connector overheating, grounding/isolation and EMC interference;
- sensor stale/invalid/contradictory readings, occlusion, drift, calibration loss and false confidence;
- camera shutter jam/removal, false position indication, capture-inhibit failure, unintended image persistence;
- microphone mute failure and camera/audio state confusion;
- malicious update, compromised dependency, credential leakage, remote command and network loss;
- material/environment exposure, cleaning, water/moisture, heat, dust and foreseeable misuse.

No hazardous testing in an occupied home. No uncontrolled stair, public-space or human-proximity mobility trials. No improvised mains wiring, battery abuse, short-circuit, puncture, open-flame or hazardous-gas testing. Test procedures, guarding, competent personnel, emergency response, calibrated instruments and acceptance thresholds must be approved before execution.

## 7. DVP&R execution rules

The companion DVP&R register defines 58 proposed procedures spanning software, simulation, CAD, mechanical, electrical, battery, thermal, EMC, privacy, cybersecurity, supply chain, area coverage and handover.

For each test:
1. Freeze objective, requirement IDs, exact build/software revision and test configuration.
2. State preconditions, equipment, instrument calibration, environmental conditions, operator and reviewer.
3. Define numeric/qualitative pass limits from the approved requirements, hazard analysis and manufacturer specifications **before** testing. Do not create limits after observing results.
4. Preserve raw logs, measurement files, images only where privacy-approved, calibration certificates, scripts, environment and SHA-256.
5. Record PASS / FAIL / BLOCKED / NOT RUN with deviations and evidence link. Never overwrite a failure with a later pass; link corrective action and retest.
6. Separate software-only, synthetic simulation, bench, HIL and physical evidence. One does not substitute for another.
7. Do not conduct movement or energised battery tests before their safety gates and separate written approval.

## 8. Current known blockers and technical-query closure

| Blocker | Current evidence | Required closure |
|---|---|---|
| Requirements / ODD | 13 product requirements proposed; safety/cyber requirements proposed | Freeze ODD, exclusions, use cases and acceptance criteria |
| CAD source | Native master assembly/linked source not found in inspected current-main tree | Recover source, hashes, linked files and authoritative revision |
| CAD input register | 13/13 critical inputs HOLD | Close each AIH-IN-001…013 with approved evidence |
| Geometry discrepancy | Rev X1 one-solid envelope STEP 270×320×304; Rev X2 STL reported 270×320×262 | Resolve TQ-DIM-001; do not modify by guess |
| BOM | 10/10 subsystem placeholders HOLD | Replace with exact evidence-backed part lines and traceable sub-tiers |
| Assembly register | 10/10 placeholders HOLD | Create real instance IDs/quantities only from approved CAD and build definition |
| Mobility | Drive topology, wheel dimensions, motors, braking and stopping limits unresolved | Architecture, load/torque/current/thermal calculations and stop design |
| Battery / electrical | Chemistry, pack, BMS, charger, rails, fuses, harness and PCB unresolved | Exact part evidence, schematics, calculations and safety review |
| Sensors / privacy | Candidate taxonomy only; exact sensors not selected | Minimum justified sensor set, mounting, calibration, origin and privacy design |
| Software / ROS 2 | Partial; no end-to-end hardware evidence | Pinned runtime, drivers, logs, reproducible build, HIL and fault handling |
| Mass / stability | Complete mass and CG unknown; payload TBD | Component mass budget, wheel reactions, stability calculations and prototype measurement |
| Safety / quality | Plans documented; physical safety tests not run | Hazard closure, approved test procedures and executed evidence |
| Area capacity | 150 m²/floor planning rule; 50/100/150 m² trials not run | Controlled coverage trials before any coverage claim |
| Regulatory | Target-market classification and applicable standards not assessed/approved | Competent market-specific regulatory assessment before release |

The companion TQ register contains 33 open queries: 13 CAD inputs, 10 BOM subsystem placeholders and 10 cross-cutting technical/commercial questions. All remain OPEN/HOLD until written disposition.

## 9. Gate-based acceptance and payment structure

No milestone is accepted solely because a file, drawing, prototype or invoice is delivered. Each payment milestone must correspond to a reviewed deliverable and written acceptance. Amounts, currency, taxes, review periods, warranty and liability must be negotiated in the eventual contract; this document invents none.

| Gate | Required submission | Acceptance authority | Payment rule |
|---|---|---|---|
| G0 — Requirements freeze | PRS/ODD, exclusions, hazard register, measurable requirements and traceability | PUI89 Design Authority | Only contractually agreed amount after written G0 acceptance |
| G1 — Architecture/design review | ICD, native CAD, calculations, interface matrix, risk review, preliminary DVP&R | PUI89 technical review | Hold unaccepted milestone; correction/review cycle defined in contract |
| G2 — Supply-chain clearance | Complete proposed BOM, manufacturers, exact MPNs, factory sites, COO, ownership and rights evidence | PUI89 sourcing/design authority | No purchase or substitution before written clearance |
| G3 — Safety/build readiness | Schematics, battery/BMS, E-stop/inhibit, fault states, safety case, guarded build/test plan | PUI89 safety/design authority | No energisation or fabrication authorisation implied |
| G4 — Prototype build authorisation | Final approved build package, itemised quote, named suppliers/subcontractors, schedule, risk and contract | Founder, explicit written approval | Only approved scope/budget may be procured or fabricated |
| G5 — EVT verification | As-built unit, raw tests, defects, corrective actions, retests and safety review | PUI89 acceptance authority | Holdback until agreed acceptance evidence is complete |
| G6 — Handover | Editable sources, as-built BOM/CAD/configuration, logs, manuals, spares, training and open-risk file | PUI89 acceptance authority | Final acceptance/payment per signed contract |

The prime must provide a proposed milestone schedule, cash-flow profile, itemised cost breakdown, contingency assumptions, NRE/tooling ownership, prototype quantity, lead times, warranty, service/spares and cancellation/exit terms. No deposits or non-refundable commitments are authorised by this package.

## 10. Required quotation format (to be populated only after external-release approval)

The prime quotation must separate:
- engineering/NRE by work package and named accountable lead;
- mechanical CAD/drawings/analysis;
- electrical/PCB/harness/battery engineering;
- software/firmware/ROS 2/AI integration;
- exact parts and materials by BOM line;
- tooling, fixtures and test equipment;
- fabrication, assembly and integration labour;
- bench, HIL and physical testing;
- certification/conformity work (if separately scoped; never imply achieved certification);
- shipping, taxes, duties, warranty, spares and after-sales support;
- assumptions, exclusions, dependencies, validity period, currency and payment schedule.

No invented target price, component cost, lead time or delivery date is to be inserted before supplier evidence and a defined scope exist.

## 11. Contractual controls required before award

- PUI89 design authority and prior written approval for requirements, changes, suppliers, sub-tier, sites, parts and substitutions.
- Prime's single-point responsibility, including subcontractor performance and flow-down of all safety, origin, rights, privacy and traceability obligations.
- Ownership/assignment and unrestricted access to paid-for native CAD, drawings, source code, firmware, scripts, test data and manufacturing records, subject to agreed background-IP schedule.
- Confidentiality, secure file transfer, least-privilege data access, no public portfolio disclosure without permission.
- Configuration control, SHA-256, backups, technical queries, nonconformance, corrective action and audit rights.
- Acceptance criteria, review periods, correction/retest obligations, milestone holdbacks and no deemed acceptance by silence.
- Warranty, defects, liability, insurance, workplace safety, IP infringement, data breach, product incident and recall cooperation terms reviewed by qualified counsel.
- Exit assistance, return/deletion of confidential files, source handover and subcontractor continuity provisions.

## 12. External release checklist

Every item must be PASS before this package is issued to a named factory/prime:
- [ ] Founder approves external release, named recipient and exact revision.
- [ ] G0 requirements and ODD frozen.
- [ ] Geometry discrepancy resolved and authoritative native CAD source verified.
- [ ] Complete CAD and drawing package reviewed and revision-hashed.
- [ ] All 13 critical CAD input rows closed.
- [ ] Complete part-level BOM and assembly instances reconciled.
- [ ] Every line passes Non-China origin, site, ownership/control and rights evidence.
- [ ] Mechanical mass/CG/stability, drive/braking/stopping and structural calculations reviewed.
- [ ] Electrical/power/battery/BMS/charger/thermal design reviewed.
- [ ] Sensor/compute/PCB/firmware interfaces and privacy controls reviewed.
- [ ] Hazard analysis, E-stop, motor inhibit and test safety plan reviewed.
- [ ] DVP&R thresholds, equipment, preconditions and acceptance authorities frozen.
- [ ] Commercial quotation template, budget envelope, milestones and contract terms approved.
- [ ] Data disclosure, IP/confidentiality and secure transfer scope approved.
- [ ] All open TQs dispositioned or explicitly accepted as contractor engineering tasks with no unsafe assumption.

**Current result: NOT PASS.** The package remains internal because the current source CAD, 13 CAD inputs, 10 BOM placeholders, mass/CG, drive/stopping, battery/electrical and safety evidence are not closed.

## 13. Required final handover structure

The prime must deliver one complete, checksummed handover tree, not scattered partial emails:

```text
AI_HOME_EVT_HANDOVER/
  00_RELEASE_MANIFEST/
  01_REQUIREMENTS_ODD_TRACEABILITY/
  02_SYSTEM_ARCHITECTURE_ICD/
  03_NATIVE_CAD_ASSEMBLY/
  04_STEP_EXPORTS/
  05_2D_MANUFACTURING_DRAWINGS/
  06_MECHANICAL_ANALYSIS/
  07_ELECTRICAL_PCB_HARNESS/
  08_BATTERY_BMS_CHARGER/
  09_SENSOR_COMPUTE_AI_SOFTWARE/
  10_FIRMWARE_SOURCE_BUILDS/
  11_BOM_ORIGIN_OWNERSHIP_RIGHTS/
  12_MANUFACTURING_DFMA_QC/
  13_HAZARD_SAFETY_CYBERSECURITY/
  14_DVPR_PROCEDURES_RAW_RESULTS/
  15_AS_BUILT_SERIAL_LOT_RECORDS/
  16_MAINTENANCE_RECOVERY_SPARES/
  17_TRAINING_ACCEPTANCE_OPEN_RISKS/
```

All source files must open from a clean workspace. Deliver machine-readable CSV/JSON registers, editable CAD/electrical/software sources, neutral exports, rendered review views where helpful, and original raw test evidence. PDF-only or screenshot-only delivery is not acceptable when editable source exists.

---


## 14. GPT pre-factory execution controls added — 2026-12-29

The existing controlled registers have been made more actionable without creating a replacement BOM or RFQ:

- `engineering/one-person-build/MASTER_BOM.csv` remains the sole Master BOM. It now includes mandatory fields for exact datasheet revision, manufacturing-site evidence, sub-tier and raw-material origin, beneficial ownership/control, lifecycle/PCN, dated quote, MOQ, lead time, COO document, supplier change-notification and approval. All ten subsystem rows remain placeholders and HOLD.
- `cad/ai_home_v0_2/CAD_INPUT_CLOSURE_REGISTER.csv` remains the sole CAD input register. Each of its 13 inputs now identifies P0/P1 priority, GPT pre-factory work, factory-only physical work, minimum closure evidence, prohibited assumptions and Founder cost-avoidance rationale. All 13 remain HOLD.
- `engineering/one-person-build/AI_HOME_ENGINEERING_CALCULATION_INPUT_REGISTER.csv` adds 30 evidence-controlled inputs for mass, geometry, mobility, drive, stopping, traction, battery, power, thermal, safety, stability, operating domain, privacy and sourcing. Every row is HOLD until its source evidence and review are complete.
- `tools/validate_ai_home_factory_package.py` now checks the 30-row calculation register, the expanded BOM provenance fields, the CAD GPT/factory work split and the fail-closed HOLD state.
- `tests/test_ai_home_factory_package.py` adds a regression test that rejects a calculation input falsely marked PASS.

These are engineering controls and work-definition improvements, not evidence that any part, dimension, calculation, supplier, COO or safety requirement has passed. GitHub Actions for implementation commit `170691d6007adf7437b46dcdd42668cf80cecea1` completed successfully: AI HOME Full Unit Test Suite, PUI89 Security Audit and PUI89 Automated Repository Quality Gate all reported SUCCESS. These are repository/software checks only and do not prove engineering or physical performance. No purchase, external release, energisation or fabrication is authorised.

## 15. Final disposition

**The integrated first-prototype factory handoff package is complete as an internally controlled draft, with its traceability, DVP&R, TQ, calculation-input, CAD-input, Master BOM, assembly and document-manifest registers indexed in [the documentation completion and control register](../AI_HOME_DOCUMENTATION_COMPLETION_AND_CONTROL_REGISTER_2026-12-29.md).** GitHub Actions software/repository checks passed for commit `170691d6007adf7437b46dcdd42668cf80cecea1`. The package remains NOT externally released and NOT approved for prototype manufacture. Technical closure remains blocked by source CAD/geometry, all 13 CAD inputs, all 10 BOM placeholders, all 30 calculation inputs, assembly instances, drive/stopping, battery/electrical, mass/CG/stability, sensors/privacy and safety evidence. Only after review and explicit Founder authorisation may a named prime contractor receive an approved release revision.
