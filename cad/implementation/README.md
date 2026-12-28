# AI HOME — CAD Implementation Track

**Status:** REFERENCE ENVELOPE GEOMETRY IMPLEMENTED; complete mechanical architecture and manufacturing release NOT YET VERIFIED.

## Controlled envelope
- Width: 250–280 mm; depth/length: 300–330 mm; height: 300–350 mm.
- Complete mass target: 4–6 kg including battery and installed hardware.
- Maximum complete mass design ceiling: 10 kg.
- Payload: TBD pending structural, traction, braking and stability calculations.
- Four-wheel indoor mobility. Motor count/layout remain TBD.
- Existing v0.1 envelope reference: 260 × 315 × 334 mm; one valid solid only. This is not a component assembly.

## CAD toolchain
- FreeCAD: master parametric mechanical assembly and drawings.
- KiCad: electrical/PCB design.
- CadQuery: scripted geometry and STEP exchange validation.
- ROS 2 + URDF/Xacro + Gazebo: mobility and collision simulation after real mass/inertia and joint data exist.
- Blender: visualization only.

## Product-specific CAD breakdown
1. Chassis, structural deck and mounting datum system.
2. Four-wheel layout, wheel/tyre interfaces, drive and support modules — exact topology TBD.
3. Motor mounts, geartrain and braking/holding provisions — specifications TBD.
4. Battery enclosure, BMS, fuse, power distribution and charging interface.
5. Compute enclosure, thermal path and service access.
6. Sensor mounts and field of view — no face identification.
7. Wiring harness, connectors, strain relief and cable routing.
8. Bumpers, guards, covers, fasteners and service panels.

## Mandatory CAD/BOM linkage
Every physical instance must map to one unique Part ID, one BOM line and one assembly-register row. Record material/grade, process, tolerances, finish, mass source, exact manufacturer/MPN for bought-out parts, origin, manufacturing site, and evidence. Repeated instances must be counted separately from unique part definitions.

## Release gates
- Preserve the controlled envelope and mass limits; do not invent payload.
- Unknown component, quantity, material, tolerance, origin or supplier = HOLD.
- China-origin hardware, sensors, compute, components and manufacturing inputs are prohibited under PUI89 policy; unknown origin = HOLD.
- Require center-of-gravity, tipping, braking, traction, pinch/crush, thermal, electrical, cybersecurity and emergency-stop reviews.
- STEP geometry pass alone is not a fit, safety or manufacturing validation.
- Export native FreeCAD, STEP AP242 where supported, 2D PDF/DXF, BOM, assembly register, electrical package and SHA-256 manifest from one controlled revision.

## Current implementation boundary
The v0.1 envelope remains reference-only. No selected/purchased/assembled/weighed/validated hardware is established; no released BOM or manufacturing drawings exist. The next CAD increment must use approved component data, not guessed internal dimensions.

## Controlled product baseline (2026-12-29)

Nominal target: **270 × 320 × 304 mm (W × D × H)**; complete mass **4–6 kg target**, 10 kg maximum design ceiling; payload TBD. Broader design envelope band: W 250–280 mm, D 300–330 mm, H 300–350 mm. These values are not measured prototype results.

Rev X2 exported STL currently measures **270 × 320 × 262 mm**, 42 mm below the nominal height target. The current exported geometry is preliminary; resolve this mismatch before design freeze. Historical v0.1 / R05 envelopes remain reference-only.

Area planning target: **150 m² per robot per accessible floor**, not validated. Each robot is assigned to one floor only; a floor may require multiple robots. See [controlled baseline](../../docs/AI_HOME_CONTROLLED_PRODUCT_DIMENSIONS_AND_AREA_CAPACITY_BASELINE_V1.0.md).


## การจัดสรรพื้นที่แยกตามชั้น — เป้าหมายวางแผน 150 m²

วางแผน 1 เครื่องต่อพื้นที่ภายในอาคารที่เข้าถึงได้ 150 m² ต่อชั้น คำนวณแยกแต่ละชั้นด้วย `ceil(floor_area_m2 / 150)` ตัวอย่าง: 1 ชั้น 100 m² → 1 เครื่อง; 2 ชั้น ชั้นละ 100 m² → รวม 2 เครื่อง (ชั้นละ 1); 1 ชั้น 300 m² → 2 เครื่องในชั้นเดียวกัน เครื่องหนึ่งรับผิดชอบชั้นเดียว ชั้นใหญ่กว่าอาจต้องใช้หลายเครื่อง เป้าหมายนี้ยังไม่ได้ทดสอบยืนยัน ไม่ใช่ผลครอบคลุมหรือคำรับประกัน การทดสอบจริง 50/100/150 m² ยัง NOT RUN สื่อสาธารณะ/สื่อขายต้องระบุข้อจำกัดนี้ และห้ามกล่าวอ้างว่าพิสูจน์หรือรับประกันพื้นที่ 150 m² แล้ว
