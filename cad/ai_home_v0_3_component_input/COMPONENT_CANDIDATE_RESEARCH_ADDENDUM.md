# AI HOME component candidate research addendum

**Status:** research only; no parts selected or approved.  
**Scope:** additional primary-manufacturer catalogue/datasheet candidates found after the initial screening. All origin, ownership/control and sub-tier provenance remains HOLD unless explicitly evidenced for the exact shipped part.

## 1. maxon EC-i 30 — motor core candidate only

Manufacturer product page: https://www.maxongroup.com.tw/maxon/view/product/motor/ecmotor/EC-i/539474

The manufacturer page identifies product number **539474**, EC-i 30, 36 V, 30 W, 7,750 rpm rated speed, 34.8 mNm rated torque, 0.961 A rated current, 8.83 A starting current and 153 g mass. It lists a STEP CAD download (catalogue page version 2025; STEP shown as version 2018).

**Disposition: HOLD / not a drive selection.** This is a high-speed low-torque motor core. A separate gearbox, wheel/tyre, bearings, shaft, encoder/feedback arrangement, motor controller and braking strategy would need to be engineered and verified. The 36 V rating also does not match an assumed 24 V system; no 24 V architecture is assumed or approved by this addendum. Need manufacturer-approved gearhead pairing and output torque/speed/duty calculations before selection.

The page does not establish exact manufacturing site, COO of the supplied unit, ownership/control or sub-tier/material provenance. These remain HOLD. Do not infer origin from the brand's nationality or web domain.

## 2. IDEC SE2L safety laser scanner — exact model family candidate

Manufacturer-issued datasheet: https://jp.idec.com/idec-jp/ja/JPY/medias/EP1780-SE2L.pdf

The manufacturer datasheet identifies **SE2L-H05LP / SE2L-H05LPC** variants and states: 5.0 m maximum protection zone; 270° sensing angle; 30 ms scan cycle; Type 3; SIL 2; enclosure 80 × 80 × 95 mm; approximate mass 0.8 kg for cable model or 0.5 kg for connector model; IP65; 24 VDC supply; nominal 6 W without output load and up to 50 W maximum without output load. Outdoor operation is not permitted.

**Disposition: HOLD / not selected.** This is an actual safety-scanner candidate, but exact variant, safety-field configuration, mounting/coverage, cable routing, power peak, thermal impact, integration with the selected safety controller and total system risk assessment are not completed. A 0.5–0.8 kg scanner is material in a ~6 kg robot mass budget.

The datasheet does not prove COO, manufacturing site, ownership/control or sub-tier provenance for the supplied unit. The product must not be treated as an approved safety function until system-level risk assessment, integration and validation are completed.

## 3. SICK TiM781S-2174104 — navigation/measurement sensor candidate only

Manufacturer-issued datasheet: https://www.sick.com/media/pdf/9/49/149/dataSheet_TIM781S-2174104_1096363_en.pdf

The manufacturer datasheet identifies **TiM781S-2174104** and lists indoor application, 270° horizontal aperture, 15 Hz scan frequency, 0.33° angular resolution, measurement range 0.05–25 m at >90% remission, safety-related working range 0.05–5 m at 5% remission, 9–28 VDC supply and typical 4 W consumption (16 W with four maximum loaded digital outputs).

**Disposition: HOLD / not a safety-rated protective scanner selection.** The datasheet extract does not establish overall dimensions/mass in the reviewed information, and the safety-related working-range entry must not be confused with certification of a complete protective safety function. Need exact mounting CAD, weight, interface pinout, software compatibility, response/coverage analysis and system-level safety determination.

COO, manufacturing site, ownership/control and sub-tier provenance remain unverified.

## 4. Comparison and decision

| Candidate | Potential role | Known useful data | Current disposition |
|---|---|---|---|
| maxon EC-i 30, product 539474 | Motor core requiring separate gearbox | 36 V, 30 W, 34.8 mNm, 153 g, STEP listed | HOLD; gearhead and output requirements unresolved; provenance unverified |
| IDEC SE2L-H05LP / H05LPC | Safety laser scanner candidate | 270°, 5 m protection zone, Type 3/SIL 2, 0.5–0.8 kg, 24 V | HOLD; exact variant, coverage, integration, mass budget and provenance unresolved |
| SICK TiM781S-2174104 | Indoor measurement/navigation sensor candidate | 270°, 15 Hz, 0.33°, 9–28 V, 4 W typical | HOLD; geometry/mass and system safety scope unresolved; provenance unverified |

## 5. Important sourcing limitation

