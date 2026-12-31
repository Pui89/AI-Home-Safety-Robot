# AI HOME Rev X1 — Engineering Gap Closure Register

**Record ID:** P89-AIHOME-GAP-20261231  
**Review date:** 31 December 2026  
**Design authority:** GPT/PUI89  
**Release:** HOLD — NOT FOR MANUFACTURE  
**Purpose:** One explicit closure list for the eleven engineering/factory gates that prevent a controlled Prototype 1 build.

## Decision rules

- Unknown, missing, conflicting or unauthenticated evidence remains **HOLD**.
- No placeholder geometry, synthetic vendor data, guessed MPN, assumed COO, inferred ownership, invented mass properties or unmeasured test result may be promoted to a real design input.
- SHA-256 proves file identity/integrity only; it does not prove the issuer, truth or legal status of the document.
- A software test, CAD import, simulation or document review is not a physical test or safety certification.
- No external contact, controlled CAD disclosure, RFQ, purchase, procurement, fabrication, assembly or powered test is authorised by this register.
- GPT/PUI89 owns all digital engineering and design decisions. A future factory only performs the approved physical build and returns factual as-built and test evidence.

## Gate-by-gate closure status

| ID | Gate / required deliverable | Current verified state | Status | Evidence required to close |
|---|---|---|---|---|
| G-01 | Exact component MPN, official datasheet, STEP and COO | Assembly manifest contains zero approved components. The shared CadQuery/FreeCAD provenance gate now requires exact-MPN manufacturer datasheet and STEP source records, lot/site-specific COO evidence (country + manufacturing site + lot/serial), legal-entity beneficial ownership/control chain with as-of date, and a separate PUI89 Founder approval record. Every evidence file is SHA-256 checked; source URL/issuer/type/date/MPN metadata must match. Test fixtures are rejected in production mode. This validates record completeness and integrity, not document authenticity or truth; human source review remains mandatory. Exact manufacturer candidates now researched across drive motors/gears, passive casters, battery cells (including Molicel INR-21700-P45B with Taiwan factory/certificate evidence), sensors, BMS/motor-driver/charger ICs and DC/DC; see [Component & Supplier Provenance Research Dossier](AI_HOME_REV_X1_COMPONENT_RESEARCH_CANDIDATES_20261231.md). Some official STEP files/datasheets are linked; some CAD downloads are login-gated. The new gate prevents any candidate from entering either CadQuery or FreeCAD without all five evidence classes and explicit Founder approval. No part has passed exact lot COO/sub-tier provenance and technical interface review. | HOLD | For every line item: exact manufacturer and MPN/revision; official datasheet and dimensioned drawing; manufacturer STEP matching the exact variant; lot/site-specific COO; critical subassembly/material origin; lifecycle and interface data; independent evidence review and Founder approval. |
| G-02 | Supplier legal ownership, beneficial control and Non-China evidence | Public ownership findings now recorded for maxon (Braun family), Blickle (family-owned), FAULHABER (independent family-run), Bosch parent (foundation/family voting structure), Saft (TotalEnergies subsidiary), and Molicel/E-One Moli (TCC Group subsidiary with Taiwan manufacturing sites). However no exact delivered-lot COO, complete sub-tier/input-origin map and policy-complete beneficial-control review is closed. Molicel's 2024 IEC certificate names a Taiwan factory for P45B, but TCC subsequently reported a 2025 Xiaogang plant incident and production reallocation to Tainan, and now refers to Malaysia contract manufacturing for mature products. Current P45B site/lot allocation, parent beneficial control and upstream input provenance remain unverified. See component research dossier. | HOLD | Current official corporate registry/shareholding and beneficial-control evidence; actual production site; sub-tier and critical-input map; manufacturer declarations and traceability for each lot; exclude China-origin or China-controlled sources. Unverified origin/control remains rejected or HOLD. |
| G-03 | Native product master assembly with real parts | CI creates and independently reopens a native FreeCAD HOLD reference document. It contains the target envelope and an empty verified-components group; verified component count is 0. | HOLD | Approved STEP files and evidence for each real part; populated native FCStd with stable component identities, placements, assembly constraints, datums, configuration/revision metadata and successful reopen/read-back. |
| G-04 | Detailed 3D CAD, exploded assembly and toleranced 2D drawings | Current STEP/CAD is a 270 × 320 × 304 mm owner-target envelope reference, not chassis or detailed part geometry. | HOLD | Complete editable native part/assembly models; exploded views and BOM balloons; fully dimensioned, datum-controlled, toleranced part/assembly drawings; material, finish, GD&T, critical-to-quality and inspection callouts. |
| G-05 | Collision, clearance and tolerance stack | No complete real-component assembly exists; no product-level collision, service-clearance or tolerance-stack closure is established. | HOLD | Interference report for all relevant pairs; documented intentional contacts; minimum service/thermal/electrical clearances; tolerance stack for critical interfaces; fastener/tool/service access review; approved resolution of every failure. |
| G-06 | Verified mass, CoG, wheel loads and stability | Component masses and installed coordinates are not verified. Existing calculators are software capability only; no measured product mass/CoG or validated four-corner load distribution. | HOLD | Exact component and fastener mass sources; released geometry/locations; calculated and then measured total mass and CoG; wheel/corner reactions with justified compliance/preload model; payload, slope, tipping, braking and stability verification. |
| G-07 | Structural, fastener, material and thermal analysis | No approved material/fastener schedule, complete load cases or validated physical geometry for final analysis. | HOLD | Material certificates/specifications; fastener grades, engagement and torque basis; load cases and safety factors; hand calculations and/or validated FEA; joint, fatigue, impact and thermal analyses; physical correlation where required. |
| G-08 | Electrical schematic, PCB, harness, battery/BMS and charger | Electrical architecture is a working baseline only. No released circuit/PCB/harness or exact qualified battery/BMS/charger set. | HOLD | Complete schematics, PCB source/fabrication outputs, harness drawings/pinouts, connector and wire specifications, fuse/protection design, exact MPN datasheets, battery chemistry/pack safety evidence, BMS/charger compatibility and electrical/thermal verification. |
| G-09 | E-stop and hardware capture-inhibit | Requirements are documented; no physical implementation or verification evidence. | HOLD | Defined safety architecture and failure-state behaviour; independent hardware inhibit path; schematic and component evidence; documented test setup/instrument calibration; physical fault-injection and verification records proving motors de-energise and camera capture is physically inhibited under defined faults. |
| G-10 | Physical EVT and mobility/safety tests | No physical prototype and no physical EVT data. | HOLD | Approved G2 build; controlled prototype configuration; calibrated instruments; GPT/PUI89-approved procedures and acceptance limits; raw data for electrical, battery, thermal, E-stop, privacy, mobility, braking, stability, obstacle/contact, recovery and endurance tests; closed failures and retests. |
| G-11 | Factory qualification and G2 release | Synergy, AIR-QC, ANCA, Korat Matsushita, NKE and other entities are research leads only. No supplier qualification or external engagement is approved. | HOLD | Founder-authorised due diligence; legal entity and ownership/control checks; physical-site audit; full sub-tier and Non-China supply-chain evidence; capability/certification scope and comparable prototype evidence; build-only responsibility acceptance; controlled quote/terms; complete G2 design/BOM/process/inspection/test readiness review; separate written purchase/build authorisation. |

