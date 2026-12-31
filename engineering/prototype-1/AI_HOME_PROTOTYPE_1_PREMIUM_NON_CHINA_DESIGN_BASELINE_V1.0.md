# PUI89 AI HOME — Prototype 1 Premium Non-China Engineering Baseline

**Document ID:** AIH-P1-PREMIUM-NCZ-001  
**Revision:** 1.0  
**Date:** 31 December 2026  
**Authority:** Prototype 1 material, component, sourcing and CAD design-input baseline  
**Status:** MANDATORY DESIGN DIRECTION / NO BOM ITEMS APPROVED / NOT FOR PURCHASE OR MANUFACTURE

## 1. Founder direction

Prototype 1 is re-based as a premium, engineering-grade prototype from the first physical build. Do not design a low-cost China-sourced prototype and plan to replace its materials or components later. Design the first prototype around the intended durable, serviceable, export-oriented product architecture.

This is a quality and provenance requirement, not permission to spend, purchase, contact suppliers, or release manufacturing. No supplier or part is approved by this document.

## 2. Evidence correction

The previously reviewed BOM was a placeholder register, not a selected bill of materials. The sourcing study contained a mix of research candidates with incomplete origin evidence and one explicitly China-origin motor example already marked REJECT. It did not establish that a complete AI HOME prototype had been designed or built from Chinese materials. This baseline supersedes any interpretation that an inexpensive or unknown-origin candidate is acceptable for Prototype 1.

- China-origin parts/materials/production inputs: REJECT.
- Chinese direct/indirect ownership or control, Chinese-controlled JV/strategic/manufacturing partnership: REJECT under PUI89 ZCOR-6.
- Unknown, incomplete, contradictory or batch-untraceable origin/control: HOLD; not eligible for Prototype 1.
- A non-Chinese brand, reseller, distributor, headquarters or final assembly location alone is not proof of origin.
- Local Thai assembly does not convert China-origin cells, components or materials into non-China origin.
- No substitution, downgrade, alternate material, alternate factory or country-of-origin change without written Founder approval and a full evidence refresh.

## 3. Premium engineering acceptance standard

Select by verified engineering performance, durability, safety, serviceability and lifecycle—not lowest catalogue price. Every selected material and component must have:

1. Exact manufacturer, orderable MPN/revision and official datasheet/drawing.
2. Actual country of origin for the supplied item/lot and exact manufacturing site.
3. Material grade and mill/test certificate where applicable; batch/lot traceability.
4. Full sub-tier provenance for critical materials, cells, semiconductors, sensors, PCBs and assemblies.
5. Beneficial ownership, control and JV/strategic-partner screening.
6. Dimensions, mass, tolerances, operating limits, environmental ratings and lifecycle data.
7. Quality-system and product-safety evidence appropriate to its function.
8. CAD/STEP model where applicable, interface definition, inspection method and acceptance criteria.
9. Warranty, service/spares, repairability and change-notification commitments.
10. Evidence URL/document, access date, SHA-256 and reviewer disposition.

**No evidence, no selection.** No country-of-origin assumptions from brand nationality. COO must apply to the actual supplied part and lot.

## 4. Material direction for Prototype 1

These are premium material families and qualification targets, not final selections. The exact grade, temper, thickness, process and supplier remain HOLD until loads, geometry, thermal, impact, corrosion, cleaning, fire and manufacturability requirements are calculated and documented.

| Part / use | Preferred engineering direction for evaluation | Qualification required |
|---|---|---|
| Structural chassis / load-bearing plates | Certified 6xxx-series aluminium such as EN AW-6082-T6 or 6061-T6; choose grade/process by load and joining analysis | Mill certificate, temper, yield/tensile data, flatness, machining/weld effects, corrosion and fatigue |
| Formed enclosure panels | Certified 5xxx-series aluminium such as 5052-H32 or qualified 6xxx solution | Formability, dent/impact, thickness, finish, edge safety and cleaning |
| External polymer enclosure | Engineering-grade PC or PC/ABS; flame-rated grade only where required by the hazard/electrical assessment | Exact UL 94 classification at actual thickness, impact/heat/chemical ageing, UV/cleaner compatibility, flammability test certificate |
| Lens privacy shutters | Opaque engineering polymer or metal with positive manual retention and no light leak | Optical occlusion, wear, manual force, detent, state indication, ageing and cleanability |
| Fasteners / inserts | Traceable A2/A4 stainless or appropriately qualified high-strength alloy-steel fasteners | Exact ISO/ASTM grade, proof load, corrosion, thread engagement, finish and torque |
| Wheel tread | Qualified non-marking polyurethane or natural-rubber compound | Abrasion, floor marking, grip, noise, rolling resistance, ageing, cleaning and fire behaviour |
| Bearings / shafts | Industrial precision bearing and corrosion-compatible shaft families from traceable manufacturers | Load/life calculations, fit, lubrication, noise, corrosion and MPN-specific COO |
| Vibration isolators / bumpers | Qualified elastomer (natural rubber, EPDM, silicone or PU as justified) | Hardness, compression set, ageing, transmissibility, cleaning and flame/chemical constraints |
| Wiring / connectors | Industrial-rated copper conductors, flame/temperature-rated insulation and locking connectors | Exact wire standard/gauge, ampacity, voltage, temperature, bend radius, retention, plating and COO |
| Battery cells / pack | Premium traceable cells from an approved non-China manufacturing site, engineered pack, qualified BMS and charger | Exact cell MPN/lot/site, chemistry, UN 38.3, IEC 62133 applicability, BMS protection, thermal/runaway risk, cycle data and pack tests |
| Electronics / sensors / cameras | Industrial or high-reliability parts with exact MPN, manufacturer documentation and verified non-China origin/control | Board assembly and component sub-tier origin, datasheets, lifecycle, thermal, EMC, privacy and interface tests |

