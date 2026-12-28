# AI HOME — Controlled Product Dimensions & Floor Capacity Baseline v1.0

**Control date:** 2026-12-29  
**Status:** PROPOSED ENGINEERING BASELINE — NOT MEASURED / NOT PHYSICALLY VALIDATED  
**Applies to:** AI HOME only. This is the common reference for product README files, CAD readmes, engineering documents and website wording.

## 1. Product size and mass

| Parameter | Controlled target | Status / interpretation |
|---|---:|---|
| Width (W) | 270 mm (27.0 cm) | Nominal design target |
| Depth (D) | 320 mm (32.0 cm) | Nominal design target |
| Height (H) | 304 mm (30.4 cm) | Nominal design target |
| Complete robot mass | 4–6 kg | Target including battery and all installed hardware |
| Maximum complete mass | 10 kg | Design ceiling, not operating target |
| Payload | TBD | Separate from robot mass; not approved |

The broader envelope band remains W 250–280 mm, D 300–330 mm, H 300–350 mm. The nominal target above is a point within that band; it does not imply the CAD or hardware currently meets it.

## 2. CAD evidence boundary

The Rev X2 exported STL currently measures **270 × 320 × 262 mm** (W × D × H). The target height is 304 mm, so the current exported solid is **42 mm below the nominal height target**. The preview-only envelope is not included in that STL. The Rev X2 geometry is preliminary and must not be described as a dimensionally closed product assembly or manufacturing release. This discrepancy must be resolved in the native CAD source and verified by export before design freeze.

Historical R05/reference CAD dimensions such as 260 × 315 × 334 mm and older envelope-only models remain historical source facts only; they are not the current nominal product target and must be labelled by revision/source whenever cited.

## 3. Floor capacity and unit allocation

**Planning target: 150 m² per robot on one accessible indoor floor.**

**Allocation rule: one robot is assigned to one floor only.** One robot must never be counted as serving multiple floors. A single floor may require multiple robots if its accessible area exceeds the planning target.

Preliminary arithmetic only: robot count per floor = ceil(accessible floor area / 150 m²). Calculate each floor independently and sum the per-floor allocations. Example: a 310 m² floor gives 3 planning assignments; two floors of 80 m² each give 1 robot per floor (2 total).

The 150 m² value is a design-and-validation target, not measured coverage, validated patrol performance, a safety guarantee, or an approved customer-facing claim. Representative 50, 100 and 150 m² tests remain NOT RUN. Effective service area depends on mapped accessibility, closed rooms, obstacles, sensor visibility, patrol schedule, battery reserve, docking and uptime.

## 4. Required wording in all related documents

- State dimensions as **270 × 320 × 304 mm nominal design target**, and mass as **4–6 kg target; 10 kg maximum design ceiling**.
- Explicitly state that these values are not measured prototype specifications.
- State capacity as **150 m² per robot per accessible floor — design target, not validated**.
- State allocation as **one robot per floor assignment; a large floor may need multiple robots; one robot never covers multiple floors**.
- Preserve historical CAD figures only with their source/revision and historical/reference label.
- Do not state or imply EVT, DVT, PVT, manufacturing release, certification or mass-production approval.

## 5. Open closure items

1. Correct native CAD and STL height discrepancy; confirm complete external features.
2. Reconcile CAD instances to BOM and assembly register.
3. Select exact components and verify manufacturer, MPN, manufacturing site, COO and ownership evidence; non-China origin remains a mandatory gate.
4. Close component mass ledger, battery, drive/braking, centre of gravity, stability and payload calculations.
5. Freeze sensor configuration, operating domain and area test acceptance criteria.
6. Run repeatable physical area trials and record accessible/patrolled/observed area, route completion, battery, docking and failures.

**Release status:** HOLD. This baseline harmonises documentation only; it does not close engineering gates or prove product performance.