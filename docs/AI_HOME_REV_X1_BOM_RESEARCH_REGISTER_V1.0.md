# AI HOME Rev X1 — BOM Research Register V1.0

**Status:** RESEARCH ONLY / NO APPROVED COMPONENTS  
**Non-China gate:** NOT PASSED  
**Procurement / supplier contact:** NOT AUTHORIZED  
**Purpose:** Record traceable candidates without silently promoting them to the production BOM.

## Candidate DRV-CAND-001 — FAULHABER 3274G024BP4 bare BLDC motor

| Field | Evidence found | Assessment |
|---|---|---|
| Manufacturer / legal entity | Dr. Fritz Faulhaber GmbH & Co. KG | Manufacturer identity documented on official site |
| Exact product designation | 3274G024BP4 | Exact 24 V variant listed |
| Manufacturer part number | 3274.00001 | Listed on official product page |
| Nominal voltage | 24 V | Datasheet/product page |
| Rated torque | Up to 158 mNm | Manufacturer rated operating data |
| Rated speed | 8,420 rpm | Manufacturer datasheet at nominal voltage |
| No-load speed | 8,820 rpm | Manufacturer product page/datasheet |
| Diameter × motor length | 32 × 74 mm | Manufacturer product page |
| Motor mass | 325 g | Manufacturer product page/datasheet |
| Housing material | Stainless steel | Manufacturer product page |
| Motor type | Brushless DC servomotor, 4-pole BP4 | Manufacturer product page |
| Gearhead compatibility | Manufacturer lists 32GPT, 32/3R and other families | Compatibility family only; no gearhead selected |
| Actual country of manufacture | UNKNOWN | No part/lot-specific COO supplied |
| Component/subassembly/material origin | UNKNOWN | Supplier declaration and traceability required |
| Corporate ownership / beneficial control | NOT VERIFIED | Manufacturer describes itself as independent/family-run; independent ultimate ownership evidence not established in this review |
| China exposure | OPEN RISK | Official location directory lists FAULHABER Drive System Technology (Taicang) Co., Ltd. in China; this does not prove this motor is China-made, but supply-chain separation must be evidenced |
| CAD packaging status | NOT MODELLABLE YET | Motor outline drawing is available; gearhead, connectors, cable exits, controller and mount interfaces still need exact selection |
| Decision | RESEARCH_ONLY / HOLD | Do not place in assembly, approved BOM or purchasing list |

### Engineering observations

- This is a bare high-speed motor, not a geared wheel actuator. The listed 8,420 rpm rated speed means a compatible gearhead and output-shaft arrangement must be selected and verified before drive calculations or packaging.
- Four bare motors at 325 g each would total 1.30 kg before gearheads, wheels, motor controllers, mounts and wiring. This is a simple mass arithmetic check, not a proposed four-motor architecture.
- Two bare motors would total 0.65 kg before the same omitted items. No motor count is selected.
- The 32 mm diameter and 74 mm motor length alone do not prove fit inside the 270 × 320 × 304 mm provisional envelope.
- Motor rated torque cannot be used as wheel torque without the exact gear ratio, efficiency, duty limits and output-shaft constraints.
- The product page lists matching gearhead families, but no exact gearhead MPN, ratio, mass, dimensions, backlash, continuous output torque or life rating has been approved.

### Evidence links

1. Official product page: https://eshop.faulhaber.com/en/3274G024BP4/3274G024BP4
2. Official dimensional drawing and technical data (PDF): https://www.faulhaber.com/fileadmin/Import/Media/EN_3274_BP4_DFF.pdf
3. Official company profile: https://www.faulhaber.com/en/about-us/company/company-profile/
4. Official global locations (includes China subsidiary listing): https://www.faulhaber.com/en/about-us/locations/
5. Official Germany production location: https://www.faulhaber.com/en/about-us/locations/dr-fritz-faulhaber-gmbh-co-kg-de/

### Required to promote beyond RESEARCH_ONLY

- Written manufacturer confirmation of the exact MPN and exact factory country for the supplied lot.
- COO/lot/serial traceability and declarations for critical subassemblies and materials.
- Full supplier and sub-tier origin disclosure sufficient to screen out China-origin inputs.
- Corporate beneficial-ownership/control evidence acceptable under PUI89 policy.
- Exact compatible gearhead MPN, ratio, drawing, mass, output torque/speed, efficiency, thermal and lifetime data.
- Matching motor controller/encoder, connector and cable part numbers with the same provenance checks.
- Engineering calculation using verified robot mass, wheel radius, target speed, slope, acceleration and braking cases.

**Gate outcome: HOLD.** The candidate is documented for research only. It is not a selected part, not Non-China verified, not procurement-approved and not included in CAD packaging.

---

## Document ownership and completion rule

**Document owner and authoring responsibility: GPT/PUI89.** GPT/PUI89 is responsible for preparing, maintaining, reconciling and technically reviewing this document and its linked engineering evidence. The factory is not the author or design owner; its role is limited to executing the released physical prototype build and returning factual as-built, inspection and physical-test records. GPT/PUI89 will incorporate and evaluate those records in the controlled documentation set.

A document is not considered technically closed merely because it has been drafted. Closure requires its stated inputs, evidence, calculations, reviews, traceability and acceptance criteria to be complete. Unknown values remain TBD/HOLD; no invented MPN, dimensions, origin, performance, test result or certification may be inserted to create an appearance of completion. This document does not authorise procurement, fabrication or physical testing.


---

## Research update — 31 December 2026

A broader exact-part discovery pass has been recorded in [AI HOME Rev X1 Component & Supplier Provenance Research Dossier](AI_HOME_REV_X1_COMPONENT_RESEARCH_CANDIDATES_20261231.md). It adds official-source candidates for maxon EC-i 30 539477, FAULHABER 3274.00001 and 32GPT 24:1, maxon GP 32 HD 526091, Blickle 611061, TENTE 990004471, Saft MP 176065 xtd, Murata US18650VTC6, Molicel INR-21700-P45B (Taiwan manufacturing-site evidence), Sensirion SHT45-AD1B-R2, Bosch BME688, TI BQ76952/DRV8323, ADI LTC4162-L and TRACO POWER TSR 2-2450.

These are research candidates only. Official STEP/datasheet links are listed where found; login-gated CAD downloads are not accessed and no vendor account was created. Actual manufacturing site/lot COO and full sub-tier/input traceability remain unverified for every candidate. The assembly manifest remains empty and the approved component count remains zero. No item has been selected, approved, procured or disclosed to a factory.
