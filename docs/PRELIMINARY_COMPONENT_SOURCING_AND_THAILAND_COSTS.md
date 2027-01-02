# AI HOME — Preliminary Hardware Sourcing and Thailand Cost Review

**Research snapshot:** 14 November 2026  
**Status:** Research only. No supplier has been contacted, no quotation requested, and no purchase authorised. Prices and stock are public listing snapshots and may change.

## 1. Revised product targets

- External envelope: 250–280 mm W × 300–330 mm D × 300–350 mm H.
- Preferred complete robot mass: 5 kg; design range 4–6 kg, including battery and all installed parts.
- Hard complete-robot design ceiling: 6 kg; do not use this as a reason to add unnecessary mass.
- Initial payload target: 1 kg, additional to robot mass; 2 kg is a stretch target requiring separate validation.
- First engineering objective: low-speed, human-supervised indoor mobile platform.
- Candidate drive architecture for evaluation: two powered wheels with encoders plus two passive support wheels. This is a cost/weight-saving concept only; it is not yet selected.

## 2. Public price snapshots and origin status

| Subsystem | Candidate / exact model | Public price snapshot (THB) | Public source / seller | Origin status | Current decision |
|---|---|---:|---|---|---|
| Main computer | Raspberry Pi 5, 4 GB | ฿4,400 incl. VAT | Cytron Thailand listing; stock showed 12 at research time | Raspberry Pi states Pi 5 production at Sony UK Technology Centre in Wales and a Japan production line. Exact unit/batch must be checked from its marking and traceability. Board-level origin does not prove every semiconductor/component origin. | PENDING — verify actual unit marking and bill-of-material provenance |
| Main computer alternative | Raspberry Pi 5 board, variant unspecified | From ฿1,719 incl. VAT; variant not established by the listing snippet | Cytron Thailand catalogue | Same batch-specific origin issue | Do not use this price as a 4 GB price |
| Camera | Raspberry Pi Camera Module 3 | ฿1,050 displayed | Cytron Thailand catalogue | Exact camera module manufacturing country and image-sensor supply chain not established | PENDING |
| Short-range distance sensor | STMicroelectronics SATEL-VL53L4CD evaluation board | ฿894 incl. VAT at RS Thailand; 14 listed as available from international warehouse at snapshot | RS Thailand | ST is a European-headquartered manufacturer; country of manufacture for the exact board/sensor is not established by the listing | PENDING |
| Short-range distance sensor alternative | SATEL-VL53L4CD breakout board | ฿707.69 shown by DigiKey Thailand | DigiKey Thailand | Exact board and sensor manufacturing origin not established | PENDING |
| Drive motor | Sha Yang Ye IG32E-100K, 12 V, 60 RPM, 32 mm planetary gearmotor with encoder | ฿1,700 each incl. VAT; listing showed 3 in stock; listing advertised ฿1,615 each at 10+ | Cytron Thailand | Seller describes the maker as Taiwanese; exact country of manufacture and upstream component origin not evidenced | PENDING — obtain manufacturer declaration / product label |
| Drive motor, rejected example | DFRobot FIT0186, 12 V, 251 RPM, encoder | Search result from DigiKey Thailand: ฿550.28 | DigiKey Thailand | Distributor compliance data states China | REJECT — confirmed Chinese origin |
| Navigation upgrade | Hokuyo UST-10LX 2D LiDAR | Public overseas listing: US$1,200; another listing €1,365; no verified Thailand landed price | Acroname / ROS Components | Japanese manufacturer; exact manufacturing origin for supplied unit still needs confirmation | PENDING — defer from first prototype due cost |

**Price interpretation:** Prices are not a supplier quotation or landed cost. The Raspberry Pi 5 4 GB and RS sensor prices above are shown with VAT; other catalogue prices may have different tax, shipping and import treatment. Confirm tax, shipping, warranty, stock and exact SKU at quotation time.

## 3. Preliminary cost subtotal — only the listed items

Illustrative configuration for planning, not an approved BOM:

| Item | Quantity | Unit price | Subtotal |
|---|---:|---:|---:|
| Raspberry Pi 5 4 GB | 1 | ฿4,400 | ฿4,400 |
| Sha Yang Ye IG32E-100K motor candidate | 2 | ฿1,700 | ฿3,400 |
| Raspberry Pi Camera Module 3 | 1 | ฿1,050 | ฿1,050 |
| ST SATEL-VL53L4CD evaluation board | 2 | ฿894 | ฿1,788 |
| **Indicative subtotal** | | | **฿10,638** |

This subtotal excludes the battery and BMS, motor controller, MCU, chassis, wheels, passive supports, enclosure, wiring, connectors, fuse and power distribution, emergency stop, bump sensors, fasteners, fabrication, shipping and any import costs. It is therefore **not a complete robot price**. Origin status remains pending for the candidate parts; none is approved for purchase.

## 4. Cost-reduction strategy

1. **Keep the first build narrowly scoped.** Validate safe low-speed movement and obstacle response before adding advanced autonomy or optional displays.
2. **Evaluate two driven wheels plus two passive supports.** This may reduce motor, driver, wiring and mass requirements compared with four powered wheels. Validate turning, traction, stability and stopping before selection.
3. **Defer the Hokuyo LiDAR.** Its public overseas price is high relative to the target product. Start with a controlled test setup using appropriate short-range sensors and physical bump/stop protection; do not claim LiDAR-grade mapping or safety.
4. **Use one main computer.** Avoid a second SBC or AI accelerator until measured CPU/RAM tests show it is necessary.
5. **Avoid screens and decorative accessories** in the first prototype. Use a local web interface or phone/browser interface only if it can be implemented without paid services.
6. **Select motors by calculation, not price alone.** Calculate wheel torque, speed, acceleration, floor transitions, duty cycle, motor current and braking for the complete mass plus payload. Compare gear material, encoder output, backlash, thermal limits, warranty and replacement availability.
7. **Design one serviceable chassis.** Minimise unique brackets and fasteners, use flat panels and standard profiles where strength allows, and keep battery and heavy components low.
8. **Request a battery design quote only after electrical requirements are known.** Do not choose a pack by voltage alone. Define chemistry, cell provenance, capacity, continuous/peak current, BMS, charger, fuse, enclosure, thermal limits and test evidence first.
9. **Compare total landed cost in Thailand.** Compare local stock against overseas supply including freight, insurance, duty, VAT, brokerage, lead time and warranty handling.
10. **Do not trade away safety or provenance.** No unverified battery cells, no undersized motor driver, no removal of fuses/BMS/guards, and no unknown-origin part presented as approved.

## 5. Thailand supplier leads — not contacted or endorsed

| Supplier lead | Potential use | What must be confirmed |
|---|---|---|
| Cytron Thailand | Raspberry Pi, camera, motor and maker electronics listings | Exact SKU, origin evidence, tax invoice, stock, warranty and country of manufacture |
| RS Thailand | Industrial/electronic components, including ST evaluation boards | Exact manufacturer part number, shipping origin, stock and country of manufacture |
| DigiKey Thailand | Component sourcing and traceability/compliance data | Exact part, origin evidence, landed cost and delivery |
| Energy Mania, Bangkok | Potential custom battery-pack engineering/manufacture | Exact cell maker/model, cell country of manufacture, BMS, pack test reports, certification, quote and warranty |
| Microtron International Business, Bangkok | Potential battery-pack design and assembly | Cell provenance, BMS, pack design, test reports, certification, quote and warranty |
| MCU2ROBOT, Bangkok | Potential maker/robotics parts source | Exact brands/models, stock and manufacturing origin for every item |

These are research leads only. A supplier's Thai location or local assembly does not prove that the battery cells or components are non-Chinese-origin. No contact has been made.

## 6. Battery sourcing gate

Before asking for a quote, define and document:
- System voltage and minimum/maximum operating voltage.
- Required runtime and average/peak electrical load.
- Cell chemistry, exact manufacturer, cell model and manufacturing country.
- Cell datasheet, batch traceability and safety documentation.
- Pack configuration, capacity, continuous/peak current and mass.
- BMS protections, fuse, charger compatibility and temperature sensing.
- Enclosure, mounting, impact protection, service isolation and charging procedure.
- Pack test reports, applicable certifications, warranty and replacement process.
- Thailand delivery terms, shipping restrictions and landed cost.

