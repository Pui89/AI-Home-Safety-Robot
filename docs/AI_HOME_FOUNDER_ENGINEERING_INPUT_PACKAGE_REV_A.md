# PUI89 AI HOME — Founder Engineering Input Package, Prototype Rev A

**Document ID:** P89-AH-FEIP-001  
**Revision:** A — Founder-side engineering input baseline  
**Date:** 29 December 2026  
**Product:** AI HOME Safety Robot — first physical prototype, quantity 1  
**Project owner:** PUI89 Independent AI & Robotics Initiative  
**Status:** WORKING ENGINEERING INPUT / NOT DESIGN FROZEN / NOT AUTHORISATION TO PROCURE, ENERGISE OR DRIVE

## 0. Purpose and cost-control rule

This document defines the work PUI89's Founder can prepare with GPT and free tools before paying the single accountable Main Contractor. It is a companion to, not a replacement for, the existing controlled engineering documents or **P89-AH-RFQ-001 — First Prototype Factory RFQ & Turnkey Build Package Rev A**.

The objective is to reduce paid contractor hours and avoid paying twice for product conception, requirements writing, architecture, preliminary CAD, software scaffolding, test planning and document preparation. The contractor must review and professionally verify Founder inputs, complete production-intent engineering, fabricate, integrate, physically test and hand over one prototype.

**Cost optimisation is mandatory; safety, quality, traceability, IP ownership and the zero-China-origin / zero-China-control rule are not negotiable.** Do not purchase parts, commission tooling, energise the complete robot or perform unrestricted mobility on the strength of this document.

## 1. Founder / Main Contractor responsibility boundary

| Work package | Founder + GPT preparation | Main Contractor accountable output |
|---|---|---|
| Product definition | Product intent, use cases, requirements, constraints, priorities and acceptance intent | Requirements review, feasibility, Technical Query closure and controlled requirements baseline |
| System architecture | Functional blocks, interfaces, data/control boundaries and privacy/security requirements | Detailed system architecture, interface control document and design verification |
| Mechanical | Envelope, layout concept, serviceability, mass targets, CAD concept and DFMA goals | Checked production-intent native CAD, STEP, 2D drawings, tolerances, materials, structural calculations and physical fit |
| Electrical / power | Power-domain concept, operating/runtime targets, protection requirements and interface requirements | Schematics, PCB/harness, calculations, battery/BMS/charger design, protection implementation and pre-power evidence |
| Sensors / signal / RF | Sensor function matrix, coverage requirements, privacy constraints, signal/data contracts and RF use cases | Exact devices, datasheets, mounting, calibration, antenna/RF design, coexistence and physical verification |
| AI / software | Software architecture, deterministic contracts, non-actuating AI logic, tests, evaluation criteria and documentation | Hardware drivers, firmware, deployment integration, ROS 2/device integration and reproducible system verification |
| BOM / sourcing | BOM schema, sourcing policy, candidate research and evidence review | Exact manufacturer/MPN/site/material/COO BOM, quotations, traceability and approved sourcing evidence |
| Safety / verification | Hazard/use-case analysis, FMEA draft, test plans, acceptance matrix and failure tracking | Qualified engineering review, risk controls, calibrated physical testing, NCR/corrective action and signed reports |
| Manufacturing / service | Requirements for QC, traceability, maintenance, spares, repair access and handover | Process plan, work instructions, QC, inspection, serial/lot traceability, service documents and complete handover |

Founder does not certify structural, electrical, battery, RF/EMC or mobility safety. Main Contractor remains accountable for all engineering and subcontracted work and must identify qualified personnel for specialist review.

## 2. Controlled product baseline

Values below are project targets or references, not verified prototype measurements or approved production tolerances.

