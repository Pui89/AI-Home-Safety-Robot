# AI HOME Founder Decision Record — Mobility Architecture A

**Decision ID:** PUI89-AIH-ADR-MOB-001  
**Decision date:** 2 January 2027  
**Project:** AIH-X1-001 / PUI89 AI HOME  
**Product baseline:** Rev X1  
**Status:** FOUNDER-SELECTED DEVELOPMENT CANDIDATE — NOT A PRODUCTION DESIGN FREEZE

## 1. Founder decision

The Founder selects **Architecture A as the primary engineering-development candidate**:

- Two powered fixed wheels.
- Two passive caster wheels.
- Exactly four wheel positions in the product configuration.

**Architecture B remains the backup comparison:** four powered wheels.

This decision supersedes earlier working documents that described Architecture A only as a leading candidate or stated that the drive/support topology had not yet been selected. Those earlier records remain in the revision history; they must not be silently rewritten as if the decision had always existed.

## 2. Four-wheel identity control

Preserve exactly these four wheel-position IDs in all applicable CAD, drawings, BOMs, interface registers, assembly records and factory documents:

- WHL-FL
- WHL-FR
- WHL-RL
- WHL-RR

The decision fixes the four-wheel count and selects the A topology for engineering development. It does **not** yet freeze which axle or pair of coordinates is powered, wheelbase, track, wheel diameter, caster locations, caster trail, steering/swivel envelope or mounting geometry. Do not infer these values.

## 3. Engineering meaning and limits

Architecture A is the selected candidate to be analysed and developed. It is not yet proven to meet the product's mobility, stability, stopping, threshold, mass, serviceability or safety requirements.

Architecture B is retained for documented comparison if Architecture A cannot satisfy verified requirements. It is not a co-primary design and must not silently replace Architecture A.

The current controlled R04 source and geometry report describe an Architecture A-style reference layout with exactly four wheel envelopes, two motor/gearbox reference envelopes and two passive-caster mounting reference envelopes. This remains simplified reference geometry only: shaft/gearbox connection, caster fork/swivel/bearing, retention, mounting interfaces and load path are not modeled or verified. Static clearance results do not validate a product-level Architecture A assembly. Any archived four-motor/four-drive geometry must be treated only as Architecture B-style comparison and must not be confused with the current R04 Architecture A reference layout.

## 4. Required engineering closure before CAD freeze

The following remain open until supported by approved requirements, exact component evidence and calculations:

1. Powered-wheel axle/location, wheelbase, track, wheel diameter, tire/contact-patch and floor-clearance definitions.
2. Caster type, wheel diameter, trail, swivel envelope, mounting and load rating.
3. Static and dynamic wheel loading, load transfer, support polygon, centre of gravity and tipping margin.
4. Motor/gearbox torque-speed-current-duty sizing, traction, turning and floor-scrub assessment.
5. Braking / holding strategy, independent motor-disable and E-stop integration, stopping behaviour and safe restart.
6. Threshold and cable-crossing capability, caster snagging and wheel/caster dynamic clearance.
7. Mass budget, thermal duty, wiring/harness routing, service access, tolerances and DFM.
8. Exact manufacturer, MPN, datasheet, manufacturing site, COO, ownership/control and sub-tier provenance under ZCOR-6.

Use engineering calculations and documented options where requirements are missing. Do not invent performance thresholds or treat a calculated result as physical verification.

## 5. Product constraints retained

- Product: AIH-X1-001.
- Envelope target: 270 × 320 × 304 mm (W × D × H); still subject to source-CAD reconciliation and design freeze.
- Complete mass target: approximately 6 kg / 4–6 kg planning range; maximum design ceiling 10 kg.
- Four wheels are mandatory.
- Premium, traceable Non-China sourcing requirements remain in force.
- No face recognition; physical privacy shutter and independent hardware capture-inhibit requirements remain in force.

This decision does not change the envelope, mass target, product use domain or any safety/privacy requirement.

## 6. Authorization boundary

This is authorization to use Architecture A as the primary **engineering-development candidate** and to update controlled engineering records accordingly.

It does not authorize:
- Component purchase or supplier commitment.
- Factory contact or RFQ submission.
- Fabrication, assembly or physical prototype construction.
- Hardware energization, charging or powered movement.
- EVT build or physical test execution.

Those activities remain subject to separate Founder authorization and closure of the applicable safety and engineering gates.

## 7. Release rule

Architecture A may be frozen for EVT only after the required mechanical interfaces, exact components, load calculations, dynamic clearances, stopping/safety design, mass/CoG and traceability evidence have been reviewed and approved. Until then, the architecture decision is **SELECTED FOR DEVELOPMENT / ENGINEERING HOLD**.
