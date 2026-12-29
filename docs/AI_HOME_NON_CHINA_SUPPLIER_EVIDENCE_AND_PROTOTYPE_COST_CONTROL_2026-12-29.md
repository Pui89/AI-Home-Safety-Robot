# AI HOME — Non-China Supplier Evidence and One-Prototype Cost Control Standard

**Date:** 29 December 2026  
**Status:** INTERNAL PROCUREMENT CONTROL / NO SUPPLIER OR PART APPROVED  
**Purpose:** Prevent prohibited-origin purchases, counterfeit/ambiguous parts, unplanned minimum orders, hidden factory charges and premature Founder cash commitments.

## 1. Mandatory sourcing policy

A component is eligible for consideration only when the evidence establishes all relevant dimensions of origin and control. A brand's headquarters, seller's address, dispatch country or final assembly country does not prove the origin of the item or its subcomponents.

The project restriction applies to:
- hardware and electronic components;
- mechanical parts, materials and raw stock;
- batteries, cells, motors, sensors, connectors, wiring and PCBs;
- subassemblies and contract-manufactured assemblies;
- manufacturing equipment/process inputs where they become part of or materially determine the product;
- critical sub-tier suppliers and material sources;
- supplier ownership, beneficial control, joint ventures and strategic control relationships.

If a required fact cannot be established from reliable evidence, status is **HOLD — ORIGIN NOT VERIFIED**. No exception is implied by a low price or urgent lead time.

## 2. Evidence hierarchy

Accept evidence in this order, subject to item-specific applicability:

1. Manufacturer-controlled datasheet, drawing, product page and formal product-change/lifecycle notice.
2. Manufacturer declaration identifying exact MPN, revision, manufacturing site and COO.
3. Supplier/manufacturer traceability records, lot/batch labels and certificates of conformity.
4. Country-of-origin certificate or customs/manufacturing documentation that identifies the exact supplied item.
5. Written sub-tier and material-origin declarations for critical components.
6. Ownership/control evidence from authoritative company registries and formal corporate disclosures.

A distributor listing may help discover a candidate but is not sufficient to approve MPN, origin, performance or compliance. Screenshots without source, date, model identity and revision are not accepted as durable evidence.

## 3. Per-line evidence record

Use the existing controlled Master BOM and its evidence-link fields. Do not create a competing BOM. For each BOM line, record:

| Field | Entry rule |
|---|---|
| BOM item ID | Must match controlled BOM exactly |
| Description / function | Requirement served and subsystem |
| Manufacturer legal name | Not the marketplace or reseller name |
| Exact MPN / revision | Exact suffix and configuration; no family-level approximation |
| Primary datasheet/drawing | URL or controlled file, revision and retrieval date |
| Manufacturing site | Exact plant/site; unknown = HOLD |
| COO | Evidence type, issuing party, date and exact item identity |
| Critical sub-tier | Supplier and origin for critical subassemblies |
| Material origin | Relevant raw material/grade and mill/source where required |
| Ownership/control | Screening result and evidence date |
| Ratings | Continuous/peak, environmental, mechanical, safety and derating limits |
| Dimensions / mass | Manufacturer drawing or measured inspection evidence |
| Lifecycle | Active status, PCN/EOL policy, expected availability |
| Compliance | Declaration/certificate number, exact model scope and validity |
| Commercial | Dated written quote, currency, MOQ, lead time, Incoterms, validity |
| Alternate | Exact alternate and qualification evidence; otherwise none |
| Approval state | DISCOVERY / EVIDENCE PENDING / REVIEW / APPROVED / REJECTED |
| Reviewer/date | Named accountable reviewer and decision date |

## 4. Supplier questions to be answered in writing

1. Are you the manufacturer, authorised distributor, broker or reseller?
2. What is the exact manufacturer legal entity and manufacturing site for this exact MPN and revision?
3. What is the country of origin for customs purposes, and what document supports it?
4. Where are critical subassemblies and raw materials sourced and processed?
5. Does any China-origin hardware, material, subassembly or manufacturing input enter the supplied item?
6. Does any prohibited ownership, beneficial control, joint venture or strategic control relationship apply to the manufacturer, supplier or relevant subcontractor?
7. Can each delivered lot be traced to manufacturer, site, date/lot code and COO evidence?
8. Will you notify PUI89 before any site, material, sub-tier, process, MPN or revision change?
9. Can you provide the primary datasheet, controlled drawing, certificate of conformity and applicable compliance declarations?
10. What are the MOQ, quote validity, lead time, warranty, PCN/EOL notice and return terms?