Do not select a grade merely because it appears in this table. The engineer must justify it against the actual load case and intended process. Do not invent a material thickness, fastener size, wheel compound, battery chemistry, cell format or connector series.

## 5. Subsystem design rules

- Chassis and enclosure: design for stiffness, impact resistance, stable low centre of gravity, safe edges, service access and replaceable panels. Use corrosion-compatible materials and avoid galvanic couples or isolate them.
- Drive: select motor/gearbox/encoder/brake by calculated torque-speed-duty, stopping distance, thermal limits, noise, gearbox life, mass and serviceability. Do not select by RPM or price alone.
- Battery/power: close the power tree, peak/stall current, runtime, charge conditions, protection coordination, thermal enclosure and safe isolation before choosing cells or pack.
- Cameras: every camera has its own dedicated opaque manual physical lens cover and per-camera hardware capture inhibit; no face recognition. No powered or remote opening.
- Sensors/compute: exact placement and CAD interfaces only after official dimensions, mass, FOV, thermal and origin evidence are available.
- Harness: every cable, connector, fuse, switch and protection device is a BOM line with ratings, endpoint IDs and routed CAD instance.
- Serviceability: replaceable modules, keyed/locking connectors, controlled fasteners, accessible service panels and documented replacement procedures.

## 6. Prototype 1 non-China gate (ZCOR-6)

A line is eligible only when all are true:
- actual COO is not China;
- manufacturing site is identified and verified;
- manufacturer and all relevant ownership/control/JV relationships pass PUI89 screening;
- critical upstream materials and sub-tier components are traceable and do not violate the China-origin/control exclusion;
- exact MPN/lot and supporting documents match the supplied unit;
- engineering fit and safety acceptance pass.

If any condition is missing or ambiguous, status is HOLD. If any condition proves China origin/control, status is REJECT. No exception by distributor location, brand nationality, price, urgency or local assembly.

## 7. CAD and configuration consequences

The mechanical master must be rebuilt/updated against the approved premium BOM, not vice versa. Each purchased item must have exact geometry or a controlled envelope with evidence. Each fabricated item must have material grade, process, tolerance, finish, inspection and mass properties. The assembly and BOM must reconcile one-to-one by permanent Part ID and installed Instance ID.

No fabricated CAD geometry may imply an unselected purchased component. Unknown dimensions remain explicit interface envelopes marked HOLD. Do not freeze the 270 × 320 × 304 mm target if premium components, thermal clearances, privacy shutters or service access cannot fit safely; submit a dimension-change proposal for Founder approval instead of shrinking clearances or downgrading materials.

## 8. Prototype 1 release gates

| Gate | Required evidence | Current status |
|---|---|---|
| P1-G0 Product requirements / ODD | Approved use cases, floor conditions, speed, runtime, payload, environment | OPEN / HOLD |
| P1-G1 Architecture | Chassis, drive, battery, compute, sensor, privacy architecture | OPEN / HOLD |
| P1-G2 Premium material specification | Exact grade, process, thickness, test evidence, supplier and COO | OPEN / HOLD |
| P1-G3 Non-China supplier qualification | MPN, manufacturing site, lot COO, ownership and sub-tier evidence | OPEN / HOLD |
| P1-G4 Complete BOM | All buy/make items, quantities, CAD instances and costed quotations | OPEN / HOLD |
| P1-G5 CAD/DFMA | Native editable assembly, STEP, drawings, tolerances, exploded view and service access | OPEN / HOLD |
| P1-G6 Analysis | Loads, strength, stability, thermal, power, braking, mass/CoG | OPEN / HOLD |
| P1-G7 Safety/privacy | E-stop, safe states, camera shutters/inhibits, battery/electrical risk | OPEN / HOLD |
| P1-G8 Prototype build | Controlled build record, as-built serial/lot configuration | NOT STARTED |
| P1-G9 Verification/validation | Procedures, instruments, raw results, failures/CAPA and owner review | NOT STARTED |
| P1-G10 Manufacturing release | Approved supplier/process, controlled drawings/BOM, inspection and change control | NOT AUTHORIZED |

## 9. Commercial and execution boundary

This document authorizes engineering research and design rework only. It does not authorize purchase, supplier contact, paid tools/services, prototype fabrication, or production. Keep all cost estimates clearly separated from approved BOM values. Obtain quotations only after the technical configuration and origin requirements are defined and only with explicit Founder authorization.

**Decision:** Prototype 1 is premium-grade and Non-China by design. Existing provisional low-cost or unknown-origin candidates are not approved. No specific component, material supplier, or physical design is yet certified as passing this baseline.