Finding an official manufacturer page or datasheet is only the first evidence step. It does not prove the origin of the particular shipped item, the current production site, beneficial ownership/control, sub-tier supplier chain, or origin of materials. Do not change any component row to NON_CHINA_VERIFIED from these web findings alone.

No purchase, sample order, CAD assembly placement, powered test or gate closure is authorized by this research.


## 6. Additional wheel-drive research — no selection

The following official manufacturer pages identify further integrated AGV/AMR wheel-drive candidates. These are catalogue-level screening leads only; none is approved for AI HOME.

### 6.1 Nanotec WD42 — integrated wheel-drive candidate

Manufacturer page: https://www.nanotec.com/eu/en/products/11091-wd42-compact-wheel-drives-with-motor

The manufacturer describes a wheel, gearbox, brushless DC motor and encoder integrated into a 103 mm overall-length unit, with wheel diameters from 75 to 140 mm, four reductions (12/15/21/26), rated motor power 183 W and rated speed up to 2.2 m/s.

**Disposition: HOLD / deprioritized for AI HOME Non-China sourcing.** The manufacturer publishes a released drawing for `WD10030-42xx-50-E4` (drawing 20002147 Rev.02): 100 mm wheel, 30 mm tire width, 103.5 ±1 mm axial dimension, four M8 mounting holes, and mass **1.7 ±10% kg per module**. The `xx` still denotes the reduction ratio and must be resolved to an exact orderable configuration. Four modules would weigh approximately **6.8 kg nominal before the rest of the robot**, exceeding the ~6 kg target; two modules would weigh approximately 3.4 kg before the rest of the robot. Nanotec states that R&D and low-volume production are in Germany/Bulgaria, while high-volume products are produced at its China site and further processed in Germany. The exact WD42 manufacturing route is not disclosed. Under PUI89's Non-China rule, this is **HOLD / exclude from mass-production sourcing unless the exact supplied MPN is tied to a verified non-China manufacturing and sub-tier chain**. Sources: released drawing 20002147 Rev.02; https://www.nanotec.com/eu/en/company/about-nanotec; https://www.nanotec.com/eu/en/company/locations.

### 6.2 Mabuchi MS-94BZC — integrated 24 V wheel drive

Manufacturer page: https://solution.mabuchi-motor.com/en/products/ms_series/ms94bzc

The manufacturer lists 24 V nominal, 202 W rated power, 8.6 Nm rated torque, 225 rpm rated speed, 17.2 Nm peak torque for up to 10 seconds, 150 × 187.5 × 200 mm overall dimensions, 150 mm wheel diameter and 4.5 kg mass. It includes a planetary gearbox, static holding brake, wheel and bracket. The manufacturer explicitly states the brake is for holding only, not braking. A controller and 3D CAD download are linked on the product page.

**Disposition: REJECT for a two-drive arrangement against the current ~6 kg robot target.** Two units would total 9.0 kg before chassis, battery, compute, sensors, wiring and other parts. One unit alone is 45% of the 10 kg ceiling. This is a mass-screening rejection, not a statement that the product is defective. Its holding brake cannot be counted as a dynamic service brake. Exact production-site COO, ownership/control and sub-tier/material provenance are not established by the product page; the current unit remains ineligible under the sourcing gate.

### 6.3 Nidec SU Series — modular AGV drive package

Manufacturer datasheet: https://moen.nidec.com/automation/-/media/Project/Nidec/MotionControl/PDFs/PDS_SU-Series-AGV-subassembly.pdf

The manufacturer describes an in-hub planetary AGV/mobile-service-robot drive, 12–60 VDC family range, standard 200 W or 400 W, 21:1 or 28:1 ratios, optional encoder and brake, and package options including gear motor, integral wheel, BLDC motor and controller.

**Disposition: HOLD / request exact configured package.** The reviewed datasheet does not identify an AI HOME-suitable exact MPN, unit mass, complete dimensions, torque-speed-duty data, or a complete native CAD/STEP package. The option code table includes a 48 V configuration; do not assume a 24 V variant from the broad family voltage statement. Request exact order code and configuration-specific manufacturer evidence. COO, manufacturing site, ownership/control and sub-tier provenance remain HOLD.

### 6.4 Sumitomo smartris — packaged AGV/AMR drive

Manufacturer page: https://us.sumitomodrive.com/en-us/product/agv-smartris

The manufacturer describes an integrated gear, servo motor and drive package, ECO/PRO families, reduction ratios, spring/PM brake options, resolver/absolute/safety encoder options, CANopen or RS-485 Modbus RTU, and STO options.

