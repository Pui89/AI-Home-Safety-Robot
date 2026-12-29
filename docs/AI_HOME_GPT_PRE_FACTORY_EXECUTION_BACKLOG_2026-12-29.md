# AI HOME — GPT Pre-Factory Execution Backlog and Acceptance Plan

**Date:** 29 December 2026  
**Branch:** `feat/gpt-factory-readiness-refresh-20261229`  
**Status:** INTERNAL WORK CONTROL / PRE-EVT / NOT FOR MANUFACTURE  
**Authority:** This plan supplements the existing AI HOME factory-preparation package. It does not replace its controlled registers, BOM, DVP&R, technical-query register, or release manifest.

## Mission

Complete the maximum feasible engineering work inside GPT before paid factory engagement. Minimise Founder cash expenditure by preventing paid rediscovery, design rework, wrong-part purchases, unnecessary tooling, incomplete quotations and repeated prototype builds. Safety, quality, Non-China provenance and evidence requirements are non-negotiable.

## Work-control rules

- GPT owns all feasible desk-based engineering, CAD authoring, software, calculations, simulation, evidence research and document preparation.
- Use the existing registers and source files as the single source of truth. Update them in place when the relevant controlled file is available; do not create a parallel BOM or RFQ.
- No guessed dimensions, loads, ratings, component MPNs, prices, country of origin, certification or test results.
- Unknown inputs remain OPEN/HOLD and are explicitly listed with the evidence needed to close them.
- No purchasing, factory build, energisation, mobile testing or external design release is authorised by this backlog.
- Candidate parts are not approved parts. A web listing is not a manufacturer datasheet or COO certificate.
- No China-origin hardware, material, subassembly, equipment input or manufacturing dependency is acceptable under the project sourcing rule. Ownership/control and sub-tier provenance must also be checked.

## Parallel workstreams and dependency control

| ID | GPT workstream | Required output / acceptance evidence | Dependency | Founder spend avoided | State |
|---|---|---|---|---|---|
| W00 | Baseline and configuration control | Inventory of authoritative files, branch/commit IDs, revision/hash manifest, discrepancy log; one approved source for every controlled dimension | None | Repeated discovery and conflicting revisions | IN PROGRESS |
| W01 | Requirements and operating domain | Measurable indoor ODD, use cases, exclusions, user/privacy requirements, hazard-derived limits, requirement owner and verification method | W00 | Paid scope workshops and late scope changes | OPEN |
| W02 | Geometry and CAD authority | Resolve 304 mm nominal target vs 262 mm Rev X2 STL; identify native source; regenerate controlled model; assembly tree; part IDs; mass properties with material evidence | W00, W01 | Repeated CAD reconstruction and dimensional rework | HOLD |
| W03 | Mechanical design | Complete wheel/drive/chassis/enclosure/mount/service-access assembly, interference and clearance checks, material/process rationale, tolerance stack for critical interfaces | W02, W04 | Contractor CAD and fit iteration | HOLD |
| W04 | Component research and Non-China sourcing | Exact MPN candidate matrix with primary datasheet, manufacturer, manufacturing site, COO evidence, sub-tier/material origin, ownership/control, lifecycle, dimensions, mass, ratings, price quote and alternate | W01, W02 | Sourcing labour, wrong parts, prohibited origin | HOLD |
| W05 | Electrical architecture | System power tree, schematics, harness drawings, connector pinout, fuse/protection coordination, grounding, isolation, service disconnect and interface control | W04 | Electrical rediscovery and integration rework | HOLD |
| W06 | Battery and charging | Pack/cell/BMS/charger candidate evaluation, energy/runtime budget, peak/continuous current, fault protection, thermal/enclosure and transport evidence | W04, W05 | Unsafe or incompatible purchases | HOLD |
| W07 | Motion calculations | Traceable drive torque/current, wheel traction, slope, threshold, acceleration, braking/stopping and thermal duty calculations with sensitivity ranges | W01, W02, W04 | Oversizing, under-sizing and repeat tests | HOLD |
| W08 | Safety architecture | Hazard analysis, safety requirements, E-stop and independent motor inhibit design, restart interlock, fault response, single-fault review and verification plan | W01, W05, W07 | Late safety redesign | HOLD |
| W09 | Firmware and AI integration | Interface contracts, deterministic state machine, sensor health/staleness, communications-loss response, logging, privacy states, update/recovery and security design | W01, W04, W05, W08 | Paid software integration and debugging | PARTIAL |
| W10 | Simulation and fault injection | Versioned parameter set, model limitations, repeatable nominal/fault scenarios, test reports and bench-correlation plan | W02, W04, W07, W08, W09 | Unfocused physical test iterations | PARTIAL |
| W11 | Drawings and manufacturing definition | Released part/assembly drawings, datums, critical tolerances/GD&T, materials, finishes, process notes, inspection characteristics and assembly sequence | W02–W08 | Factory interpretation and drawing charges | HOLD |
| W12 | Verification and quality | Requirement-to-test coverage, DVP&R procedure detail, calibrated equipment needs, sample size, acceptance limits, report templates and NCR/deviation workflow | W01, W05–W11 | Repeated tests and disputed acceptance | PARTIAL |
| W13 | Factory quote package | Existing manifest complete; itemised scope, controlled BOM/drawings, assumptions, exclusions, acceptance gates, data/IP handover and quote comparison | W01–W12 | Open-ended engineering fees and hidden costs | HOLD |

