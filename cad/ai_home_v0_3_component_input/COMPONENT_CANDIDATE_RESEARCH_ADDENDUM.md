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