**Disposition: HOLD / likely industrial architecture reference, not selected.** Public product information reviewed does not provide an exact configured part number, unit mass, dimensions, rated voltage/current, or a configuration-specific CAD model. The page references catalog and CAD resources, but a product-specific engineering package and exact order code are required. Do not infer COO or control status from the brand. Manufacturing site, ownership/control and sub-tier provenance remain unverified.

### 6.5 Comparative screening outcome

| Candidate | Publicly identified data | Mass result against current target | Disposition |
|---|---|---|---|
| Nanotec WD42 / WD10030-42xx-50-E4 | Integrated wheel/motor/gearbox/encoder; 100 mm wheel; 48 V; 103.5 mm axial dimension | 1.7 ±10% kg each; four = ~6.8 kg nominal | HOLD / deprioritized: high-volume China production risk and exact MPN/site unverified |
| Mabuchi MS-94BZC | 24 V; 202 W; 4.5 kg each; integrated wheel/gearbox/holding brake | Two drives = 9.0 kg before all other subsystems | REJECT for two-drive architecture against ~6 kg target |
| Nidec SU Series | 12–60 V family; 200/400 W; 21:1/28:1; options | Unit mass not established | HOLD; exact order code and evidence needed |
| Sumitomo smartris | Integrated gear/servo/drive; brakes, feedback and STO options | Unit mass not established | HOLD; exact order code and evidence needed |

**Decision:** Nanotec WD42 is the most useful next exact-configuration enquiry from the public data reviewed because it is explicitly a compact integrated wheel drive and has a short stated overall length. This is only a research-priority ranking, not an engineering recommendation or approval. No candidate can enter the product assembly until the AI HOME drive requirements are frozen and the exact variant passes technical and Non-China provenance review.


## 7. Nanotec WD42 — updated technical manual review (variant remains HOLD)

Manufacturer product page: https://www.nanotec.com/us/en/products/11091-wd42-compact-wheel-drives-with-motor  
Manufacturer Technical Manual WD42, Version 1.1.0: https://www.nanotec.com/fileadmin/files/Handbuecher/robotics/whee-drives/wd42/WD42_Technical-Manual_V1.1.0.pdf

The official manual provides substantially more engineering detail than the product summary:

- The article-number pattern is `WD[wheel diameter]30-42[ratio]-50-[encoder]`; wheel diameter options are 075/100/125/140 mm, reductions 12/15/21/26 (actual ratios 11.76/15.45/20.64/25.62), and encoder options E3 incremental or E4 SSI absolute. This is a configurable family, not one exact MPN.
- Motor supply is **48 VDC**, rated current 5.9 A, peak current 17.7 A for up to 5 seconds (14.6 A for ratio 26).
- At a 100 mm wheel, rated speeds are 1.6 / 1.2 / 0.9 / 0.7 m/s for ratios 12 / 15 / 21 / 26. Rated/maximum output torques are 4.88/14.64, 6.41/19.23, 8.56/25.68 and 10.63/26.28 Nm respectively.
- Tire is 30 mm wide Vulkollan, 92 Shore A, with stated 200 kg wheel load capacity; manufacturer notes friction μ >0.25 on dry smooth concrete and warns of slip/wear on smooth steel.
- Black anodized parts are IP54; operating temperature −15 to +40 °C; non-condensing humidity up to 85%.
- Motor connector: M12 L-coded; encoder connector: M12 A-coded, 8-pin SSI or 12-pin incremental. Mounting uses four M8 × 1.25 screws, advised thread depth 12–14 mm and 20.8 Nm tightening torque.
- The manual calls WD42 partly completed machinery and states it must not be commissioned until the complete machine complies with applicable machinery requirements. Product integration and overall-system risk remain the integrator's responsibility.

**Important correction to the earlier preliminary candidate note:** WD42 is a 48 VDC family, not a 24 V motor candidate. Do not pair it with an assumed 24 V architecture. AI HOME's final bus voltage and power architecture remain unfrozen; compatibility is therefore HOLD pending a documented architecture decision.

**What is still missing:** exact configured orderable article number (the ratio placeholder `xx` must be resolved); complete exact-variant native CAD/STEP; continuous thermal/duty curve and controller requirements; brake/holding behavior (do not assume a brake); acoustic/efficiency data; exact manufacturing site and COO for the supplied unit; ownership/control and critical sub-tier/material provenance. The released drawing publishes 1.7 ±10% kg for the stated WD10030 configuration; that figure must be confirmed for the final exact order code.

