# PUI89 AI HOME — Factory Engineering Feasibility & Handoff

**ID:** PUI89-HOME-FACTORY-001 | **Version:** 1.1 | **Status:** INTERNAL PREPARATION ONLY — NOT FOR DISTRIBUTION / NO RFQ / NO EXTERNAL CONTACT

## 1. Internal preparation scope — not a factory request
This file is an internal working outline only. Phase 1 is governed by `docs/engineering/AI_HOME_PHASE1_ZERO_COST_PREPARATION_AND_PROTOTYPE1_SCOPE_20261231.md`: zero new cost, no factory/supplier/lab contact, no quotation enquiry, no NDA, no CAD disclosure, no purchases, no paid design, no prototype work and no EVT. Do not distribute this file. Any later external use requires a separate Founder-approved phase change.

## 2. Known product envelope (targets, not released tolerances)
- Provisional owner target: W 270 mm × D 320 mm × H 304 mm; not validated/frozen and not approved for manufacture. Historical R05: W 260 × D 315 × H 334 mm; reference-only.
- Complete mass target 4–6 kg; 10 kg is the maximum design ceiling, not a target.
- Four wheels; indoor use only.
- Payload: TBD until structural, traction, braking and stability calculations and controlled tests establish a defensible limit. Do not assume a 1 kg or 2 kg payload target.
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

## 5. Internal PUI89 + GPT deliverables before any factory release

1. Requirements baseline, P1-F01 to P1-F03 function scope, operating design domain and measurable acceptance criteria.
2. Native FreeCAD master assembly and linked native parts; STEP/STL exports from the approved revision.
3. Dimensioned editable DXF and controlled PDF drawings, exploded assembly, part/instance register and SHA-256 manifest.
4. Six physical ICDs, datum scheme, interface dimensions and verified mount/circuit/connector compatibility.
5. Chassis strength, wheel load, stability, mass/CoG, dynamic swept-volume and worst-case tolerance calculations from verified inputs.
6. Exact wheel/motor/gearbox candidates with manufacturer datasheets, mass, torque/speed/duty/thermal/braking data and Non-China provenance.
7. Electrical architecture, schematics, PCB source, harness, connector pinouts, fusing/protection and charging design.
8. Battery/BMS specification and safety evidence from verified manufacturer sources.
9. Sensor/compute mounting, thermal design, privacy and offline requirements.
10. Editable BOM with exact manufacturer/MPN, material grade, COO, manufacturing site and ownership/sub-tier traceability.
11. Assembly definition, inspection plan, test procedures, evidence schema and acceptance criteria.
12. Internal factory capability matrix, DFM/DFA questions, specialist test scope and itemized cost/risk model. These remain internal during Phase 1; no quotation or supplier contact is authorized.

A future prime contractor's deliverables are DFM/DFA findings, manufacturing process/fixture proposals, as-built records, inspection data, controlled test raw data and complete editable handover. It must not replace PUI89's master CAD or make unapproved design substitutions.

## 6. Verification
Bench-test electrical protection, charging, battery temperature, compute thermal limits, emergency stop and link-loss. Then test unloaded mobility, floor transitions, turning, stopping, contact/obstacle response, tip resistance, payload retention, noise, runtime, cleaning, sensor coverage, privacy controls and alert delivery. Establish acceptance limits before testing and preserve raw results.

## 7. China-free procurement
No China-origin materials, wheels, motors, cells, PCBs, sensors, cables, fasteners, tooling, machines or production inputs. Record actual manufacturer, origin, manufacturing site, MPN and sub-tier evidence for every line. Unknown origin = HOLD / NOT VERIFIED. No substitutions without written approval.

## 8. External contact and release gate
**NOT ALLOWED DURING PHASE 1:** factory/supplier/lab contact, capability or price enquiry, RFQ, NDA, data-room access, CAD/BOM/source disclosure, quotation, paid engineering, purchase, deposit, contract, fabrication, battery assembly, charging, energising, powered movement or EVT. Prepare questions and documents internally only. A later phase may request a non-binding capability screen only after explicit Founder approval. Prototype gate requires approved P1 functions/ODD, native CAD, mass/stability analysis, selected component evidence, safety review, test plan and separate build authorization.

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