| Parameter | Controlled baseline | Status / treatment |
|---|---|---|
| Product | Four-wheel indoor home-safety awareness robot | Product scope; not a certified life-safety system |
| External envelope | W 250–280 mm × D 300–330 mm × H 300–350 mm | Target; detailed CAD and environment checks required |
| Existing Rev A CAD reference | 270 × 320 × 304 mm; approx. 6.0 kg; nominal ground-clearance reference 33.5 mm | Reference only; not independently re-measured or physically built |
| Complete mass | 4–6 kg target; 10 kg absolute design ceiling | Mass ledger and measured CG required |
| Mobility | Four-wheel indoor platform | Drive/stop baseline currently FAIL; no unrestricted mobility |
| Payload | TBD | Do not invent; derive from structure, traction, braking and stability |
| Floor coverage | 150 m² per floor is a design/qualification target | Must be demonstrated on surveyed physical floor; no claim yet |
| Runtime | Preliminary minimum target 2 hours mixed duty | Power-budget inputs are null; not demonstrated |
| Privacy | No face recognition or identity inference; owner-operated physical camera shutter | Requirement exists; mechanical/firmware implementation and verification remain open |
| Operation | One robot per floor; no stairs or lift traversal | Keep in baseline |
| Essential safety | E-stop, motor disable, cliff/edge, bumper, battery and fault safe-state protections | Independent hardware behaviour must be engineered and tested |

The robot must not be represented as a certified smoke/fire/CO/gas alarm, medical device, emergency responder, security guard or guaranteed life-safety system. It does not chase, touch, restrain or physically intervene with people.

## 3. Founder-side engineering inputs

### 3.1 Product requirements and operating scenarios

Founder prepares and controls:
- Product Requirements Specification (PRS) with unique requirement IDs, rationale, priority, verification method and status.
- Operating Design Domain: indoor surfaces, thresholds, lighting, room/corridor constraints, connectivity assumptions, people/pets and prohibited environments.
- Use cases: owner-authorised observation, supervised patrol, zone awareness, qualified event detection, local/user alert, pause/stop, recovery and maintenance.
- Explicit non-goals and safe limitations, including no stairs, no identity recognition and no certified life-safety claims.
- User permission, local/offline operation, data minimisation, retention/deletion, camera shutter and cybersecurity requirements.
- Requirement-to-design-to-test traceability.

**Current state:** product intent, several constraints and privacy/safety requirements are documented across the README, unified engineering standard, physical shutter requirement, 12-domain matrix and factory RFQ. A single fully reconciled PRS with every requirement assigned a verification method is not yet evidenced as complete.

### 3.2 System architecture and interfaces

Founder prepares:
- System context and block diagrams.
- Mechanical/electrical/software/sensor/RF boundaries.
- Power domains: battery/BMS, motor, compute, sensors, safety and charging.
- Data path: sensor driver → validation/calibration/time → canonical observation → perception/fusion → safety review → human-readable alert.
- Control boundary: AI/model outputs cannot directly command actuators or override independent safety.
- Interface Control Document (ICD) skeleton for connector, pinout, voltage, current, bus, rate, timing, frame, calibration, fault detection and safe state.
- Startup, shutdown, degraded mode, fault recovery and service access concepts.

**Current state:** unified architecture and sensor/signal ICD templates exist. Exact device interfaces, pinouts, electrical ratings, mounting transforms, calibration and radio details remain HOLD because exact devices are not selected and verified.

### 3.3 Mechanical concept and CAD

Founder prepares:
- Controlled envelope and coordinate/datum convention (mm; X forward, Y left, Z up).
- Concept assembly layout, subsystem keep-out zones and service access.
- Parametric FreeCAD concept model, part naming and revision discipline.
- Preliminary mass budget and CG ledger with source for every item.
- DFMA intent: minimum unique parts, standard fasteners, modular replaceable assemblies, accessible wiring and battery isolation.
- Drawing/checklist templates and CAD-to-BOM reconciliation.

Main Contractor must produce and check:
- Complete native parametric assembly and component hierarchy.
- STEP export reopened and checked against native CAD.
- Dimensioned 2D drawings (PDF/DXF), tolerances/GD&T where justified, material/process/finish callouts.
- Interference, tolerance stack-up, cable routing, wheel/floor contact, service access and assembly sequence.
- Structural, wheel-load, stability, fastener/joint and enclosure calculations.
- Verified mass properties and measured CG on the unpowered assembly.

