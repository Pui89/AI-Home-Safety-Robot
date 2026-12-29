# PUI89 AI HOME — First Physical Product Parallel Execution Plan

**Document ID:** P89-HOME-EXEC-001  
**Version:** 1.1  
**Issued:** 26 December 2026  
**Status:** ACTIVE GPT-OWNED ENGINEERING BASELINE — not a manufacturing release  
**Priority:** First PUI89 product to reach a verified, working physical prototype  
**Applies to:** AI HOME hardware, embedded control, local software, AI/perception, manufacturing, supply chain, safety, quality and pilot readiness

## 1. Executive direction

PUI89 AI HOME is the first product to receive concentrated physical-product execution priority. The goal is to turn the current design and software foundations into a safe, serviceable, testable physical prototype as quickly as evidence and available resources allow.

PUI89 will screen the physical prototype builder for people who can **read and measure against released drawings, fabricate parts, wire systems to supplied schematics, assemble mechanisms to supplied instructions, diagnose build faults and demonstrate a working machine**. Product CAD and engineering design are GPT/PUI89 responsibilities, not factory staffing requirements.

All six PUI89 products remain active in the portfolio. This priority changes execution order; it does not cancel, rename or merge the other five products. Shared AI Core remains infrastructure, not an additional product.

**Speed rule:** run independent engineering workstreams in parallel, resolve interfaces early, and protect the critical path. Do not skip safety, origin, fit, test or evidence gates to claim speed.


## 1.1 Binding execution ownership — GPT engineers; factory builds

GPT/PUI89 owns and performs all digitally executable product-development work: requirements, architecture, mechanical/electrical engineering, CAD/ECAD, embedded software, AI integration, component research and sourcing qualification, BOM, manufacturing engineering, fabrication drawings, assembly instructions, simulations, test plans, acceptance criteria, analysis and technical handover documentation.

The factory is only the physical prototype builder. It purchases approved items after written authorisation, physically fabricates parts, assembles/wires one prototype, inspects it, executes GPT/PUI89-approved physical tests and returns raw evidence plus as-built records. It does not design the product, create CAD, engineer electrical/mechanical systems, integrate AI/software, select the BOM, decide suppliers or invent test criteria. Factory DFM feedback is a technical input for GPT/PUI89 to assess, not a transfer of design responsibility.

GPT cannot physically purchase, fabricate, assemble or operate physical test equipment. Those actions require an authorised physical operator; GPT/PUI89 remains responsible for the complete engineering definition, instructions, criteria, evidence analysis and design control.

## 2. Product definition and controlled targets

| Parameter | Current target / rule | Evidence status |
|---|---|---|
| Use | Supervised indoor four-wheel home assistant | Product direction |
| Width | 270 mm | Design target |
| Depth | 320 mm | Design target |
| Height | 304 mm | Design target |
| Complete mass | 4–6 kg including battery and all installed hardware | Design target |
| Maximum complete mass | 10 kg including battery and all installed hardware | Design ceiling, not a target |
| Payload | TBD after structural, traction, braking and stability calculations | NOT VERIFIED |
| Drive layout | Evaluate the lowest-risk, lowest-mass practical architecture; do not assume four powered wheels or omnidirectional drive | OPEN |
| Compute and sensors | Exact manufacturer, model, revision, datasheet, interfaces, lifecycle and origin must be evidenced | NOT SELECTED / NOT VERIFIED |
| Operating mode | Indoor, supervised, low speed during initial mobility validation | Proposed operating constraint |

The R05 reference geometry report in the PUI89 project library records 28 parts, 28 STEP exports and a measured envelope of 260 × 315 × 334 mm (historical R05; reference only). These are CAD/export and bounding-box facts only. They do not establish manufacturability, collision-free assembly, mass properties, strength, electrical safety, thermal performance, mobility or physical operation. The R05 report records zero verified manufacturer parts and zero verified non-China-origin parts. **Procurement remains HOLD.**

The R05 geometry report is a design input, not a released manufacturing package. Before factory handoff, the exact source revision, editable CAD, assembly structure, drawings, STEP files, tolerances and checksums must be consolidated into the controlled repository.

## 3. Parallel workstreams

Every stream starts immediately within its own evidence boundary. Each stream has an owner role, output, dependencies and a measurable exit condition. A person may cover more than one role only when competence and workload are evidenced.