Parallel execution is allowed only where inputs are independent. Downstream outputs must not be released while their controlling inputs remain unresolved.

## Priority sequence

### P0 — Resolve authority and prevent expensive rework

1. Fetch and hash all current AI HOME source CAD, STL, STEP, scripts, drawings and associated metadata.
2. Identify which source produced each geometry artifact and its revision/date.
3. Reconcile the nominal 270 × 320 × 304 mm envelope with the Rev X2 exported STL at 270 × 320 × 262 mm. Determine whether the 42 mm delta is intentional, a wrong export, a missing component, or a source/revision mismatch. Do not scale or stretch to conceal it.
4. Establish a single authoritative native editable CAD source and controlled assembly root.
5. Record all dimensions that are requirements versus derived geometry versus provisional assumptions.

**Exit:** one reproducible source-to-export chain; geometry discrepancy closed with evidence; independent CAD inspection report; no orphan or ambiguous model files.

### P1 — Freeze measurable operating requirements

Define and trace each of the following before selecting motors, wheels, sensors or battery:

- permitted floor types and surface friction assumptions;
- threshold/gap/rug/cable/clutter limits and ramp/slope limits;
- doorway and turning-space envelope;
- maximum speed, acceleration and deceleration;
- stopping distance and stop behavior for power loss, communication loss, sensor faults and emergency stop;
- payload definition and placement envelope;
- accessible user-contact zones and pinch/entrapment exclusions;
- cleaning, liquid exposure, dust, temperature and storage conditions;
- duty cycle, daily runtime and charging window;
- sensor field of view, blind zones, lighting limits and privacy behavior;
- service interval, consumables and replaceable wear parts.

For every numeric limit, record its source: user requirement, regulation/standard, measured test, manufacturer data, or explicit engineering assumption awaiting approval.

**Exit:** controlled requirements with unique IDs, measurable limits, rationale, owner, verification method and linked hazard where applicable.

### P2 — Select exact components using evidence, not guesswork

For every BOM line, complete this minimum evidence schema:

| Field | Required evidence |
|---|---|
| Item ID / function | Controlled subsystem and functional requirement |
| Manufacturer / legal entity | Manufacturer identity, not merely reseller |
| Exact MPN / revision | Primary manufacturer product page or datasheet |
| Manufacturing site | Site-specific manufacturer/supplier declaration |
| COO | Country-of-origin declaration/certificate appropriate to the item |
| Sub-tier and material origin | Evidence for critical subassemblies and materials |
| Ownership/control | Ownership and control review against project restriction |
| Ratings | Electrical, mechanical, environmental and safety ratings |
| Dimensions / mass | Datasheet or controlled manufacturer drawing |
| Lifecycle | Active/NRND/EOL status and PCN/obsolescence policy |
| Price / lead time | Dated written quote, currency, MOQ, validity and Incoterms |
| Compliance | Applicable declarations/certificates with scope and model match |
| Alternate | Exact approved alternate with interface and qualification evidence |

If any origin or ownership field is unknown, set sourcing status to HOLD. Do not infer origin from brand nationality, seller location, shipping origin, marketplace listing or country of assembly alone.

### P3 — Build the digital product before buying hardware

- Complete component-level CAD and interface geometry using exact manufacturer drawings.
- Run clearance, access, fastener, cable bend-radius and service-removal checks.
- Compute mass properties from verified material density and component mass evidence; mark estimates separately.
- Create a traceable power budget and harness architecture.
- Implement and test deterministic safety-state logic before connecting AI behaviors.
- Simulate nominal and fault cases with pinned parameter provenance.
- Produce drawing and inspection packages only after geometry and interfaces are stable.

### P4 — Prepare one-unit prototype manufacturing

Optimise the first prototype for low non-recurring cost:

- use standard stock and commercially available processes where technically suitable;
- defer injection moulds, casting dies and dedicated tooling;
- use laser/waterjet-cut and bent sheet, standard profiles, machining or additive processes selectively based on load, heat, precision and finish requirements;
- separate structural/safety-critical parts from non-critical covers and cosmetic pieces;
- use modular, replaceable assemblies and standard fasteners;
- design simple fixtures and inspection gauges only where they reduce repeatability risk;
- request tooling as a separately priced optional line item.

No process is approved until material, loads, tolerances, safety and supplier capability are evidenced.

