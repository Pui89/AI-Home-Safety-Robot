# PUI89 AI HOME — Factory Engineering Feasibility & Handoff

**ID:** PUI89-HOME-FACTORY-001 | **Version:** 1.0 | **Status:** PRELIMINARY — FEASIBILITY / ENGINEERING RFQ ONLY

## 1. Factory request
Assess a compact four-wheel indoor home-assistant robot for owner-authorised home-condition awareness. Return mechanical/electrical architecture, open questions, non-binding engineering/prototype/tooling/test quotation and schedule. Not a production release.

## 2. Known product envelope (targets, not released tolerances)
- Width 250–280 mm; depth 300–330 mm; height 300–350 mm.
- Complete mass target 4–6 kg; 10 kg is the maximum design ceiling, not a target.
- Four wheels; indoor use only.
- Initial payload target to investigate: 1 kg; 2 kg stretch target only if calculated and tested. Payload is not approved.
- No face identification. Owner-authorised sensing and privacy-by-design are mandatory.

## 3. Subsystems
- Low-profile four-wheel chassis; factory to compare differential-drive and other justified arrangements. Do not assume omnidirectional movement.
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