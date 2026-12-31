# PUI89 AI HOME — Prototype 1 Premium Materials & Non-China Supply Standard

**Document ID:** P89-HOME-MAT-001  
**Version:** 1.0  
**Issued:** 31 December 2026  
**Applies to:** First physical prototype (Prototype 1), all materials, components, subassemblies, manufacturing inputs, tools and suppliers  
**Status:** DESIGN REQUIREMENT / ZERO-COST PREPARATION / NO APPROVED BOM / NO PROCUREMENT

## 1. Founder direction

Prototype 1 shall not use China-origin or China-controlled materials, parts, components, subassemblies, equipment, manufacturing inputs, software, firmware, model weights, cloud services or suppliers. Replace any earlier low-grade or China-sourced proposal with a premium, production-grade specification. Do not downgrade material grade, battery quality, electrical protection, safety, durability, thermal performance or traceability to reduce cost.

This is a quality and eligibility requirement, not a claim that a compliant supplier or BOM has already been found. Unknown, conflicting or unverifiable origin, manufacturing site, beneficial ownership or control is **HOLD / NOT VERIFIED**.

## 2. Quality baseline for engineering design

The following are candidate engineering specifications for evaluation, not released selections or evidence of suitability until the load cases, geometry, environment and applicable standards are reviewed.

| Subsystem | Premium baseline to evaluate | Required evidence before approval |
|---|---|---|
| Primary chassis / structural deck | 6061-T6 or 6082-T6 aluminium alloy, selected thickness/section from load, stiffness, fatigue and joining analysis | Mill test certificate, alloy/temper, heat/lot traceability, actual mill and manufacturing site, dimensional inspection, corrosion/joint review |
| Secondary brackets / panels | 5052-H32 or 6061-T6 aluminium as appropriate to forming vs stiffness | Material certificate, thickness, forming/process evidence, lot traceability and origin |
| Fasteners / inserts | A4/316 stainless steel where corrosion exposure requires it; strength class and dissimilar-metal isolation selected by joint calculation | Manufacturer, exact grade/class, certificate, lot traceability, torque/joint design and galvanic-corrosion review |
| Outer enclosure | Engineering-grade PC-ABS with verified flame rating at the actual finished wall thickness, or a designed aluminium enclosure where impact/thermal analysis favours it | Exact resin/compound manufacturer and grade, UL file or equivalent verifiable test record, wall-thickness conditions, UV/chemical/impact data, origin |
| Seals / gaskets | Application-rated silicone (VMQ) or EPDM selected for temperature, compression set, cleaning agents and service life | Compound grade, datasheet, compression-set/temperature data, batch and manufacturing-site traceability |
| Wheels / tyres | Non-marking polyurethane tread with a mechanically robust, traceable hub; hardness and diameter determined by floor, load, noise and traction tests | Exact compound/hardness, load rating, wear/chemical data, hub material, manufacturer and origin |
| Wiring / connectors | Properly rated flexible copper conductors and industrial-grade keyed/locking connectors; ratings selected from current, temperature, bend radius and fault analysis | Exact cable/connector MPN, conductor and insulation specification, voltage/current/temperature ratings, flame/flammability evidence where applicable, certificates and origin |
| Battery / BMS / charger | Cells from a verified established manufacturer; chemistry and series/parallel configuration selected by energy, peak current, cycle life and thermal-safety analysis; matched BMS, charger, fuse and enclosure | Exact cell MPN, manufacturer and cell-manufacturing site, batch traceability, datasheets, applicable IEC 62133-2 and UN 38.3 evidence, BMS/charger compatibility, protection and thermal test records |
| Motors / gearboxes / encoders | Industrial-grade units sized by torque-speed-duty-cycle and thermal calculations, with documented lifecycle and service support | Exact manufacturer/MPN/revision, rated and peak data, thermal/duty limits, datasheet, factory site, origin and ownership/control |
| Sensors / compute / electronics | Industrial or professional-grade components selected by measurable accuracy, lifecycle, environmental rating, security and local/offline capability | Exact manufacturer/MPN, datasheets, calibration evidence, firmware/software provenance, lifecycle, origin and ownership/control |

Material grade alone does not establish product safety or quality. Final selections must pass design-specific structural, thermal, electrical, chemical, wear, corrosion, serviceability and verification reviews.

## 3. Non-China eligibility and chain of custody

For every line item and every sub-tier, record:
- exact manufacturer, MPN/model/revision and item description;
- country of origin of the finished item and each critical material where applicable;
- actual manufacturing, cell-fabrication, assembly and finishing sites;
- authoritative COO/manufacturer declaration and supporting certificate;
- supplier legal entity, parent, beneficial owners, controllers and relevant joint ventures/strategic/manufacturing partnerships;
- sub-tier manufacturers and distributors, not merely the final seller;
- datasheet, safety/compliance certificates, lot/batch and date checked;
- firmware, software, model-weight and cloud provenance where applicable.

A Thai distributor, non-China brand headquarters, European/Japanese/Korean design address, or final assembly outside China does not by itself prove non-China origin or non-China control. Repackaging, relabelling or final assembly cannot be used to conceal prohibited origin. Any prohibited or unknown input blocks that BOM line.

## 4. Selection and substitution rules

1. Prefer the highest technically justified grade that meets or exceeds the approved requirement; no cost-driven downgrade.
2. Compare alternatives using datasheets, certificates, lifecycle, repairability, availability and evidence quality—not marketing claims.
3. No generic or untraceable battery cells, BMS, charger, motor, gearbox, connector, cable, sensor or fastener.
4. No substitution by a supplier or fabricator without written engineering review and origin re-screening.
5. Keep unverified lines marked **HOLD**; do not average or waive a failed origin gate.
6. Record mass and cost implications, but do not trade away safety or material integrity to hit the 4–6 kg target.
7. A material certificate or supplier declaration must correspond to the actual delivered batch/lot, not merely a similar product family.

## 5. Zero-cost preparation boundary

This standard authorises specification, desk research, document review and internal BOM preparation only. It does not authorise supplier outreach, RFQ, paid samples, material orders, tooling, factory deposits, prototype fabrication, contracts or pre-orders. No new expenditure or commitment is permitted under the current Zero-Cost Preparation phase.

## 6. Release gates

A line can move from HOLD only when its exact technical specification, manufacturer, manufacturing site, COO, ownership/control, certificates, sub-tier traceability and design suitability are evidenced and reviewed. The complete Prototype 1 BOM must then pass independent supply-chain review before any procurement approval.

**Current result:** premium material requirements DOCUMENTED; actual manufacturer-approved material/component BOM = 0 verified; supplier and COO/ownership clearance = 0 verified; procurement = HOLD; manufacturing = HOLD. No claim of China-free construction or physical prototype is made.

**Build. Prove. Deliver.**
