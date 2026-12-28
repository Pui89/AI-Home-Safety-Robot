# PUI89 AI Home Assistant Robot — Hardware Specification and Selection Criteria

**Status:** Research specification only. No parts are selected, purchased or validated by this document.

## 1. Current design targets

| Item | Revised target | Evidence status |
|---|---|---|
| Platform | Four-wheel indoor mobile assistant | Concept only |
| Complete robot mass | **4–6 kg target; 10 kg maximum design ceiling**, including battery and all installed hardware | Proposed; not measured |
| Dimensions | **25–28 cm W × 30–33 cm D × 30–35 cm H**, complete external envelope including wheels and fixed sensor housing | Proposed; not measured |
| Initial payload | **TBD until structural, traction, braking and stability calculations and controlled tests** | Proposed; not load-tested |
| Speed and acceleration | Not yet specified; low-speed supervised movement is the design intent | TBD |
| Turning radius and floor clearance | Not yet specified | TBD |
| Runtime and charging time | Not yet specified | TBD |
| Payload stability and stopping | Not yet specified; must be validated with the intended load | TBD |
| Water-ingress and dust protection | Rating to be selected from hazard analysis and verified test requirements | TBD |
| Fire/heat performance | Must be based on verified component/material ratings and system-level hazard review | TBD |

The 10 kg value is the maximum design ceiling for the complete robot, including battery and all installed hardware; the target mass remains 4–6 kg. Payload is additional and remains TBD until structural, traction, braking and stability calculations and controlled tests establish a defensible limit.

Do not publish a waterproof, fireproof, stair-safe, child-safe or pet-safe claim without relevant test evidence and independent review.


## 2. Preliminary supplier and cost research

See [PRELIMINARY_COMPONENT_SOURCING_AND_THAILAND_COSTS.md](PRELIMINARY_COMPONENT_SOURCING_AND_THAILAND_COSTS.md) for dated public price snapshots, candidate suppliers in Thailand, the confirmed Chinese-origin motor rejection, cost-reduction options and the evidence required before approving any part. No candidate is approved by appearing in that report.

## 3. Subsystem selection checklist

| Subsystem | Selection criteria | Evidence required before approval |
|---|---|---|
| Chassis and enclosure | Stability, cleanability, service access, impact protection, mass and manufacturability | Mechanical drawings, material datasheets, load/stability analysis and prototype inspection |
| Wheels and drive | Indoor floor compatibility, controllability, guarded moving parts and predictable stopping | Motor/gearbox datasheets, speed/torque calculations and controlled stopping tests |
| Compute | Supported OS/runtime, measured RAM/storage/power fit, secure update path and offline capability | Exact model, official datasheet, reproducible resource measurements and licence |
| Sensors | Defined measurement range, accuracy, drift, response time, placement and calibration method | Official datasheet, calibration procedure and project-specific bench test |
| Water/moisture | Corrosion resistance, placement, false-alarm handling and serviceability | Sensor datasheet, coverage test and wet/dry repeatability results |
| Temperature/humidity | Operating range, accuracy, drift and condensation tolerance | Datasheet, calibration and environmental test record |
| Smoke/fire interface | Certified independent alarm remains primary; only a permitted, isolated status interface may be considered | Local compliance review, manufacturer interface documentation and electrical isolation review |
| Electrical monitoring | Non-invasive and legally permitted measurement only | Qualified professional review, applicable approvals and measurement validation |
| Battery and charging | Cell provenance, protection/BMS, thermal limits, charging control and safe enclosure | Manufacturer datasheets, applicable certification, BMS documentation and supervised tests |
| Wiring and connectors | Current rating, strain relief, insulation, ingress protection and serviceability | Datasheets, wiring diagram and inspection |
| Network | Local-first, authenticated access, minimal exposed services and offline behaviour | Threat review, configuration and network-loss tests |
| Materials | Verified heat/flame, impact, cleaning and ageing properties appropriate to the hazard | Exact grade datasheet and relevant test/certification reports |

## 3. Required engineering calculations

Before a hardware configuration is approved, calculate and document:

- Complete mass budget with every component and margin.
- Centre of gravity and static/dynamic stability for expected slopes and stopping.
- Wheel torque, speed, acceleration, braking/stopping distance and thermal duty.
- Battery energy budget, peak/continuous current, runtime estimate and thermal limits.
- Power distribution, fuse/protection sizing, wiring and connector ratings.
- Sensor coverage, blind spots, placement, calibration interval and environmental limits.
- Enclosure heat dissipation, ventilation, ingress paths and service access.

All values must cite the exact component datasheet and calculation assumptions. Unknown values stay **TBD**.

## 4. Water, heat and fire protection

- Define foreseeable exposure scenarios before choosing an ingress-protection target.
- Select enclosure, seals, connectors and vents as a complete system; a component rating does not prove whole-robot protection.
- Use verified material grades and supplier documentation; marketing phrases such as “fire resistant” are insufficient.
- Keep batteries away from foreseeable water ingress and heat sources; design for monitoring, isolation and safe charging.
- Never test with live mains wiring, open flames or hazardous smoke as an informal experiment. Use qualified facilities and approved procedures where required.

## 5. Zero-cost procurement rule

This document authorises **research only**, not purchasing. Do not contact suppliers, order samples, create accounts, activate trials or pay for tools without explicit approval. Prefer official datasheets and freely accessible technical documentation. Check country of origin, ownership, exact licence, safety approvals, lifecycle support and total cost before considering any candidate.

## 6. Selection record

For each candidate, record subsystem, exact manufacturer/model/revision, official source, country/origin evidence, datasheet date, price and ongoing costs, licence/terms, safety approvals, power/resource needs, known limitations, comparison result and decision (**APPROVED FOR BENCH TEST / RESEARCH ONLY / REJECTED**). No candidate is approved by appearing in this template.

## Controlled nominal dimensions and capacity reference — 2026-12-29

Nominal target: **270 × 320 × 304 mm (W × D × H)**; complete mass target 4–6 kg including battery and installed hardware; 10 kg maximum design ceiling; payload TBD. These are design targets, not measured prototype values. The Rev X2 exported STL currently measures 270 × 320 × 262 mm and is 42 mm below the nominal target height.

Area planning target: **150 m² per robot per accessible floor**, unvalidated. Each robot is assigned to one floor only; a large floor may require multiple robots. See [controlled baseline](AI_HOME_CONTROLLED_PRODUCT_DIMENSIONS_AND_AREA_CAPACITY_BASELINE_V1.0.md).

## Floor-by-floor capacity allocation — 150 m² planning target

Plan one robot per accessible indoor floor for up to 150 m² per robot per floor; calculate each floor independently with `ceil(floor_area_m2 / 150)`. Examples: one floor of 100 m² → 1 robot; two floors of 100 m² each → 2 robots total (one per floor); one floor of 300 m² → 2 robots on that floor. A robot is assigned to one floor only; larger floors may require multiple units. This is an unvalidated planning target, not measured coverage or a guarantee. Physical 50/100/150 m² trials are NOT RUN. Public/sales wording must disclose this limitation and must not claim proven or guaranteed 150 m² coverage.


## การจัดสรรพื้นที่แยกตามชั้น — เป้าหมายวางแผน 150 m²

วางแผน 1 เครื่องต่อพื้นที่ภายในอาคารที่เข้าถึงได้ 150 m² ต่อชั้น คำนวณแยกแต่ละชั้นด้วย `ceil(floor_area_m2 / 150)` ตัวอย่าง: 1 ชั้น 100 m² → 1 เครื่อง; 2 ชั้น ชั้นละ 100 m² → รวม 2 เครื่อง (ชั้นละ 1); 1 ชั้น 300 m² → 2 เครื่องในชั้นเดียวกัน เครื่องหนึ่งรับผิดชอบชั้นเดียว ชั้นใหญ่กว่าอาจต้องใช้หลายเครื่อง เป้าหมายนี้ยังไม่ได้ทดสอบยืนยัน ไม่ใช่ผลครอบคลุมหรือคำรับประกัน การทดสอบจริง 50/100/150 m² ยัง NOT RUN สื่อสาธารณะ/สื่อขายต้องระบุข้อจำกัดนี้ และห้ามกล่าวอ้างว่าพิสูจน์หรือรับประกันพื้นที่ 150 m² แล้ว