**Current state:** a Rev A concept reference exists, but production-intent assembly, released drawings, verified materials, tolerance analysis, structural validation and physical fit are not complete. The 28 CAD object/part records previously mentioned are not proof of a complete purchased BOM.

### 3.4 Electrical, battery and power

Founder prepares:
- Power-tree requirements and load categories.
- Runtime and power-budget calculator inputs schema.
- Requirements for fusing, overcurrent/short-circuit, reverse polarity, thermal monitoring, isolation, E-stop and safe charging.
- Electrical ICD and evidence checklist.

Main Contractor must supply exact circuit design, schematics, PCB/harness as required, wire/connector sizing, continuous/peak/stall/inrush calculations, grounding, insulation/clearance review, battery cell/pack, BMS, charger, fuses, thermal design and test evidence.

**Current state:** power/thermal JSON is a template with null values for battery, loads and thermal inputs. No runtime or thermal result is valid yet. Do not fill missing values with guesses or choose a battery before the load and safety requirements are resolved.

### 3.5 Sensors, signal, compute and AI

Founder prepares:
- Sensor-to-function matrix with minimum necessary modalities.
- Field-of-view, range, blind-zone, occlusion and environmental requirements.
- Camera privacy shutter behaviour and fail-closed semantics.
- Canonical observation schema, timestamps, frame IDs, calibration, health, uncertainty and provenance.
- Software module architecture, resource/latency budgets and non-actuating boundaries.
- AI evaluation protocol: task definition, data rights, train/validation/test separation, leakage checks, false positives/negatives, OOD and abstention.
- RF use cases and security requirements without selecting unverified radio hardware.

Main Contractor must verify exact sensor/compute/radio part numbers, datasheets, device drivers, electrical compatibility, placement, antenna, calibration, clock sync, EMC/coexistence and physical performance.

**Current state:** candidate sensor catalogue and software scaffolds exist; exact hardware, device drivers, ROS 2 runtime integration, measured coverage, RF tests and end-to-end physical performance remain NOT VERIFIED.

### 3.6 BOM, provenance and cost

Founder owns the sourcing policy and approval decision. Contractor must deliver the actual itemised BOM.

Every BOM line must include:
- unique line ID, subsystem, description, quantity and unit;
- actual manufacturer and exact MPN/model/revision;
- material grade/composition and manufacturing process;
- actual country of origin and manufacturing site;
- upstream origin for critical materials/subassemblies;
- ownership/beneficial-control screening evidence;
- datasheet, licence/rights, lifecycle status and approved substitute policy;
- unit price, extended price, lead time, supplier quotation and evidence source;
- mass, electrical/mechanical interface, inspection and criticality;
- SHA-256 or controlled evidence reference where applicable.

**Zero-China rule:** no China-origin part, material, subassembly, manufacturing input or equipment; no China-based ownership/control/beneficial control/JV/strategic manufacturing partner. Distributor ship-from location and brand headquarters are not proof of origin. Unknown, mixed or unverifiable origin/control = HOLD. No unapproved substitutions.

**Current state:** sourcing policy and BOM templates exist, but exact approved manufacturer/MPN/COO/site evidence is not complete. Candidate lists are not approved BOMs.

### 3.7 Safety, testing and release

Founder prepares:
- Requirement verification matrix and test-case drafts.
- Hazard log/FMEA draft and risk-control traceability.
- Software unit/contract/regression tests and evaluation scripts.
- Factory acceptance test (FAT) and handover acceptance checklist.
- Failure/NCR log with root cause, corrective action, retest and evidence links.

Main Contractor supplies qualified engineering review, calibrated test equipment, controlled fixtures, raw physical measurements, reports and signed disposition.