**Disposition remains HOLD — not a preferred candidate.** The manufacturer’s public manufacturing statement creates a China-production risk, and four 1.7 kg modules would weigh about 6.8 kg nominal before chassis, battery, compute, sensors and wiring. Keep it out of the approved BOM and Product Assembly unless the manufacturer proves an exact non-China production route and the architecture is formally revised to meet the mass budget. Sources: Nanotec product page and Technical Manual Version 1.1.0, especially sections 4–5.


## 8. Further integrated wheel-drive screening — exact models and mass data

### 8.1 ElectroCraft MPW52 — highest-priority 24 V exact-model enquiry

Manufacturer product page: https://electrocraft.com/products/wheel-drives/mpw52/  
Manufacturer U.S. manufacturing locations: https://electrocraft.com/company/usa/  
Manufacturer global manufacturing footprint: https://electrocraft.com/company/

The manufacturer lists four configured models: MPW52-300V24, MPW52-300V48, MPW52-600V24 and MPW52-600V48. The 24 V options are useful for comparison without assuming that AI HOME has already frozen a 24 V bus.

Key manufacturer-published data:
- Integrated 52 mm BLDC motor, single-stage planetary gearbox and 150 mm wheel assembly.
- 24 V model MPW52-300V24: peak torque 6.8 Nm; continuous torque at rated speed 2.6 Nm; continuous stall torque 3.4 Nm; rated wheel speed 2.2 m/s; continuous power at rated speed 75 W.
- 24 V model MPW52-600V24: peak torque 12.4 Nm; continuous torque at rated speed 4.5 Nm; continuous stall torque 6.1 Nm; rated wheel speed 2.4 m/s; continuous power at rated speed 143 W.
- Peak current 17.4 A (300 winding) or 26.5 A (600 winding); continuous stall current 6.4 A or 11.4 A respectively.
- Mass without wheel: 1.25 kg (300 winding) or 1.41 kg (600 winding). Wheel mass is not included in this figure and remains required.
- Overall length without encoder and brake: 83 mm (300) or 95 mm (600).
- Maximum stated radial load 68 kg and axial load 22.7 kg per wheel.
- Encoder and electromagnetic brake are configurable options. The manufacturer describes the brake as holding position when power is removed; do not treat it as a dynamic service brake.

**Mass screening:** two motor/gearbox units without wheels would weigh 2.50 kg (300) or 2.82 kg (600), before the wheel assemblies, brackets, controller, chassis, battery, compute, sensors and wiring. This does not automatically fail the ~6 kg target, but no complete drive assembly mass is available. The 600 winding also carries high peak/continuous current demand and may consume a material part of the battery and thermal budget.

**Non-China HOLD:** ElectroCraft publicly lists manufacturing facilities in the United States, Taiwan and China and describes a global supplier network. This is a material sourcing risk, not proof that the MPW52 is China-made. The exact MPW52 order must have a manufacturer-issued exact MPN + manufacturing-site + COO declaration, and relevant ownership/control and critical sub-tier/material origin evidence. A U.S. headquarters or U.S. facility does not establish the origin of this exact wheel drive.

**Disposition: HOLD / highest-priority exact-configuration enquiry for the 24 V comparison.** Request exact option code with encoder/brake/cabling, full wheel-inclusive mass, dimensioned drawing, native CAD + STEP, torque-speed-duty/thermal curves, controller compatibility, brake duty rating, current manufacturing site, COO, ownership/control and critical sub-tier provenance. Do not place it in the product assembly yet.

### 8.2 Dexmart AWJ Series — Taiwan-origin candidate lead

Manufacturer: https://www.dexmart.com.tw/about  
Product listing: https://www.computextaipei.com.tw/en/product/CBA4659B8C39B7F7FDF1E460B5B5CAE42F29A496040D2911/info.html

Dexmart describes itself as a Taiwan-headquartered motion-control company designing and manufacturing integrated motion systems. Its AWJ Series listing describes an integrated wheel module combining motor, gearbox, encoder, optional electromagnetic brake, wheel and motor driver. The listed configuration is 48 VDC, 200 W, 134 mm wheel, 95 mm module length, 100 kg maximum single-wheel payload, 1.0 m/s maximum vehicle speed, dual encoder, and EtherCAT/CANopen/Modbus. The trade-show product listing states “Made in Taiwan”.

**Missing:** exact orderable MPN/configuration, unit mass, full dimensioned/native CAD + STEP, torque-speed-duty curves, brake duty rating, exact production-site declaration, beneficial ownership/control chain and sub-tier/material origin. The product listing is an exhibitor catalogue, not a substitute for manufacturer-issued exact-order evidence.

