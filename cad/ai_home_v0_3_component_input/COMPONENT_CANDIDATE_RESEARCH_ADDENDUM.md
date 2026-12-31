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

**Disposition: HOLD / priority for exact-variant enquiry, not selected.** The public page reviewed does not expose a fixed exact MPN configuration, unit mass, complete torque/current curves or exact variant CAD in the extracted information. Request a configured article number, dimensional drawing/native CAD/STEP, mass, continuous/peak torque-speed-duty curves, wheel load/life data, brake options, encoder/controller pairing, and exact manufacturing-site/ownership/sub-tier evidence. Do not infer Non-China origin from the German company address.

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
| Nanotec WD42 | Integrated wheel/motor/gearbox/encoder; 103 mm length; 183 W | Unit mass not established | HOLD; request exact configuration and mass |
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

**What is still missing:** exact configured orderable article number; exact variant dimensional drawing and native CAD/STEP; measured/declared mass for that exact configuration; continuous thermal/duty curve and controller requirements; brake/holding behavior (do not assume a brake); acoustic/efficiency data; current manufacturing site and COO for the exact supplied unit; ownership/control and critical sub-tier/material provenance. The manual does not state product mass in the reviewed text.

**Disposition remains HOLD — research candidate only.** It may be evaluated in a separate architecture study after AI HOME voltage, wheel geometry, speed, torque, load and mass allocations are defined. It is not approved for BOM or Product Assembly. Sources: Nanotec product page and Technical Manual Version 1.1.0, especially sections 4–5.