| ID | Workstream | Start in parallel | Primary outputs | Exit condition |
|---|---|---|---|---|
| WS-01 | Product requirements & use-case freeze | Day 0 | PRS, operating design domain, use-case priority, out-of-scope list | No ambiguous primary use case; measurable requirements and owner approvals recorded |
| WS-02 | GPT-owned CAD, mechanical engineering & DFMA analysis | Day 0 | GPT-authored native CAD, assembly tree, drawings, tolerances, service access and DFM review criteria | CAD audit complete; interfaces and critical dimensions released for prototype engineering |
| WS-03 | GPT-owned manufacturing engineering & build instructions | Day 0 | Fabrication drawings, process/material specifications, fixture concepts, fastener strategy, assembly sequence and inspection points | Controlled physical-build package ready; factory only executes it |
| WS-04 | Electrical, power & battery architecture | Day 0 | Power tree, wiring diagram, fuse/protection architecture, battery/BMS/charger requirements | Exact candidates supported by datasheets and origin evidence; electrical review passed |
| WS-05 | Mobility, drive & stopping | Day 0 | Drive trade study, torque/current/load calculations, wheel selection, brake/stop strategy | Calculations reviewed; movement test safety case and acceptance limits defined |
| WS-06 | Embedded control & deterministic safety | Day 0 | MCU/control boundary, E-stop chain, watchdog, fault states, motor inhibit, logs | Fault-state design reviewed; no AI/cloud path can override stop/inhibit |
| WS-07 | Sensors, perception & local AI | Day 0 | Sensor-to-use-case matrix, compute budget, local inference plan, sensor health contract | Only justified sensors retained; model/data provenance and offline test plan documented |
| WS-08 | Privacy, cybersecurity & user experience | Day 0 | Physical camera shutter design, privacy states, local console flows, threat model | Privacy and security requirements testable; no face recognition or remote shutter opening |
| WS-09 | Non-China supply chain & procurement screening | Day 0 | Candidate part register, manufacturer/MPN, COO, manufacturing site, ownership/control evidence | Every proposed BOM line has traceable evidence or remains HOLD; no purchase on unknown origin |
| WS-10 | Physical prototype builder screening | Day 0 | Factory physical-process capability, inspection/calibration, traceability and Non-China evidence screen | Builder is capable of executing GPT/PUI89 drawings/instructions; no design scope transferred |
| WS-11 | Verification, reliability & quality | Day 0 | Requirement verification matrix, test procedures, calibration/equipment list, NCR/TQ process | Every critical requirement has method, conditions, limits and record template |
| WS-12 | Cost, serviceability & commercial readiness | Day 0 | Mass/cost ledger, make-buy analysis, repairability, spares and unit-cost model | Cost model distinguishes quotes, estimates and unknowns; no unsupported price claims |

### 3.1 Dependencies and integration cadence

- WS-01 defines the first narrow use case and operating conditions; it does not block preliminary work in the other streams.
- GPT/PUI89 owns WS-02 and WS-03. Factory capability feedback is collected only as physical-build input and returned to GPT/PUI89 for engineering disposition.
- WS-04, WS-05 and WS-06 jointly define safe power and mobility; no motor selection is final until torque, current, thermal and stopping requirements are checked.
- WS-07 consumes the approved compute, power, sensor and privacy interfaces; AI is not permitted to command safety-critical actuation.
- WS-08 reviews every imaging, audio, data-storage and remote-access path before physical capture is enabled.
- WS-09 screens each exact part, supplier, manufacturing site, sub-tier and ownership/control chain before procurement.
- WS-10 screens only physical prototype-build capability; it does not imply outreach, engagement, quotation or acceptance.
- WS-11 prepares test methods and acceptance limits before prototype testing; failed results remain recorded.
- WS-12 maintains cost and mass budgets as live engineering constraints, not as a reason to remove safety controls.

Run a short integration review at each major interface change. Record decisions, assumptions, blockers, owners, dates and evidence links in the repository. Do not create a parallel, conflicting source of truth.

## 4. Thai physical prototype builder: capability priority

The factory is screened for hands-on physical execution only. It does not need to supply a product architect, CAD designer, electrical/mechanical design engineer, AI engineer or sourcing engineer; GPT/PUI89 provides those engineering outputs.

Prioritise these practical build capabilities:
1. Fabrication/machining technician who can make parts to released drawings and material/process specifications.
2. Electrical/electronics assembly technician who can build and inspect harnesses, connectors and power wiring to supplied schematics/instructions.
3. Mechatronics/robotics assembly technician who can install motors, encoders, sensors and controllers at defined interfaces.
4. Assembly technician who can follow controlled work instructions, fastening/torque schedules and ESD controls where applicable.
5. Quality/inspection technician who can measure dimensions, use calibrated instruments, record defects and preserve lot/serial traceability.
6. Build coordinator who can manage the one-prototype work order, physical subcontractors, schedule, nonconformance records and handover evidence.

A small team may combine physical roles, but evidence must show competence for each assigned operation. A workshop is not qualified merely because it advertises CNC, welding or robotics; inspect relevant past builds, equipment, process control, measurement capability and traceability. Ability to read released drawings is required; authority to change or redesign them is not.