**Current critical baseline from the 12-domain matrix:**
- Q01 Mechanical strength — NOT TESTED.
- Q02 Stability/CG — WAITING FOR DATA.
- Q03 Drive/collision distance — FAIL; critical blocker.
- Q04 Battery/BMS — NOT TESTED.
- Q05 Electrical safety — NOT TESTED.
- Q06 Electronics — NOT TESTED.
- Q07 AI — NOT TESTED.
- Q08 Wi-Fi/RF — NOT TESTED.
- Q09 Sensors — NOT TESTED.
- Q10 Durability — NOT TESTED.
- Q11 Manufacturing/QC — WAITING FOR DATA.
- Q12 Regulations — PENDING ASSESSMENT.

No battery energisation before Gate C written acceptance. No controlled mobility before Q03 closure and Gate E approval. No production or market release is authorised.

## 4. Cost-down rules for a one-unit prototype

The contractor must quote a technically responsible minimum-cost configuration and identify savings separately from safety-critical requirements.

Preferred cost controls:
1. Reuse the existing Founder requirements, architecture, software scaffolds, CAD concept and test documentation after review; do not rebill for recreating them without a documented engineering reason.
2. Use standard commercially available components and fasteners where exact MPN, compatibility, origin and safety evidence pass.
3. Use modular subassemblies and minimise unique part count and custom machining.
4. Consider 3D printing or simple sheet/plate fabrication for suitable non-safety-critical low-volume enclosure/bracket parts after material/process review.
5. Defer injection moulds, cosmetic tooling, production automation and volume-only processes.
6. Use off-the-shelf compute/sensor modules if interfaces, lifecycle, rights, origin, thermal and safety fit are verified.
7. Avoid a custom PCB unless the contractor demonstrates that a standard module cannot meet the requirements or that a custom PCB reduces total verified cost/risk.
8. Build and test mechanical/electrical subsystems in stages; do not buy all components before Gate A/B approval.
9. Quote NRE, engineering, parts, fabrication, assembly, test, tooling, subcontracting, freight/tax and warranty separately.
10. Require written approval for changes, substitutions, tooling and extra work before costs are incurred.

Never reduce safety interlocks, battery protection, braking/stop performance, material integrity, inspection, traceability or required tests to reach a price target. No target prototype price is invented in this document.

## 5. Founder work remaining before contractor award

| ID | Founder deliverable | Current baseline | Completion evidence |
|---|---|---|---|
| F-01 | Consolidated PRS | Partially documented across existing records | One controlled requirement register with IDs and verification methods |
| F-02 | Use cases / ODD / exclusions | Partially documented | Approved scenario and boundary table |
| F-03 | System architecture + ICD index | Architecture and ICD templates exist | Reconciled diagrams and interface owner/status matrix |
| F-04 | Mechanical concept baseline | Rev A reference exists | Native source, assembly tree, dimensions, mass/CG assumptions and open issues reconciled |
| F-05 | Power architecture requirements | Template exists; values null | Power-domain diagram and exact vendor/measurement input plan |
| F-06 | Sensor/signal requirements | Candidate register exists | Minimum sensor set, function mapping, coverage requirements and HOLD fields |
| F-07 | AI/software verification plan | Scaffolds and focused evidence exist | Requirements-linked tests, reproducible instructions and clear unrun boundaries |
| F-08 | BOM/provenance control | Policy and placeholders exist | Line-level evidence register; no guessed MPN/COO |
| F-09 | Safety/FMEA and verification matrix | 12-domain matrix and physical test plan exist | Requirement-linked hazards, controls, acceptance criteria and responsible reviewer |
| F-10 | Factory commercial/contract controls | RFQ Rev A exists | Quote comparison template, IP/source handover, change control, warranty and payment gates |
| F-11 | Final input-package audit | This document establishes structure | Cross-document consistency, no duplicate/conflicting revisions, open-item register |

These are Founder preparation deliverables. Items requiring vendor data, professional engineering calculations, physical measurements or legal advice remain contractor/specialist inputs, not tasks to be fabricated by GPT.

## 6. Main Contractor proposal and payment controls