A supplier's unsupported “not made in China” statement is insufficient for final approval.

## 5. One-unit prototype cost model

Maintain a quote comparison using actual dated offers. Do not insert guessed prices. Separate mandatory prototype cost from optional production investment.

**Founder cash requirement = deposits + milestone payments due before delivery + approved direct purchases + freight/tax + test/calibration charges + contingency approved by Founder.**

**Comparable total prototype cost = engineering/NRE + materials + bought-out components + fabrication + assembly + integration + software + verification/testing + calibration + fixtures/tooling + freight + duties/tax + spares + expected rework exposure.**

Track separately:
- reusable tooling versus one-off tooling;
- engineering deliverables that become PUI89-owned assets;
- optional production preparation;
- recurring unit cost (not mixed with one-off NRE);
- refundable deposits and cancellation exposure;
- payment timing and cash-flow peak.

Do not present a single “prototype price” without a scope and exclusions breakdown.

## 6. Cost-down decision rules

Evaluate in this order:

1. Remove scope that is not required for the defined prototype acceptance, while preserving all safety and core requirements.
2. Reuse standard non-China components and common interfaces where technically equivalent.
3. Use standard stock dimensions and standard fasteners.
4. Design parts for standard laser/waterjet, bending, machining or additive processes as appropriate to load and tolerance.
5. Defer production tooling and cosmetic refinement that is not necessary for engineering validation.
6. Reduce part count and assembly operations only when serviceability, safety and inspection are not worsened.
7. Consolidate procurement where traceability, quality and lead time remain acceptable.
8. Negotiate payment milestones and supplier-held inventory only with clear ownership, traceability and cancellation terms.
9. Compare alternative processes with a written technical rationale and inspection plan.
10. Reject any “saving” achieved by weakening safety factors, battery protection, braking, E-stop, inspection, material quality, test coverage or origin restrictions.

## 7. Quote request structure for the future prime contractor

The future RFQ should request one accountable prime contractor to quote one integrated engineering prototype, with any specialist subcontractors disclosed. The quotation must itemise:

- project management and engineering;
- CAD/drawing completion, if any gap remains;
- materials and raw stock;
- exact purchased components and MPNs;
- fabrication per part/process;
- assembly and wiring;
- software/firmware integration;
- fixture/tooling and ownership;
- incoming, in-process and final inspection;
- electrical, functional, safety and endurance tests;
- calibrated test equipment and certificates;
- packaging, shipping, duties/tax;
- warranty, spare parts and after-sales support;
- subcontractor identity and location;
- exclusions, assumptions, deviations and risks.

Request at least three compliant scenarios where feasible:
- **A:** minimum tooling, one-off prototype process;
- **B:** alternate standard process with lower total cost or shorter lead time;
- **C:** optional production-oriented tooling, separately priced and excluded from prototype baseline.

All scenarios must satisfy the same technical and safety acceptance requirements.

## 8. Contract and payment controls

- One prime contractor remains accountable for subcontractors and system integration.
- No unapproved substitution or deviation.
- No purchase order before exact BOM revision and origin evidence approval.
- No open-ended time-and-materials engineering without a cap, deliverables and approval gate.
- Payments are linked to accepted milestones and objective evidence.
- Hold final payment until native files, as-built configuration, test data, calibration records, source code, manuals and deviations are delivered.
- Require written warranty, rework responsibility, defect correction and data/IP handover terms.
- Legal ownership/licensing terms must be reviewed before signature; do not assume a quotation transfers IP.

## 9. Current state

No exact component supplier or MPN is approved by this standard. The existing BOM remains HOLD pending line-level evidence. This standard is a procurement control, not a supplier audit, legal opinion, COO certification or approval to buy.

**Disposition: USE THIS STANDARD TO SCREEN EVERY EXISTING AND FUTURE BOM LINE BEFORE PROCUREMENT.**