## 5. Mandatory Non-China eligibility gate

This is a hard pass/fail gate, not a score that can be offset by technical excellence.

Screen the individual, employer, workshop, factory, parent company, shareholders, beneficial owners, controllers, joint ventures, strategic/business/manufacturing partners, suppliers, sub-tier suppliers, equipment and production inputs against the PUI89 Non-China policy.

For every component and material, record:
- actual manufacturer and exact MPN/model/revision;
- country of origin and actual manufacturing/assembly site;
- manufacturer declaration or other authoritative origin evidence;
- supplier legal name and ownership/control evidence;
- sub-tier traceability where applicable;
- datasheet, safety/compliance documents and date checked;
- software/firmware/model provenance and licence where applicable.

Chinese-origin raw materials, components, parts, subassemblies, equipment, machinery, tools and manufacturing inputs are prohibited under the PUI89 policy. Unknown, conflicting or unverifiable origin is **HOLD / NOT VERIFIED**. Do not infer origin from seller location, brand nationality, distributor country or a marketing statement. No substitution without written engineering and supply-chain approval.

A public profile, Thai nationality or Thai company registration does not establish Non-China clearance. Record only documented findings; do not make unsupported allegations about a person or company.

## 6. Safety and privacy design constraints

- AI HOME is an additional awareness layer; it does not replace certified smoke, fire, carbon-monoxide, gas, electrical or water-protection devices.
- No face recognition, resident identification, resident scoring, enforcement, confrontation or intrusive surveillance.
- Camera privacy requires a hand-operated opaque physical lens cover and independent hardware capture inhibit. AI, software, voice, automation, app, network or remote operator must not open it. A fault or uncertain shutter state must inhibit capture.
- No direct model-to-actuator control. Deterministic control and independent safety logic retain stop authority.
- No movement tests until the physical emergency stop, power isolation, guarding, stability review, supervised test area and safe-stop procedure are approved.
- Unknown, stale, invalid or conflicting data must be UNKNOWN / HOLD, never silently SAFE.
- Battery chemistry, cells, BMS, charger, fusing, wiring, thermal limits and enclosure must be engineered as a compatible system. No improvised battery abuse tests or unqualified mains work.
- Offline operation is limited to implemented and tested local functions. Do not claim guaranteed runtime, navigation, emergency detection or safety performance without evidence.

## 7. Engineering and physical-build gates

GPT/PUI89 completes all digital engineering gates and issues the controlled build package. The factory executes only the physical build and physical test procedures after written G2 authorisation.

| Gate | Required evidence | Permitted activity after pass |
|---|---|---|
| G0 — Scope & requirements | Approved use case, operating domain, requirements, hazards and out-of-scope functions | Continue parallel design |
| G1 — Design input freeze | Controlled CAD revision, interface dimensions, mass budget, drive calculations, electrical architecture and privacy design | Engineering prototype planning |
| G2 — Source eligibility | Exact BOM candidates, datasheets, origin/site and ownership/control evidence | Only approved, funded procurement |
| G3 — Build readiness | Released prototype drawings, assembly instructions, inspection plan, risk controls, E-stop and test plan | Controlled prototype fabrication/assembly |
| G4 — Bench verification | Power, wiring, battery/BMS, compute thermal, sensor, firmware, E-stop and fault-injection results | Supervised mobility testing if separate movement gate passes |
| G5 — Mobility verification | Stability, traction, turning, stopping, obstacle/contact response, floor transitions, noise and recovery results | Controlled indoor pilot evaluation |
| G6 — Product verification | Representative-use tests, reliability, privacy/security, serviceability, documentation and applicable compliance review | Pilot-production readiness review |
| G7 — Production release | Approved design, suppliers, process controls, quality plan, traceability, regulatory approvals and authorised sign-off | Production only within released configuration |

No gate is passed by documentation alone. A drawing is not a manufactured part; a simulation is not a physical test; a successful software test is not a safety certification.

## 8. First prototype acceptance matrix

Before testing, assign numeric limits or observable pass/fail criteria to each item and approve the test conditions. The values below are test categories, not invented performance targets.