Require one prime contractor to provide:
- acceptance/exception against each RFQ scope and this input package;
- gap review of Founder-supplied materials and a priced list of only necessary engineering completion;
- itemised cost and labour by discipline, with Founder work reuse explicitly identified;
- at least one cost-optimised option and a clear explanation of every trade-off;
- exact BOM candidates and origin/control evidence before procurement;
- named accountable engineering lead and specialist qualifications;
- subcontractor list and facility/manufacturing locations;
- stage schedule with dependencies and long-lead items;
- design review and gate-based acceptance criteria;
- warranty, rework, spare parts, maintenance and final source-file handover.

Payments should be linked to accepted deliverables:
- M0: scope, team, plan, risks and Technical Query register.
- M1: reviewed requirements, architecture, preliminary CAD, calculations and BOM evidence.
- M2: complete design package and written design-freeze approval.
- M3: unpowered mechanical prototype and measured dimensional/mass/CG report.
- M4: electrical/battery pre-power package and written energisation approval.
- M5: restrained subsystem verification and fault reports.
- M6: controlled mobility only after Q03 closure and written approval.
- M7: integrated prototype, complete evidence, source files and service handover.

No deposit or procurement commitment should be made before contractor identity, ownership/control, scope, IP terms, deliverables, acceptance criteria, change control and payment protections are reviewed.

## 7. Source-of-truth documents

This package is an index and Founder-side work boundary. The detailed technical authority remains in the existing source documents:
- `docs/AI_HOME_FIRST_PROTOTYPE_FACTORY_RFQ_AND_BUILD_PACKAGE_REV_A.md` — P89-AH-RFQ-001, prime-contractor scope and factory gates.
- `docs/AI_HOME_FOUNDER_PRODUCT_REQUIREMENTS_SPEC_REV_A.md` — consolidated Founder PRS and 32 requirement IDs; all remain PROPOSED / NOT VERIFIED.
- `tools/validate_ai_home_founder_package.py` and `tests/test_ai_home_founder_package.py` — structural consistency validator and regression tests for this Founder package.
- `docs/AI_HOME_UNIFIED_ENGINEERING_CAD_SIGNAL_INTEGRATION_V1.0.md` — system, CAD, signal, AI, software, sourcing and verification standard.
- `docs/AI_HOME_12_DOMAIN_QUALIFICATION_RELEASE_MATRIX_V1.0.md` — current qualification and stop-test status.
- `docs/AI_HOME_SENSOR_SIGNAL_ICD_AND_CAMERA_PLACEMENT_V1.0.md` and matching JSON registers — candidate sensors and signal interface placeholders.
- `config/ai_home_power_thermal_budget_v1.json` — power/thermal input template; currently null/TEMPLATE_HOLD.
- `docs/AI_HOME_PHYSICAL_END_TO_END_QUALIFICATION_PLAN_V1.0.md` — physical qualification procedures; no physical results claimed.
- `docs/requirements/AI_HOME_PHYSICAL_PRIVACY_SHUTTER_V1.md` — owner-operated physical camera shutter requirement.
- `docs/AI_HOME_OFFLINE_VERIFICATION_TOOLS_V1.0.md` — local verification instructions without GitHub Actions.

If sources conflict, do not silently overwrite. Raise a controlled Technical Query, record the source/revision and obtain Founder disposition.

## 8. Release statement

This package is a Founder-side engineering input and cost-control document only. It is not a production design, approved BOM, supplier approval, safety certification, physical test report, purchase order, factory award or manufacturing authorisation.

**Current decision:**
- Founder engineering preparation: CONTINUE.
- Main Contractor feasibility/design review: may be requested under the existing RFQ after PUI89 approval.
- Procurement/fabrication: HOLD pending approved design, BOM and written gates.
- Battery energisation: HOLD pending Gate C.
- Powered mobility: HOLD pending Q03 closure and Gate E.
- Production, certification and market release: NOT AUTHORISED.

**Controlling principle:** Founder defines the product and retains design authority; GPT helps prepare, inspect and verify the information; the Main Contractor is accountable for production-intent engineering, safe fabrication, physical verification and complete handover.
