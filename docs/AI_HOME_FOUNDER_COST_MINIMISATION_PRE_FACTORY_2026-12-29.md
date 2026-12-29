# AI HOME — Founder Cost-Minimisation & Pre-Factory Engineering Strategy

**Date:** 29 December 2026  
**Applies to:** Existing AI HOME factory-preparation package  
**Status:** INTERNAL ENGINEERING WORK INSTRUCTION / NOT A DESIGN RELEASE / NOT FOR MANUFACTURE  
**Purpose:** Minimise the founder's cash outlay and prevent avoidable factory engineering charges, rework, premature purchasing and tooling costs without reducing safety, quality, traceability or performance.

## 1. Governing rule

GPT is responsible for completing every feasible desk-based and software-based task before factory engagement. The factory should be paid for work that genuinely requires its physical facilities, qualified personnel, equipment, controlled processes or calibrated test capability—not for recreating product definition, searching for basic components, resolving avoidable document gaps or performing preventable design iteration.

This strategy does not authorise a build, procurement, supplier nomination, design freeze or external release. The existing controlled factory-preparation package remains the single source of truth. Add evidence to its existing registers and controlled files; do not create parallel RFQ/release packages.

## 2. Work to complete before asking a factory to quote

| Work package | GPT/pre-factory deliverable required | Founder cash avoided |
|---|---|---|
| Requirements and operating design domain | Measurable indoor-use requirements, use cases, exclusions, environment, user interaction, privacy, accessibility, thresholds and acceptance criteria | Paid discovery workshops and scope changes |
| Architecture and interfaces | Controlled system block diagram, interface control document, power/data/mechanical interfaces, failure-state definitions | Contractor architecture/redesign hours |
| Mechanical design | Native editable CAD, controlled assembly tree, part numbering, material/process definition, interfaces, clearances, service access and design review | Repeated CAD modelling and fit corrections |
| Drawings | Part drawings, assembly drawings, datums, critical dimensions, tolerances/GD&T where justified, notes and inspection characteristics | Drawing preparation charges and manufacturing ambiguity |
| BOM and sourcing | Exact manufacturer and MPN, revision, quantity, datasheet, dimensions, mass, ratings, lifecycle, approved alternates and evidence links | Wrong-part purchases, sourcing labour and substitutions |
| Origin and ownership | Manufacturer, manufacturing site, COO, sub-tier/material origin, ownership/control and supporting documents for every relevant line | Non-compliant purchases and late supplier rejection |
| Electrical and power | Schematics, wiring/harness drawings, connector pinouts, protection coordination, power budget, battery/BMS/charger interface and service isolation | Electrical redesign and incompatible parts |
| Motion and safety calculations | Traceable mass/load assumptions, torque/current, grade, obstacle, traction, braking, stopping, stability and thermal calculations | Oversized motors, unsafe under-sizing and repeated testing |
| Software and AI | Software architecture, interface contracts, deterministic state machine, offline behavior, sensor diagnostics, logging, cybersecurity and privacy controls | Factory software discovery and integration rework |
| Verification | Requirements-to-test traceability, DVP&R, simulation cases, fault injection, inspection plan, acceptance limits and report templates | Unstructured test cycles and unclear acceptance |
| Manufacturing preparation | Assembly sequence, critical process steps, tools/fixtures list, inspection points, serviceability, packaging and handover checklist | Factory interpretation and avoidable custom tooling |

A deliverable is complete only when it is revision-controlled, internally reviewed, traceable to requirements and supported by evidence. A template or candidate list is not a closed engineering deliverable.

## 3. Cost-down rules that must not compromise safety

1. Prefer standard, commercially available, non-China-origin components with verifiable manufacturer documentation and stable lifecycle.
2. Prefer standard fasteners, connectors, profiles, sheet/plate, bearings and serviceable modules where technically suitable.
3. Prefer processes suitable for a one-off prototype—standard stock, laser/waterjet cutting, bending, machining, additive manufacture for non-critical parts, and simple fixtures—over injection moulds, casting dies or dedicated production tooling.
4. Avoid custom tooling unless a documented fit, safety, durability or performance requirement makes it necessary.
5. Use commonality across parts only where interfaces, materials, loads, environmental exposure and failure consequences are genuinely equivalent.
6. Design for disassembly, replaceable wear parts, accessible fasteners, labelled harnesses and field service.
7. Do not reduce material grade, wall thickness, safety factor, protection, redundancy, test coverage or inspection merely to lower the quotation.
8. Do not substitute an unverified component or country of origin to achieve a lower price.
9. Compare total delivered and supportable cost—not unit price alone—including freight, duties/tax, minimum order quantity, tooling, fixtures, programming, calibration, spares, warranty, lead time and expected rework.
10. Keep all prices as dated, currency-labelled quotations or clearly marked estimates. Never convert an unverified web listing into an approved BOM price.

## 4. Prototype procurement controls

- No purchase until the relevant design inputs, interface, exact MPN, quantity, origin evidence, datasheet, electrical/mechanical ratings and approved BOM revision are released.
- Buy only the minimum quantity needed for the agreed one-unit prototype plus justified destructive-test samples and essential spares.
- Consolidate orders where doing so does not create a single-source or traceability risk.
- Require written approval before any factory substitution, alternate, material change, process change or country-of-origin change.
- Require a line-item quotation separating engineering/NRE, material, bought-out components, fabrication, assembly, software, testing, fixtures/tooling, shipping, tax and warranty.
- Request ownership and delivery of all native CAD, source files, drawings, BOM, firmware/software source, test data, calibration records and as-built deviations as contractual deliverables.
- No deposits or long-lead purchases based solely on a concept rendering or incomplete BOM.

## 5. One accountable prime contractor; tightly bounded scope