## Required calculation models

All models must identify inputs, units, sources, assumptions, uncertainty, equations, sensitivity and limitations. No numerical output may be presented as a design pass without validated inputs.

### Drive force and torque

For a provisional straight-line case:

- gravitational grade force: (F_g = m g \sin(\theta))
- rolling resistance: (F_r = C_{rr} m g \cos(\theta))
- acceleration force: (F_a = m a)
- total tractive force: (F_t = F_g + F_r + F_a)
- wheel torque: (T_w = F_t r_w / n_d\eta_d)

where (m) is verified total mass, (g) gravitational acceleration, (	heta) grade, (C_{rr}) evidence-based rolling resistance, (a) acceleration, (r_w) loaded wheel radius, (n_d) number of driven wheels and (eta_d) drivetrain efficiency. The model must also consider unequal wheel loading, start-up, turning, obstacle contact, thermal duty, motor/gearbox peak and continuous ratings, current limits and traction. This simplified expression is not a final sizing result.

### Braking and stopping

Record separately the command/control delay, sensing delay, actuator response, mechanical braking distance and uncertainty. A simplified constant-deceleration term (d = v^2/(2a_b)) is only valid when deceleration is justified and stable; total stopping distance must include response travel and worst credible conditions. Verify by calibrated physical tests before safety claims.

### Battery energy and runtime

Calculate energy from measured/validated subsystem power profiles over a representative duty cycle, not motor nameplate sum alone. Include conversion losses, peak loads, reserve, ageing, temperature, allowed depth of discharge and charging constraints. Validate pack continuous/peak current, BMS trip behavior, wiring, fuse coordination and thermal limits.

### Stability

Use verified geometry, mass and CG for static support-polygon screening, then assess dynamic effects: acceleration/braking, turning, threshold impacts, payload placement, wheel unloading and floor slope. Static geometry alone is not a tip-safety validation.

## Factory quote and contract protections

The eventual prime contractor quote must itemise engineering/NRE, components, materials, fabrication, assembly, integration, software, test/inspection, calibration, fixtures/tooling, shipping, duties/tax, warranty and spares. Require a written deviation/approval workflow and as-built configuration.

Milestones should be paid only after objective acceptance of:
1. design input and interface review;
2. controlled CAD/drawing/BOM review;
3. long-lead procurement evidence and origin approval;
4. fabricated parts and incoming inspection;
5. assembly and electrical inspection;
6. software integration and controlled bench test;
7. guarded physical verification and test report;
8. native source, as-built records, training and final handover.

Contractually require delivery of editable native CAD, neutral CAD exports, drawings, BOM with provenance, firmware/software source, build instructions, test procedures/results, calibration records, raw data, deviation/NCR log, supplier list, warranty and maintenance instructions. All project-specific design work paid by PUI89 must be assignable/usable by PUI89; legal terms require review before signature.

## Current known evidence boundary

- Existing package audit: 32 unique requirements, 58 proposed DVP&R procedures, 33 technical queries; all execution states NOT_RUN.
- CAD input closure: 13 entries HOLD.
- Master BOM: 10 subsystem placeholders HOLD.
- Assembly instance register: 10 placeholders.
- Separate Rev X1 PR test run: 55 Python tests passed; one optional OpenSCAD CLI test skipped because OpenSCAD CLI was unavailable. This is software evidence only.
- No verified complete native FreeCAD assembly, component MPN BOM, line-level Non-China COO dossier, integrated electrical system, HIL result, physical prototype or calibrated safety test is established.

## Exit criteria for requesting a production-intent prototype quotation

All of the following must be true or listed as explicit, approved exceptions:

- [ ] Geometry authority and dimensional discrepancy closed.
- [ ] Requirements and ODD measurable and traceable.
- [ ] Complete native CAD assembly and controlled part numbering.
- [ ] 2D drawings with critical dimensions and inspection criteria.
- [ ] Exact BOM with manufacturer MPN, revision, datasheets and lifecycle.
- [ ] Non-China origin, material, manufacturing site and ownership/control evidence accepted for every line.
- [ ] Mechanical, electrical, battery, thermal, motion and stability analyses reviewed.
- [ ] E-stop and independent motor-disable design reviewed with fault analysis.
- [ ] Software/AI interface and deterministic safety behavior tested on controlled software baseline.
- [ ] Simulation and fault injection reproducible, with model limitations disclosed.
- [ ] DVP&R has measurable acceptance limits and test equipment/calibration needs.
- [ ] Manufacturing process, assembly sequence, inspection plan and service access documented.
- [ ] Quote scope, exclusions, deviations, data/IP handover, warranty and milestones defined.
- [ ] Independent technical review and authorised project release recorded.

**Disposition: GPT should continue closing P0–P4 work in parallel. This backlog is not evidence that any open gate has passed and does not authorise procurement, factory build or manufacture.**
