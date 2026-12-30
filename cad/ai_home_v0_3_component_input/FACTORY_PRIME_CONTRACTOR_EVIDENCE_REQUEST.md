# AI HOME — Prime Contractor Component & Provenance Evidence Request

**Document status:** controlled engineering request / draft for supplier engagement.  
**Product status:** PRE-EVT / NOT READY FOR MANUFACTURE.  
**Sourcing policy:** Non-China mandatory. China-origin and China-controlled inputs are excluded. Unknown origin or control is HOLD.  
**Commercial effect:** information request only. This document is not an RFQ, purchase order, nomination, authorization to buy samples, or authorization to fabricate.

## 1. Purpose and prime-contractor model

PUI89 seeks one capable, accountable prime contractor to coordinate the AI HOME mechanical, electrical, battery, sensing, compute, harness, enclosure and verification work. The prime contractor may propose and manage specialist sub-suppliers, but remains responsible for delivering a complete, traceable engineering evidence package and resolving supplier gaps.

The prime contractor must not treat its own country, brand nationality, distributor location, shipping origin, or final assembly location as proof of component origin or ownership. It must disclose the actual legal manufacturer, actual manufacturing site, controlling ownership, relevant sub-tier suppliers, and material/process provenance.

The prime contractor may propose technically equivalent alternatives where an exact candidate is unavailable. Each alternative must be submitted as a separate exact MPN/revision/options package and remain HOLD until independently reviewed. No silent substitutions.

## 2. Required response for every physical component

Provide one record per exact orderable MPN, revision and option configuration:

1. Legal manufacturer name, registration jurisdiction/number, official website and responsible contact.
2. Exact MPN, revision, option codes, lifecycle status and manufacturer product label example.
3. Manufacturer-issued datasheet, dimensioned drawing, installation/manual document and applicable declarations/test reports.
4. Native editable CAD and neutral STEP for the exact variant; state CAD revision and units.
5. Overall XYZ dimensions, mass, datum system, mounting pattern, connector locations, keep-outs, tolerances and service access.
6. Electrical ratings, pinout, continuous/peak/startup current, protection, thermal limits, communications and software/firmware dependencies, as applicable.
7. Mechanical ratings: torque-speed-duty, radial/axial loads, bearing life, brake/holding behavior, shock/vibration and ingress protection, as applicable.
8. Actual country of origin for the supplied exact item and the specific legal/manufacturing site; provide manufacturer-issued origin declaration or appropriate customs/manufacturing evidence.
9. Ultimate beneficial ownership and control chain sufficient to assess China ownership/control; identify parent entities and material control rights.
10. Relevant sub-tier suppliers and origin for cells, magnets, semiconductors, motors, gearboxes, PCBs, batteries, structural materials and other critical inputs/processes.
11. Evidence IDs mapped to each claim; original documents retained unedited; SHA-256 calculated from received bytes.
12. Exceptions, redactions, inaccessible sub-tier data, conflicting claims and expiry/validity dates. Do not replace missing information with an assertion or checkbox.

## 3. Non-China decision rules

- China-origin or China-controlled component, material, subassembly, manufacturing process or supplier: **REJECT**.
- Unknown or conflicting country of origin, manufacturing site, ownership/control, or critical sub-tier provenance: **HOLD**.
- “Designed in”, brand headquarters, distributor address, shipping country, final assembly country, or a generic supplier declaration without exact part/site scope: insufficient by itself.
- A prime contractor's signed statement is useful accountability evidence but does not replace underlying manufacturer, registry, site, and sub-tier records.
- If a sub-tier refuses disclosure, the prime contractor must identify the exact undisclosed scope, explain why it cannot be obtained, provide alternative independently checkable evidence, and propose a replacement source. The affected item remains HOLD until PUI89's independent review accepts the evidence or a replacement is selected.
- No waiver of the Non-China exclusion is implied. Any proposed exception must be explicit, bounded, and separately approved by PUI89 before it can change status; a prohibited China-origin/control finding is not an acceptable exception under the current policy.

## 4. Product-level engineering inputs requested

The prime contractor shall review the current AI HOME requirements and return a gap/contradiction register before freezing component selection. At minimum address:

- Mass budget: current target approximately 6 kg; 10 kg ceiling. Do not silently revise either. Provide subsystem allocation, mass reserve, measured component masses and assembled mass estimate with uncertainty.
- Mechanical architecture: four-wheel indoor robot concept; propose and justify drive topology, wheel diameter, track/wheelbase, ground clearance, turning behavior, service access and mounting datums.
- Motion: speed, acceleration/deceleration, braking/holding, threshold/gap and slope capability, floor friction assumptions, duty cycle and load cases.
- Battery/power: runtime, average/peak load, startup/stall current, chemistry, pack voltage window, cell configuration, BMS, charger, fusing, thermal protection and transport evidence.
- Compute/sensors: workload, compute thermal/power, sensor field of view/range/resolution, blind zones, update rates, interfaces and mounting.
- Privacy: no face recognition; provide physical camera privacy shutter and hardware capture-inhibit architecture with testable states.
- Environment: indoor operating conditions, temperature/humidity, liquid/dust exposure, cleaning and service-life assumptions.
- Safety/cybersecurity: hazard analysis, safe-state behavior, emergency stop / motor disable, fault handling, update/security lifecycle and verification plan.

Where product-level requirements are not frozen, identify the decision, evidence needed, owner and downstream impact. Do not invent values to complete the design.

## 5. Required deliverables from the prime contractor

A. Supplier and provenance dossier: supplier tree, legal entities, ownership/control, manufacturing sites, critical sub-tier and material/process origins, evidence register and exceptions.

B. Real component intake package: populated component, interface and evidence registers; exact MPN/revision; original datasheets/drawings/declarations; native CAD + STEP; dimensions/mass/datums; electrical/mechanical limits; SHA-256 manifest.

C. Product architecture: requirements traceability, mass/power budgets, interface control document, block diagrams, harness architecture, safety architecture and controlled design assumptions.

D. Product CAD: native editable assembly with linked part files, exact component geometry, coordinate/datums, assembly instance register, exploded view, service access and revision-controlled exports. Reference-envelope geometry must not be represented as a product assembly.

E. Verification: exact-solid interference/contact/clearance reports, per-part mesh checks, tolerance stack, serviceability, mass/CG/stability, structural FEA with validated loads/materials/mesh convergence, thermal analysis, electrical/power tests, battery/BMS safety evidence, safety/cybersecurity verification and physical EVT plan/results when separately authorized.

F. Manufacturing engineering: DFMA, process flow, inspection/control plan, critical-to-quality dimensions, calibration needs, traceability, end-of-line tests, packaging and repair/service plan. These are design deliverables only until release gates close.

G. Open-item closure: one action register with item, evidence required, responsible party, due date, result, reviewer and residual risk. Distinguish CLOSED, HOLD, NOT RUN and NOT APPLICABLE with justification.

## 6. Evidence acceptance and independent review

PUI89 will check each claim against the source appropriate to that claim. Hashes establish file integrity, not authenticity or truth. A structurally complete upload is only READY FOR INDEPENDENT ENGINEERING REVIEW; it is not component approval or engineering PASS.

No component enters the approved product assembly until its exact identity, technical fit, interfaces, mass/power, provenance and evidence lineage have been independently reviewed. Provisional alternatives may be placed in a separate sandbox/configuration study only, never mixed into the approved assembly or BOM.

## 7. Commercial and authorization boundary

This is a no-cost information and capability request at this stage. Do not incur costs, order samples, reserve production capacity, purchase components, fabricate parts, energize/charge hardware, or conduct powered motion without a later written PUI89 authorization after the relevant gates and commercial safeguards are reviewed.

A supplier's inability to provide complete sub-tier evidence must be disclosed early. The prime contractor should search for replacement sources and propose the strongest verifiable evidence available; it must not claim complete Non-China verification where evidence is incomplete.

## 8. Prime contractor response format

Return:
- Company legal identity, ownership/control declaration and manufacturing/engineering site list.
- Relevant product engineering and low-volume prototype capability, with named accountable engineering lead.
- Proposed specialist supplier map and Non-China screening method.
- A sample anonymized evidence package showing exact MPN-to-CAD-to-COO/site/ownership traceability.
- A gap-by-gap response to Sections 2–5, explicitly marking what can and cannot be evidenced.
- A no-cost initial engineering review proposal; do not submit paid scope or commercial commitment as if approved.
