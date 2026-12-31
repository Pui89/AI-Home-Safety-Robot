# AI HOME Rev X1.1 — Engineering Correction & Gap Closure

**Model:** AIH-X1-001  
**Baseline:** Rev X1 (unchanged)  
**Addendum:** Rev X1.1 — 2026-12-29  
**Status:** Controlled clarification; not a CAD freeze, manufacturing release, physical validation, or certification.

## 1. Locked baseline

| Parameter | Controlled value | Interpretation |
|---|---:|---|
| Envelope | 270 × 320 × 304 mm (W × D × H) | Design target; verify in approved Rev X1 CAD |
| Complete mass | approx. 6.0 kg | Design target, not measured |
| Maximum design mass ceiling | 10 kg | Whole-device ceiling, not payload capacity |
| Coverage allocation | 1 robot per 150 m² accessible indoor area per floor | Planning rule only; coverage must be validated in mapped homes |
| Form factor | Indoor, four-wheel mobile robot | Drive/steering topology not yet approved |

## 2. Geometry discrepancy resolution

Historical R03/R04/R05 dimensions are legacy reference data and must not be used as Rev X1 manufacturing geometry. The controlling Rev X1 target is 270 × 320 × 304 mm.

This resolves **document precedence only**. It does not prove an approved Rev X1 CAD exists. Native CAD, assembly, STEP, part STEP, dimensioned 2D drawings, clash/clearance review, mass properties and signed design freeze remain **P0 HOLD — DO NOT FABRICATE**.

## 3. P0 closure sequence

| Gate | GPT engineering deliverable | Evidence required to close | Status |
|---|---|---|---|
| Inputs/interfaces | Controlled input register, coordinate/datum scheme, keep-out zones and interface control | Founder-approved requirements and interfaces | OPEN |
| Drive/steering | Candidate architecture trade study covering traction, torque, maneuverability, mass, failure modes and serviceability | Founder-approved topology | HOLD — no purchase |
| CAD | Parametric Rev X1 CAD; interference, wheel sweep, service access, CG and mass checks | Native assembly, STEP, part STEP, 2D drawings and CAD QA report | HOLD — no fabrication |
| Electrical/power | Power tree, load budget, schematic framework, protection analysis | Approved components/datasheets, reviewed calculations and schematic | HOLD — do not energize |
| Safety | E-stop safe state/restart, obstacle detection zones, fault response and hardware privacy-disable requirements | Hazard analysis, reviewed safety design and verification procedures | HOLD — no powered motion |
| BOM/COO | Candidate BOM after interfaces are defined; exact manufacturer/MPN/site/origin evidence | Datasheets, COO/sub-tier evidence and Founder approval per line | HOLD — no purchase |
| Design freeze | Reconcile CAD, BOM, wiring, firmware interfaces, mass budget and tests | Signed configuration record and change log | NOT STARTED |

## 4. What can be calculated now

- Envelope and mass-budget arithmetic from controlled inputs.
- Preliminary traction, torque, braking-distance and battery-energy estimates once actual input values are approved.
- CAD interference, wheel sweep, mass properties and preliminary structural analysis once geometry, materials and load cases exist.
- Software tests for calculation modules, with recorded environment and outputs.

## 5. Inputs that must not be invented

Motor/gearbox ratings, wheel size/material, battery chemistry/voltage/capacity, BMS, charger, fuse/wire ratings, E-stop circuit ratings, sensor MPNs, payload, speed, runtime, slope limit, obstacle thresholds, tolerances, material allowables, fatigue life and IP rating remain TBD until supported by approved requirements, supplier datasheets, calculations or physical evidence.

## 6. Evidence labels

- **CALCULATED:** equation, inputs, units, assumptions and reviewer recorded.
- **SIMULATED:** model, boundary conditions, solver/version, mesh and convergence/sensitivity evidence recorded.
- **SOFTWARE-TESTED:** code/test version, environment, command and complete test output recorded.
- **PHYSICAL-TEST-REQUIRED:** hardware measurement or controlled laboratory/field test remains necessary.
- **CERTIFICATION-REQUIRED:** applicable conformity assessment is not completed.
- **HOLD:** critical input or approval is missing.

## 7. Stop-work rules

No procurement, fabrication, battery assembly, energizing, charging or powered motion until the applicable P0 gate is closed and approved. No performance claim may be derived from a calculation or simulation alone. Unknown origin means NOT VERIFIED and is not eligible for purchase under the PUI89 non-China policy.

## 8. Revision effect

Rev X1.1 clarifies target precedence and gate sequencing. It does not close CAD, drive, electrical, battery, safety, BOM/COO, mass/CG or physical-validation holds.