# AI HOME — Controlled Product Dimensions & Floor Capacity Baseline v1.0

**Control date:** 2026-12-29  
**Status:** PROPOSED ENGINEERING BASELINE — NOT MEASURED / NOT PHYSICALLY VALIDATED  
**Applies to:** AI HOME only. This is the common reference for product README files, CAD readmes, engineering documents and website wording.

## 1. Product size and mass

**Single CAD dimension authority:** `cad/AI_HOME_MASTER_ENVELOPE.json`, configuration `AIH-ENV-270-320-304`. Every active/generated AI HOME reference CAD set must use W 270 × D 320 × H 304 mm (X=width, Y=depth, Z=height from floor datum). Do not maintain independent nominal dimensions in individual generators or drawings. Historical measurements remain separately labelled evidence, not alternative targets.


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

## Controlled floor-by-floor capacity allocation — 150 m² planning target

**Rule:** allocate one robot to one accessible indoor floor for up to 150 m² per robot per floor. Calculate each floor independently: robots per floor = ceil(accessible floor area ÷ 150 m²). One robot must never be counted across multiple floors; a floor larger than 150 m² may require multiple robots.

| Example | Planning result |
|---|---:|
| One floor, 100 m² | 1 robot |
| Two floors, 100 m² each | 2 robots total (one per floor) |
| One floor, 300 m² | 2 robots on that floor |

**Evidence boundary:** 150 m² is an unvalidated design/planning target, not measured coverage, a guarantee, a certified capacity or proven performance. The physical 50/100/150 m² trials are NOT RUN. Suitability depends on accessible mapped area, room access, obstacles, sensor visibility, patrol schedule, battery reserve, docking and uptime. Independently certified life-safety devices remain primary. Do not use “guaranteed 150 m² coverage” or “proven 150 m² coverage” in sales materials before representative physical tests.

**Approved future customer-facing wording:** “Plan AI HOME by floor: the design target is one robot for up to 150 m² of accessible indoor area per floor. Larger floors may need multiple units; multi-storey homes are planned floor by floor. Coverage has not yet been physically validated.”

## หลักเกณฑ์จัดสรรพื้นที่รายชั้น — เป้าหมายวางแผน 150 m²

กำหนด 1 เครื่องต่อพื้นที่ภายในอาคารที่เข้าถึงได้ 150 m² ต่อชั้น คำนวณแยกชั้นด้วยสูตร จำนวนเครื่อง = ceil(พื้นที่ชั้น ÷ 150 m²) เครื่องหนึ่งรับผิดชอบชั้นเดียว ชั้นใหญ่กว่า 150 m² อาจต้องใช้หลายเครื่อง

| ตัวอย่าง | เป้าหมาย |
|---|---:|
| บ้าน 1 ชั้น 100 m² | 1 เครื่อง |
| บ้าน 2 ชั้น ชั้นละ 100 m² | รวม 2 เครื่อง (ชั้นละ 1) |
| บ้าน 1 ชั้น 300 m² | 2 เครื่องในชั้นเดียวกัน |

150 m² ยังเป็นเป้าหมายวางแผนที่ไม่ได้ทดสอบยืนยัน ไม่ใช่ผลครอบคลุมหรือคำรับประกัน การทดสอบจริง 50/100/150 m² ยัง NOT RUN ความเหมาะสมขึ้นกับพื้นที่เข้าถึงได้ แผนที่ ห้อง สิ่งกีดขวาง มุมมองเซนเซอร์ ตารางทำงาน พลังงาน แท่นชาร์จ และ uptime ห้ามโฆษณาว่ารับประกันหรือพิสูจน์พื้นที่ 150 m² ก่อนมีผลทดสอบจริง

**ข้อความสื่อสารลูกค้าในอนาคต:** “วางแผนติดตั้ง AI HOME แยกตามชั้น: เป้าหมายการออกแบบคือ 1 เครื่องต่อพื้นที่ภายในอาคารที่เข้าถึงได้สูงสุด 150 m² ต่อชั้น ชั้นที่มีพื้นที่มากกว่านี้อาจต้องใช้หลายเครื่อง และบ้านหลายชั้นต้องคำนวณแยกแต่ละชั้น ทั้งนี้ยังไม่ได้ทดสอบยืนยันการครอบคลุมพื้นที่จริง”

## CAD revision identity clarification (2026-12-31)

The R04 / Global Design Baseline reference STEP reproduction reports 270 × 320 × 304 mm for 20 reference solids. This is a separate concept-reference artifact and does **not** supersede or repair the Rev X2 exported STL measurement of 270 × 320 × 262 mm. Keep both records revision-labelled; do not combine their dimensions or infer that either is a complete production assembly. The historical R05 260 × 315 × 334 mm record and separate 35-solid QA record 270 × 314 × 303.93 mm are also not proven to be the same assembly. See [AI HOME CAD Artifact Reconciliation Register v1.0](AI_HOME_CAD_ARTIFACT_RECONCILIATION_REGISTER_V1.0.md) for the controlled evidence identity matrix and intake gates.