| Domain | Minimum evidence |
|---|---|
| Geometry & assembly | Measured envelope, critical dimensions, fit, fastener retention, service access, inspection record |
| Mass & stability | Weighed configuration, centre-of-gravity estimate/measurement, wheel loads, tipping/stability analysis |
| Structure | Material certificates, load cases, joint/fastener review, controlled proof test where appropriate |
| Mobility | Speed control, turning, traction on defined floors, transition behaviour, stopping distance, repeatability |
| Safety | E-stop response, motor inhibit, safe state on power/comms/sensor fault, guarding, manual recovery |
| Electrical & battery | Polarity, continuity, fusing, overcurrent protection, BMS/charger compatibility, temperature and runtime measurements |
| Thermal & acoustic | Component temperatures under defined duty, airflow, ambient conditions, sound measurements |
| Sensors & AI | Calibration, coverage, blind zones, freshness, health faults, false/missed events, uncertainty and human review |
| Privacy & cybersecurity | Shutter physical test, capture inhibit, no remote opening, data-flow/persistence inspection, offline and access-control tests |
| Manufacturing quality | Incoming inspection, first article, assembly records, torque values only from released data, serial/lot traceability |
| Serviceability | Safe isolation, battery access, replaceable modules, diagnostic procedure, repair and spare-part records |

## 9. Zero-cost, no-debt execution rules

- Use existing PUI89 CAD, code, local tools and free/open-source tools first.
- No paid API, subscription, cloud GPU, paid cloud compute, paid software, purchase, borrowing or debt is assumed.
- Do not run new GitHub Actions workloads while the user's stated free quota is exhausted; use local checks or existing available capacity only after checking.
- No hardware procurement, factory deposit, tooling order or paid contractor engagement without available non-debt funding and explicit approval.
- Prepare engineering packages, screening criteria, design reviews, test protocols and free local simulations in parallel while funding is unavailable.
- Do not ask the user to perform repetitive local setup when the work can be completed with available tools; clearly identify any task that genuinely requires physical measurement, local hardware, a supplier declaration or user approval.

## 10. Evidence and reporting vocabulary

Use these exact distinctions:
- **DOCUMENTED:** written requirement or plan exists.
- **IMPLEMENTED:** code/design artifact exists and has been inspected.
- **TESTED:** a defined test was run and its result recorded.
- **VALIDATED:** evidence shows the requirement is met in the stated operating context.
- **NOT YET VERIFIED:** evidence is missing or insufficient.
- **HOLD:** work is blocked by an unresolved safety, origin, design, rights or approval issue.

Do not report "built", "working", "manufacturable", "China-free", "safe", "validated" or "production-ready" without the relevant evidence.

## 11. Immediate critical path

1. Reconcile the R05 CAD and geometry report into one controlled repository revision; verify all native source files, STEP exports and checksums.
2. Freeze one narrow first use case and its operating domain.
3. Run CAD/DFMA, mass/stability, drive/stop, electrical/power and privacy reviews in parallel.
4. Build an exact candidate BOM with datasheets and Non-China origin/ownership evidence; keep all unknown lines on HOLD.
5. Screen Thai hands-on technicians and manufacturers using the companion skills/capability register.
6. Complete prototype drawings, work instructions, test plan and safety case.
7. Fabricate and assemble only after G3 and funding approval.
8. Test, correct, retest and preserve raw evidence until G5/G6.

## 12. Portfolio and release statement

AI HOME is the first PUI89 product to target a verified physical prototype. Coconut Harvest AI, Sentinel All-Terrain Inspection Robot Dog, AI NOMAD, PUI89 AI Global SUV and AI Step-Through Scooter remain active products. The six-product portfolio and canonical 12 research topics remain unchanged.

**Current status at issue:** execution plan DOCUMENTED; parallel engineering streams defined; R05 geometry reference available in project library; no verified non-China BOM, no approved procurement, no confirmed technician/factory engagement, no newly built physical prototype and no passed physical safety or mobility validation are claimed.

**Build. Prove. Deliver.**


---

**Geometry control — GEO-DCN-001:** Owner target W 270 × D 320 × H 304 mm is provisional and not validated/frozen. Historical R05 W 260 × D 315 × H 334 mm is reference-only and not for manufacture. Native CAD reconciliation, packaging/clearance, mass/CG review and Founder Design Freeze remain HOLD. See `docs/AI_HOME_GEOMETRY_BASELINE_DECISION_GEO-DCN-001.md`.

## Controlled dimensions and area-capacity baseline — 2026-12-29

Nominal design target: **270 × 320 × 304 mm (W × D × H)**; complete mass target 4–6 kg including battery and installed hardware; maximum design ceiling 10 kg; payload TBD. These are not measured results. Rev X2 exported STL measures **270 × 320 × 262 mm**, 42 mm below target height; resolve the geometry discrepancy and reconcile native CAD, assembly instances and BOM before design freeze.

Area planning target: **150 m² per robot per accessible floor**, calculated independently for each floor with `ceil(floor_area_m2 / 150)`. One robot is assigned to one floor only; a large floor may require multiple robots. This is an unvalidated target, not a coverage guarantee. Physical 50/100/150 m² trials are NOT RUN. See [controlled baseline](AI_HOME_CONTROLLED_PRODUCT_DIMENSIONS_AND_AREA_CAPACITY_BASELINE_V1.0.md).