**Disposition: HOLD / request exact engineering package.** Taiwan is not China, but a Taiwan headquarters or product-page origin statement does not by itself verify the exact supplied unit's site, ownership/control or sub-tier provenance.

### 8.3 KELO drive 100 — mass-based rejection for AI HOME

Manufacturer product page: https://shop.kelo-robotics.com/product/kelo-drive-100/

The manufacturer identifies article **KPLD-0011**, a 5 kg drive module containing two 24 V direct-drive hub motors and two 4-inch wheels, with 4.8 Nm torque, 24/36 V supply, 20 A continuous and 50 A 30-second peak current, EtherCAT interface, and a 125 kg payload claim.

**Disposition: REJECT against the current ~6 kg robot target.** One module alone is 5 kg (about 83% of the entire target) before chassis, battery, compute, sensors, enclosure and wiring. Two drive modules would be 10 kg before the rest of the robot. This is a mass-screening rejection, not a quality judgement.

### 8.4 ATOMBOTIX integrated wheel modules — HOLD pending manufacturer/provenance identity

Public product listing: https://www.atombotix.com/IntegratedMotionModule/92.html

The listing provides model identifiers and 24 V data, including AB-HW-D107-P0.1-C50 (107 mm wheel, 100 W, 2 Nm, 1.5 kg), AB-HW-D130-P0.1-C30 (130 mm, 100 W, 3 Nm, 2 kg) and other larger/heavier options. These masses are potentially relevant to the current mass budget.

However, the reviewed listing does not provide enough primary evidence to establish the legal manufacturer, exact manufacturing sites, country of origin, ownership/control or critical sub-tier/material provenance. It also does not establish a full native CAD/STEP and detailed performance package for an exact configured unit.

**Disposition: HOLD / do not shortlist as a Non-China source until legal manufacturer and provenance are independently established.** Do not infer origin from website language or catalogue presentation.

### 8.5 Updated drive candidate comparison

| Candidate | Useful exact public data | Mass against ~6 kg target | Voltage / provenance | Disposition |
|---|---|---|---|---|
| ElectroCraft MPW52-300V24 / 600V24 | 150 mm wheel; 24 V; 6.8/12.4 Nm peak; 1.25/1.41 kg motor+gearbox without wheel | Two units = 2.50/2.82 kg without wheels | 24 V options; global footprint includes China; exact part COO HOLD | HOLD; best current exact 24 V enquiry |
| Dexmart AWJ Series | 134 mm wheel; 200 W; 95 mm length; 100 kg load; optional brake | Mass not published | 48 V; Made in Taiwan claim on exhibitor listing; exact site/ownership/sub-tier HOLD | HOLD; request exact package |
| Nanotec WD42 / WD10030-42xx-50-E4 | 48 V; 100 mm wheel; 4.88–10.63 Nm rated torque; 0.7–1.6 m/s for 100 mm wheel; 1.7 ±10% kg each | Four modules = 6.8 kg nominal | Nanotec states high-volume production in China; exact unit site/COO unresolved | HOLD / deprioritize; do not use for production without verified non-China route |
| ATOMBOTIX AB-HW-D107-P0.1-C50 | 24 V; 100 W; 2 Nm; 1.5 kg listing | Two units = 3.0 kg (listing basis; exact assembly contents require confirmation) | Manufacturer/site/COO/ownership not verified | HOLD; provenance gate unresolved |
| KELO KPLD-0011 | 24/36 V; 4.8 Nm; two direct-drive wheels in one module | Single module = 5 kg; two = 10 kg | Product page lists Germany-based company; exact COO/ownership/sub-tier still not verified | REJECT on current mass target |

**Updated decision:** ElectroCraft MPW52-300V24 remains the first 24 V technical enquiry because useful torque/current data and motor+gearbox mass are published, but ElectroCraft publicly lists manufacturing in China and Taiwan as well as the United States. Exact MPN/site/COO and sub-tier provenance are therefore HOLD; it is not a Non-China-cleared source. Dexmart AWJ is the strongest Taiwan-origin lead for a possible 48 V architecture because the exhibitor listing states Made in Taiwan and provides 134 mm wheel / 95 mm module length / 200 W / 100 kg single-wheel load, but exact mass, MPN, CAD, production site and sub-tier provenance remain missing. Nanotec WD42 is deprioritized due the manufacturer's stated high-volume China production and the 1.7 kg per-module mass. This is a research enquiry ranking only. No candidate is approved or placed into the product assembly.
