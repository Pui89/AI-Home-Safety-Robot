# PUI89 AI HOME — Factory Engineering Feasibility & Handoff

**ID:** PUI89-HOME-FACTORY-001 | **Version:** 1.0 | **Status:** PRELIMINARY — FEASIBILITY / ENGINEERING RFQ ONLY

## 1. Factory request
Assess a compact four-wheel indoor home-assistant robot for owner-authorised home-condition awareness. Return mechanical/electrical architecture, open questions, non-binding engineering/prototype/tooling/test quotation and schedule. Not a production release.

## 2. Known product envelope (targets, not released tolerances)
- Provisional owner target: W 270 mm × D 320 mm × H 304 mm; not validated/frozen and not approved for manufacture. Historical R05: W 260 × D 315 × H 334 mm; reference-only.
- Complete mass target 4–6 kg; 10 kg is the maximum design ceiling, not a target.
- Four wheels; indoor use only.
- Payload: TBD until structural, traction, braking and stability calculations and controlled tests establish a defensible limit. Do not assume a 1 kg or 2 kg payload target.
- No face identification. Owner-authorised sensing and privacy-by-design are mandatory.

## 3. Subsystems
- Architecture A development candidate: two powered fixed wheels + two passive casters; preserve exactly four wheels. Do not default to four motors or omnidirectional drive. Factory may propose alternatives only with calculations and Founder approval; final axle positions and hardware interfaces remain provisional.
- Frame, enclosure, wheel guards, bumpers, service panels, protected wiring and lifting/handling provisions.
- Battery with BMS, fuse, overcurrent/short-circuit protection, charge connector, thermal monitoring and safe isolation. Chemistry, voltage and capacity TBD.
- Local compute for AI plus motor/safety controller where required; essential stop and local control cannot depend on cloud.
- Sensors selected for defined use cases; no face-ID capability or unnecessary recording.
- Local status/alerts and owner notification; define offline behaviour and alert delivery evidence.
- Physical emergency stop, safe stopping, low-speed limits, contact/obstacle response and manual recovery.

AI HOME is an additional awareness layer, not a replacement for certified smoke, fire, carbon-monoxide, gas, electrical or water-protection devices.

## 4. Inputs to freeze
Measure doorways, corridors, furniture clearance, floor transitions, rugs, cables, thresholds and turning space. Define wheel diameter/material, traction, floor marking, noise, braking and stopping distance. Calculate complete mass/CoG, wheel loads, tip stability, payload position and retention. Specify enclosure material, impact/cleaning/thermal/ventilation needs, battery runtime and charge conditions, sensor FOV/blind zones/calibration, connector retention, service access, alert meanings, accessibility and offline fallback.

## 5. Factory deliverables
1. Dimensioned industrial design and full native CAD assembly; STEP and dimensioned PDF/DXF.
2. Chassis strength, wheel load and tip-stability calculations.
3. Wheel/motor/gearbox selection with exact MPN, torque/speed/duty and thermal datasheets.
4. Electrical block diagram, schematics, harness, connector pinouts, fusing/protection and charging design.
5. Battery/BMS specification and safety evidence.
6. Sensor/compute mounting, thermal design and interface-control document.
7. Draft BOM with exact manufacturer/MPN, material grade, origin, manufacturing site and sub-tier traceability.
8. Assembly instructions, torque schedule, inspection and end-of-line tests.
9. Safe-state, stop and communications-loss behaviour.
10. Prototype plan, quote, verification matrix and service/spares proposal.

## 6. Verification
Bench-test electrical protection, charging, battery temperature, compute thermal limits, emergency stop and link-loss. Then test unloaded mobility, floor transitions, turning, stopping, contact/obstacle response, tip resistance, payload retention, noise, runtime, cleaning, sensor coverage, privacy controls and alert delivery. Establish acceptance limits before testing and preserve raw results.

## 7. China-free procurement
No China-origin materials, wheels, motors, cells, PCBs, sensors, cables, fasteners, tooling, machines or production inputs. Record actual manufacturer, origin, manufacturing site, MPN and sub-tier evidence for every line. Unknown origin = HOLD / NOT VERIFIED. No substitutions without written approval.