## Dependency order

1. Close G-01 and G-02 before accepting any component as a CAD/BOM input. The 31 Dec 2026 candidate discovery dossier improves research coverage but does not approve any candidate.
2. Close G-03 and G-04 using only those approved components and released interfaces.
3. Close G-05, G-06 and G-07 against the same controlled assembly revision.
4. Close G-08 and G-09 through schematic/design review and physical safety verification.
5. Close G-11 and the complete G2 review before any purchase or fabrication.
6. Execute G-10 on the authorised physical prototype; retain raw evidence and close all failures before handover or any later release decision.

Parallel work is allowed only where dependencies are independent (for example, research on different component families, drafting verification procedures, and desk-screening public factory capability). No parallel task may bypass a prerequisite or promote an unverified candidate.

## Software evidence — separate from engineering gates

The latest Full Fast Track Run #57 on tested head `1d6e4285aa02e37ad60add3df56074301cca0499` completed all three jobs successfully: 93 automated tests (69 repository Python + 24 CadQuery), reference drawing validation, repository hygiene/security checks, native FreeCAD HOLD generation and independent second-process reopen. The reopen evidence explicitly reported zero verified components. CadQuery and FreeCAD now share a strict provenance gate requiring exact-MPN datasheet and STEP evidence, lot/site-specific COO, beneficial ownership/control chain and separate PUI89 Founder approval metadata. Test-only fixtures are rejected by production paths. Evidence: https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52986430550 ; artifact: https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52986430550/artifacts/18338088331.

A passing software workflow cannot close G-01 through G-11.

## Current disposition

**Software/CAD automation:** Full Fast Track Run #57 passed (93 automated tests); the shared provenance gate, China/PRC and PRC-controlled territory origin-code rejection, native FreeCAD generation and second-process reopen are tested.  
**Component research coverage:** expanded with exact official-source candidates; all remain RESEARCH_ONLY / HOLD. No item is added to the manifest.
**Product engineering:** HOLD.  
**Factory qualification:** HOLD.  
**G2 / manufacturing release:** HOLD.

This register is a controlled gap list, not a manufacturing package, supplier instruction, purchase request or approval to build.


## Additional implementation — strict provenance intake gate

Commit `5eb69f5cc9047d9b2b51b4d5432397a87b79c4fc` adds the shared evidence gate and regression coverage. The gate now requires manufacturer datasheet + exact STEP source + lot/site-specific COO + beneficial ownership/control chain + explicit PUI89 Founder approval. Evidence metadata must identify HTTPS source, issuer, evidence type, date, manufacturer and exact MPN; file hashes are verified. Synthetic fixtures can only be used through an explicit test-only option and are never accepted by production paths.

**Important limitation:** SHA-256 proves bytes have not changed since the recorded digest; it does not authenticate the issuer or establish the truth of a document. Human verification of source authority, currentness, site/lot linkage and legal ownership is still required. No components were added to the manifest.


Run #57 software evidence: 69 repository Python tests + 24 CadQuery tests = 93 PASS; repository audit 154 files / 0 errors / 0 warnings; lightweight security baseline PASS; native FreeCAD reopen PASS in a second process. Artifact: https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52986430550/artifacts/18338088331. The empty manifest remains unchanged and verified component count remains 0.
