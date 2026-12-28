# AI HOME CAD input-closure track v0.2

**Purpose:** Convert the current envelope-only CAD into a traceable part-level design without inventing internal dimensions or component specifications.

## Controlled geometry
- External envelope reference: 260 × 315 × 334 mm (W × D × H), from the reported R05 bounding box only.
- Allowed product envelope: 250–280 × 300–330 × 300–350 mm.
- Global coordinates: X = width, Y = depth, Z = height; origin at plan centre on floor datum.
- Complete robot mass target: 4–6 kg; maximum complete mass ceiling: 10 kg; payload remains TBD.
- Four-wheel indoor mobility; exact drive/support topology remains TBD.
- No face identification. Manual camera shutter and independent hardware capture inhibit are required by the current safety specification.

## v0.2 implementation
- `CAD_INPUT_CLOSURE_REGISTER.csv` enumerates the minimum evidence required before each subsystem can become parametric part geometry.
- `validate_cad_release_inputs.py` audits the live master BOM and assembly-instance register. It blocks release when rows remain placeholders, values are TBD, quantities are not verified, or sourcing traceability is incomplete.
- The validator is a gate/checking tool, not a CAD generator and not evidence that any component has been selected.

## Build sequence
1. Close approved product requirements and ODD.
2. Approve wheel/drive topology and component candidates with exact non-China origin evidence.
3. Freeze interfaces and datums from official datasheets and calculations.
4. Create unique part definitions and installed instances in FreeCAD.
5. Reconcile complete BOM and assembly register.
6. Run fit/interference/tolerance, mass/CoG, stability, thermal and safety analyses.
7. Release drawings and assembly instructions only after evidence review.

## Current result
**STOP / HOLD.** The repository currently contains an external reference envelope, not physical component geometry. The input register is intentionally HOLD. No complete assembly, validated BOM, released manufacturing drawings, prototype or production readiness is claimed.

## Controlled product baseline

The current nominal product target is **270 × 320 × 304 mm (W × D × H)**, complete mass **4–6 kg target**, **10 kg maximum design ceiling**, payload TBD. The broader permitted envelope band is W 250–280 mm, D 300–330 mm, H 300–350 mm. These are not measured hardware results.

**Important CAD discrepancy:** Rev X2 exported STL is 270 × 320 × 262 mm; its exported solid is 42 mm below the nominal height target because the preview-only envelope is excluded. Resolve and re-export before design freeze. Historical R05 260 × 315 × 334 mm is a separate reference and must not be confused with the current nominal target.

Area planning: 150 m² per robot per accessible floor, unvalidated; one robot is assigned to one floor only, while one floor may require multiple robots. See [controlled baseline](../../docs/AI_HOME_CONTROLLED_PRODUCT_DIMENSIONS_AND_AREA_CAPACITY_BASELINE_V1.0.md).


## การจัดสรรพื้นที่แยกตามชั้น — เป้าหมายวางแผน 150 m²

วางแผน 1 เครื่องต่อพื้นที่ภายในอาคารที่เข้าถึงได้ 150 m² ต่อชั้น คำนวณแยกแต่ละชั้นด้วย `ceil(floor_area_m2 / 150)` ตัวอย่าง: 1 ชั้น 100 m² → 1 เครื่อง; 2 ชั้น ชั้นละ 100 m² → รวม 2 เครื่อง (ชั้นละ 1); 1 ชั้น 300 m² → 2 เครื่องในชั้นเดียวกัน เครื่องหนึ่งรับผิดชอบชั้นเดียว ชั้นใหญ่กว่าอาจต้องใช้หลายเครื่อง เป้าหมายนี้ยังไม่ได้ทดสอบยืนยัน ไม่ใช่ผลครอบคลุมหรือคำรับประกัน การทดสอบจริง 50/100/150 m² ยัง NOT RUN สื่อสาธารณะ/สื่อขายต้องระบุข้อจำกัดนี้ และห้ามกล่าวอ้างว่าพิสูจน์หรือรับประกันพื้นที่ 150 m² แล้ว