Do not accept a quote that identifies only a reseller or pack assembler but does not identify the cell maker/model and manufacturing origin.

## 7. Import-to-Thailand checklist

For each shortlisted part, obtain the exact commercial invoice description, manufacturer part number, country-of-origin declaration, datasheet, HS code proposal, Incoterm, shipping method, insurance, lead time and warranty terms. Confirm HS classification and any import restrictions with a qualified Thai customs broker or relevant authority before ordering. Calculate duty and VAT from the actual classification and customs value; do not assume a universal duty rate. For lithium batteries, verify carrier rules, packaging and transport documentation before shipment.

## 8. Approval and next engineering gates

- [ ] Confirm payload use case and target floor/threshold conditions.
- [ ] Calculate motor torque, wheel size, speed, current, driver rating and stopping distance.
- [ ] Define battery voltage, energy, current and runtime before requesting a pack quote.
- [ ] Obtain official origin evidence for the exact motor, camera, sensor board and computer batch.
- [ ] Compare at least two technically compatible non-Chinese-origin candidates per critical subsystem.
- [ ] Build a full BOM with exact models, measured mass, supplier, dated price, tax, lead time and landed cost.
- [ ] Complete CAD packaging and a component-level mass budget before design freeze.
- [ ] Perform supervised bench tests and safety review before mobile operation.

**No purchases, supplier contacts, account registrations, downloads, installations or paid services are authorised by this research document.** All items remain PENDING or REJECT until their exact origin, technical fit and safety evidence are reviewed.


## 7. Supplementary manufacturer research — 31 December 2026

**Status: candidate discovery only. No exact part is selected, no supplier has been contacted, and no purchase or quotation is authorised.** These sources expand the candidate pool; they do not close the BOM, interface, COO or ownership gates.

### 7.1 Taiwan motor candidates for engineering comparison

| Manufacturer / family | Manufacturer-published evidence | Missing evidence before CAD/BOM selection | Disposition |
|---|---|---|---|
| Hennkwell Ind. Co., Ltd. — PK30V BLDC family (PK30VAS / PK30VAM variants) | Manufacturer identifies itself as a Taiwan-based geared-motor manufacturer and lists 12 V BLDC configurations, encoder/controller options and planetary gearbox data. For the 0260 motor code at 1:100 ratio, the published table lists 49 rpm / 4.93 kg-cm / 0.50 A for PK30VAS and 51 rpm / 6.82 kg-cm / 0.66 A for PK30VAM. The 1:100 gearbox entry lists 38 mm length, 15 kg-cm rated gearbox torque, 30 kg-cm momentary torque and 60% efficiency. | Exact orderable MPN/configuration; complete dimensional drawing and STEP; mass; continuous duty/thermal limits; braking behaviour and brake holding-vs-dynamic distinction; encoder electrical specification; controller details; exact manufacturing site and COO for supplied units; ownership/control evidence; official signed datasheet and lifecycle. | **HOLD — high-priority candidate for torque/speed comparison only; not selected.** |
| One Motion Co., Ltd. — OM42P / 42 mm BLDC family | Company states its factory is in Taoyuan, Taiwan, describes mobile-robot/AMR use, all-metal planetary gears, encoder option, speed-control option and a claimed minimum 2,000-hour life for BLDC type. | Exact MPN, motor voltage, torque-speed/current curves, dimensions, mass, duty/thermal limits, encoder pinout, braking behaviour, official drawing/STEP, test basis for lifetime claim, exact supplied-unit COO and sub-tier/ownership evidence. | **HOLD — promising mobile-robot drive supplier; technical package incomplete.** |

Manufacturer sources:
- Hennkwell PK30V BLDC series: https://www.hennkwell.com.tw/en/product/PK30V,%2BPK38V%2Band%2BPK42V.html
- One Motion company profile and factory location: https://www.onemotion.com.tw/