When the package reaches quotation readiness, use one accountable prime/turnkey contractor for the integrated prototype. The prime may subcontract specialist work but remains responsible for interfaces, schedule, quality, configuration control, integration, testing and handover.

The factory must quote against the released package and identify:
- every assumption, exclusion, ambiguity and proposed deviation;
- every item it expects PUI89 to supply;
- all subcontractors and manufacturing locations;
- all tooling/NRE and whether it is reusable or dedicated;
- acceptance tests, measurement methods and objective pass criteria;
- warranty, rework responsibility and delivery of native files/data.

No open-ended time-and-materials engineering. Use milestone/gate-based payments tied to accepted deliverables. No payment milestone should be triggered merely by elapsed time or a verbal progress report.

## 6. Quote comparison model

For each bid, calculate:

**Comparable prototype total cost = engineering/NRE + materials + purchased components + fabrication + assembly + integration + verification/testing + tooling/fixtures + freight + duties/tax + required spares + expected rework exposure.**

Keep optional production tooling separate from the one-off prototype baseline. Compare at least:
- compliant base quotation;
- compliant quotation with tooling removed/deferred;
- compliant quotation with standard-process alternatives;
- scope and exclusions;
- lead time and payment milestones;
- origin/ownership evidence completeness;
- data/IP handover completeness;
- test and warranty coverage.

Reject a low bid if it depends on prohibited China-origin content, undocumented substitutions, missing safety work, unowned design files, uncalibrated tests or undefined acceptance.

## 7. GPT-side engineering gates before factory RFQ

| Gate | Required evidence | Current known status |
|---|---|---|
| A. Requirements baseline | Signed-off measurable requirements, ODD, interfaces and exclusions | OPEN |
| B. Geometry authority | Reconciled 270 × 320 × 304 mm target vs 270 × 320 × 262 mm Rev X2 export; one authoritative native source and controlled assembly | OPEN |
| C. Mechanical definition | Complete component-level assembly, materials, tolerances, drawings and inspection plan | OPEN |
| D. Component definition | Exact MPN BOM with dimensions, mass, ratings, lifecycle and datasheets | OPEN |
| E. Non-China compliance | Evidence for manufacturer/site/COO/sub-tier/material origin and ownership/control for each line | OPEN |
| F. Electrical/power | Schematics, harness, protection, battery/BMS/charger, thermal and isolation evidence | OPEN |
| G. Motion/safety | Traceable calculations for drive, braking, stability, collision/entrapment hazards, stop chain and failure response | OPEN |
| H. Software/AI | Hardware interface definition, deterministic safety functions, cybersecurity/privacy and reproducible tests | PARTIAL / HOLD |
| I. Verification readiness | DVP&R, simulation/fault-injection evidence, calibrated physical test plan and acceptance criteria | PARTIAL / HOLD |
| J. Factory package | Complete revision-controlled drawings, BOM, process/inspection, quote template, contract deliverables and release approvals | OPEN |

The current independent structural audit found 32 requirements, 58 proposed DVP&R procedures and 33 technical queries, but all requirement execution states and DVP&R execution states remain NOT_RUN. Ten BOM subsystem entries and 13 CAD input closure entries remain HOLD. The separate Rev X1 software test evidence does not establish a complete mechanical assembly or physical safety. Therefore the factory RFQ/build release remains blocked.

## 8. Mandatory engineering questions to close before cost is frozen

Do not invent answers. Resolve and record evidence for:
- floor surfaces, thresholds, ramps, slopes, gaps, rugs, cables, clutter, doorways and accessible operating area;
- payload, total mass, centre of gravity, wheelbase/track, wheel diameter, ground clearance and allowable contact pressure;
- speed, acceleration, deceleration, stopping distance and safe behavior on loss of power/communications;
- drive architecture, motor/gearbox/brake ratings and duty cycle;
- battery chemistry, capacity, cell and pack origin, BMS, charger, protection, enclosure, thermal and service strategy;
- sensor modalities, field of view, blind zones, lighting limits, privacy modes and degraded behavior;
- physical emergency stop, independent motor inhibit, restart interlocks and fault response;
- applicable target-market product safety, EMC, radio, battery transport and cybersecurity obligations;
- cleaning, ingress, drop/impact, endurance, maintenance intervals, replaceable parts and packaging/shipping constraints.

## 9. Factory engagement trigger

A factory may be asked for a bounded feasibility review or budgetary quote only when the open assumptions are explicitly listed and the quote is labelled conditional. A production-intent prototype RFQ is permitted only after Gates A–J are closed or formally accepted as controlled exceptions by the authorised project decision-maker. No document in this strategy grants G4, EVT build, procurement or Production Release.

## 10. Founder-cost protection checklist

- [ ] GPT has completed all feasible design and documentation work before paid engineering is requested.
- [ ] The existing package is updated in place; no duplicate RFQ/release document is used.
- [ ] All unresolved assumptions are visible and assigned an owner.
- [ ] No unverified part, price, mass, origin or certification is represented as fact.
- [ ] No China-origin hardware, material, subassembly, equipment input or prohibited ownership/control is accepted.
- [ ] One prime contractor owns integrated delivery and subcontractor accountability.
- [ ] Every quote is itemised and comparable.
- [ ] Tooling is deferred unless justified by engineering evidence.
- [ ] Payments are tied to objective milestone acceptance.
- [ ] Native editable files, source code, test evidence and as-built records are contractually handed over.
- [ ] Safety, quality, traceability and test coverage are not traded for a lower headline price.

**Current disposition: INTERNAL COST-DOWN STRATEGY COMPLETE AS A DOCUMENT / ENGINEERING GATES OPEN / NOT FOR MANUFACTURE.**