## 8. RFQ and release
Return design options, assumptions/questions, CAD/drawing scope, BOM maturity, NRE, prototype quantity/price, tooling, testing, schedule, warranty/service and origin evidence. **Allowed now:** feasibility and engineering-services RFQ. **Not allowed:** production BOM release, unattended operation or certified life-safety claims. Prototype gate requires approved use cases/ODD, CAD, mass/stability analysis, selected component evidence, safety review and test plan.

**Thai:** AI HOME เป็นหุ่นยนต์ 4 ล้อสำหรับภายในอาคาร ขนาดในเอกสารเป็นเป้าหมายเบื้องต้น ต้องยืนยันด้วย CAD และการเลือกชิ้นส่วน ห้ามใช้ face ID และห้ามอ้างว่าทดแทนอุปกรณ์ตรวจจับควัน ไฟ หรือก๊าซที่ได้รับการรับรอง

**STOP — DO NOT GUESS:** raise a Technical Query for every missing or conflicting value.

## 9. First physical product execution and hands-on team priority — 26 December 2026

AI HOME is the first PUI89 product targeted for a verified physical prototype. The other five active products remain in the portfolio. Prioritise practical Thai technicians and manufacturers with demonstrable experience in CAD interpretation, fabrication, wiring, mechanical/electrical integration, assembly, fault diagnosis and testing. A Ph.D. is not required and does not replace build evidence.

Run CAD/DFMA, fabrication planning, electrical/power design, mobility/stopping calculations, embedded safety, local AI/sensor planning, privacy/cybersecurity, Non-China due diligence, Thai technician/factory screening, verification/quality and cost/serviceability workstreams in parallel. Resolve interfaces through controlled drawings and technical queries; do not allow a stream to assume unverified dimensions or parts.

The historical R05 geometry reference reports 28 parts and a 260 × 315 × 334 mm envelope; this is reference-only and not a manufacturing release. The provisional owner target is W 270 × D 320 × H 304 mm, not yet validated or frozen. See GEO-DCN-001. The reference report records zero verified manufacturer parts and zero verified non-China-origin parts. Procurement remains HOLD until each exact BOM line has authoritative manufacturer, model, datasheet, manufacturing site, country-of-origin and supply-chain evidence.

**Payload correction:** payload remains TBD. The former 1 kg investigation / 2 kg stretch wording is withdrawn and must not be used as an approved target.

Use the companion documents:
- [AI HOME First Physical Product Parallel Execution Plan](AI_HOME_FIRST_PRODUCT_PARALLEL_EXECUTION_PLAN_V1.0.md)
- [Thai Build-Team & Manufacturer Screening Standard](AI_HOME_BUILD_TEAM_AND_MANUFACTURER_SCREENING_V1.0.md)
- [Parallel execution tracker](AI_HOME_PARALLEL_EXECUTION_TRACKER_V1.0.csv)

No supplier, workshop or technician is approved by this handoff. No external contact, purchase or production order is authorised.


## 10. Prototype 1 premium Non-China re-baseline — binding factory instruction (31 December 2026)

Prototype 1 is not a low-cost China-sourced proof-of-concept. The first physical build must use premium, engineering-grade, durable and serviceable materials/components that are intended to carry forward into the product architecture. Do not propose a China-origin substitute, unknown-origin stock, mixed-origin batch, or material downgrade to reduce the quotation. China-origin/control = REJECT; unknown/incomplete origin/control = HOLD. A Thai reseller or assembler does not establish COO.

The factory must quote only against a controlled, Founder-approved revision of the [Prototype 1 Premium Non-China Design Baseline](../engineering/prototype-1/AI_HOME_PROTOTYPE_1_PREMIUM_NON_CHINA_DESIGN_BASELINE_V1.0.md) and [Prototype 1 Premium Non-China BOM Register](../engineering/prototype-1/PROTOTYPE_1_PREMIUM_NON_CHINA_BOM.csv). For every item provide exact manufacturer/MPN, grade/specification, actual lot COO, manufacturing site, ownership/control and critical sub-tier provenance, official datasheet/certificate, mass, CAD/drawing, process, inspection and warranty. No substitutions without written Founder approval. No material, part, quantity, tolerance or country may be guessed.

This instruction changes the design direction; it does not imply the premium BOM or CAD is complete, that any supplier is approved, or that a purchase/fabrication order is authorized. All lines remain HOLD pending evidence and design freeze.