**Engineering caution:** Hennkwell's published torque/speed values are candidate data, not a drive selection. The required wheel torque, speed, motor count and brake architecture cannot be determined until PUI89 closes the robot's total mass/payload, wheel diameter, drive topology, slope/threshold duty, target speed, stopping distance and safety requirements. Do not convert these family-level figures into a released MPN.

### 7.2 European battery engineering candidate

| Manufacturer | Manufacturer-published evidence | Missing evidence before battery design | Disposition |
|---|---|---|---|
| Advantelec, France — custom Li-ion pouch cells and packs | Company describes French battery manufacturing, a 1,300 m² French production facility, custom cells in 5–50 Ah formats, up to 350 Wh/kg, and custom battery-pack engineering for robotics/autonomous systems. It also states that electronic components and some production are internationally sourced. | Exact cell MPN/chemistry/datasheet; exact cell manufacturing site and lot COO; full cell traceability and sub-tier disclosures; voltage/current/C-rate/temperature limits; cycle-life conditions; exact pack MPN/configuration; BMS/charger design and protection data; UN 38.3 and applicable IEC 62133 evidence for the proposed cell/pack; mass, CAD and commercial terms. | **HOLD — candidate for a future battery engineering enquiry only; no pack or cell selected.** |

Manufacturer source: https://www.advantelec.com/lithium-ion-homepage-1

### 7.3 Screening decision and next input dependency

1. Keep all three manufacturer families in the research-only candidate pool; none enters the approved BOM.
2. PUI89 + GPT must first close drive topology, wheel geometry, target speed, payload, duty cycle, stopping/braking architecture, system voltage and measured/estimated subsystem power envelope with clearly labelled assumptions.
3. Only then compare exact manufacturer configurations against torque-speed, current, thermal, mass, envelope, brake and service requirements.
4. For batteries, do not request a pack design or select chemistry/capacity until the power tree, runtime target, peak/stall current, enclosure, mass budget and charging constraints are controlled.
5. For every candidate, require actual manufacturing-site/COO and ownership/control evidence. Manufacturer headquarters or a Taiwan/France factory statement does not prove the origin of every supplied motor, cell, PCB, semiconductor or sub-tier component.
6. Unknown, contradictory or unverified origin/control remains HOLD under PUI89's ZCOR-6 rule. No substitution or procurement is allowed.

This supplement is a research update only; it does not change the product baseline, approve a supplier, authorise spending or close any engineering gate.


## 8. Prototype 1 sourcing decision superseding preliminary low-cost research — 31 December 2026

**Binding direction:** Prototype 1 shall use premium engineering-grade materials and components from the first build. This section supersedes any reading of the earlier public price snapshot or candidate list as a recommendation or approved Prototype 1 BOM. The price table is historical market research only.

- DFRobot FIT0186: confirmed China-origin example; REJECT and do not reconsider for Prototype 1.
- Raspberry Pi 5, Raspberry Pi Camera Module 3, ST evaluation board, Sha Yang Ye IG32E-100K and all other earlier candidates: NOT APPROVED. Their exact supplied-unit manufacturing site, lot COO, ownership/control and relevant sub-tier provenance were not established by the price snapshot. Keep HOLD unless the complete evidence and engineering qualification are later reviewed; do not treat them as selected prototype parts.
- Hennkwell PK30V / One Motion OM42P motor families and Advantelec battery engineering: research candidates only, not selected. Exact orderable configuration, manufacturing site, COO, ownership/sub-tier and full technical package remain outstanding.
- Any China-origin material, component, cell, PCB, cable, fastener, tool, equipment or manufacturing input is REJECT. Unknown/contradictory origin/control is HOLD.

Use the controlled [Prototype 1 Premium Non-China Design Baseline](../engineering/prototype-1/AI_HOME_PROTOTYPE_1_PREMIUM_NON_CHINA_DESIGN_BASELINE_V1.0.md) and [Prototype 1 Premium Non-China BOM Register](../engineering/prototype-1/PROTOTYPE_1_PREMIUM_NON_CHINA_BOM.csv) as the authoritative re-baseline. No catalogue price is an approved BOM value. No purchase, supplier contact or fabrication is authorized by this research update.
