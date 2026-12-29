# AI HOME — Vendor Evidence and FreeCAD Bootstrap V0.1

**Status:** Research audit and runnable macro draft. Not a component approval or manufacturing release.

## 1. FreeCAD runtime
Official FreeCAD download page currently identifies FreeCAD 26.3 (December 3, 2026) and provides Windows x86_64 installer (430.9 MB) and portable package (344.5 MB). FreeCAD is free/open-source under LGPL-2.0-or-later. The GPT execution container has no FreeCAD executable or Python module, and network DNS is unavailable from that container, so installing/running FreeCAD here was not possible in this run.

Recommended local path: use the official Windows x86_64 installer or portable build, then run the supplied macro from FreeCAD. Verify downloaded file SHA256 against the official release page. No paid service is needed.
Source: https://www.freecad.org/download/

## 2. Manufacturer evidence audit

| Component | Exact identity / evidence | Published data extracted | CAD availability | Decision |
|---|---|---|---|---|
| Hokuyo UST-10LX | Official page identifies UST-10LX; 50×50×70 mm; 130 g; 10–30 V; ≤150 mA; startup 450 mA; 270°; 25 ms; 0.25°; 10 m white target / 4 m 10% reflectance | Direct official product page | STEP/IGES download rows exist, but member login/registration and restrictive download terms are required; GPT cannot log in or accept on user's behalf | DIMENSION PROXY ONLY; vendor CAD NOT OBTAINED; origin HOLD |
| SICK TiM571-9950101S01 | Official data sheet identifies part no. 1079742; 60×60×86 mm; 250 g; 9–28 V; typical 4 W; 270°; 15 Hz; 1-scan response typical 67 ms | Official SICK PDF | Product page references CAD models; exact downloadable vendor CAD not obtained | DIMENSION PROXY ONLY; lifecycle/origin HOLD; not a protective safety scanner |
| maxon DCX 16 S | Family catalogue only; not an exact configured order code. 6 V column: 6 V, 6610 rpm no-load, 3760 rpm nominal, 5.36 mNm nominal torque, 0.65 A nominal current, 1.48 A stall current, 12.6 mNm stall torque; motor family dimensions Ø16 mm, 26.5 mm max envelope length | Official maxon catalogue page | 2D family drawing is available in catalogue; exact configured CAD and order code not obtained | FAMILY CANDIDATE ONLY; exact order code and factory/origin HOLD |
| maxon GPX 16 | No exact configured ratio/order code/datasheet verified in this audit | Configuration-level performance evidence missing | Exact CAD not obtained | HOLD — do not size drive from generic family data |
| Molicel INR-21700-P45B | Official product page: 3.6 V nominal, 4.5 Ah typical, 45 A discharge, max Ø21.6 × 70.2 mm, max 69 g | Official product page; detailed datasheet download form requests contact details | Cell dimension proxy only; no pack CAD | CELL CANDIDATE ONLY; pack/BMS/COO HOLD |
| BesTech HCX-D685/CW1233ALJS 3S BMS | Datasheet found; states Shenzhen, China factory address and 3S 30 A | Manufacturer datasheet identifies China factory | Not modeled | REJECTED — China-origin manufacturing site violates PUI89 exclusion |
| HP0180WL1-12V/8A charger | 12.6 V, 8 A datasheet hosted by distributor; manufacturer-issued origin declaration absent | Datasheet says 3S Li-ion, CC/CV; pack compatibility unproven | Not modeled | HOLD — manufacturer identity, actual site, chemistry/profile and origin unverified |

### Important motor data correction
An earlier candidate note quoted a 6 V DCX16S configuration at 1.28 A nominal and 4.79 A stall. The maxon family catalogue reviewed in this run lists the 6 V column as 0.65 A nominal and 1.48 A stall. No exact configured order code is present; therefore the earlier figures are withdrawn from sizing and marked unverified. Use only the exact configured datasheet when an order code is selected.

### LiDAR suitability warning
Hokuyo UST-10LX and SICK TiM571 are treated as navigation/obstacle sensing candidates, not safety-rated protective scanners. A 2D scan plane does not prove coverage of floor-level hazards, transparent/black objects, overhangs, small pets, stairs or all bumper-height contacts. Independent protective sensing and mechanical bumper strategy remain necessary.

## 3. Dimension proxy geometry
Generated STEP contains five solids:
- Hokuyo UST-10LX envelope 50×50×70 mm;
- SICK TiM571 envelope 60×60×86 mm;
- Molicel P45B cell cylinder Ø21.6×70.2 mm;
- maxon DCX16S family envelope Ø16×26.5 mm (simplified cylinder, not shaft/connector geometry);
- provisional sensor bracket keep-out 190×70×5 mm.

All five solids passed CadQuery validity and STEP export/re-import checks. This is **dimension-proxy geometry, not vendor-supplied CAD**. It is not suitable for final mounting, interference, thermal, tolerance or production drawings. Vendor CAD remains required.

## 4. FreeCAD macro
`P89_AI_HOME_BUILD_DIMENSION_PROXY.FCMacro` creates an editable FreeCAD document with named objects and traceability properties. Run it only in a locally installed FreeCAD runtime. The macro has not been executed in GPT runtime because FreeCAD is absent; therefore no .FCStd result is claimed yet.

## 5. Battery architecture HOLD
Do not infer a 3S pack from a 3.6 V cell. 3S nominal/full-charge values are 10.8 V / 12.6 V only if 3S Li-ion topology is deliberately chosen and exact cell/pack limits are confirmed. A 6 V DCX16S motor cannot be connected directly to a 3S pack without a suitable drive stage / DC-DC architecture. BMS thresholds, current capability, balancing, temperature sensing, fault interruption, pack construction and charger profile must be designed together. A generic 3S BMS module is not an approved safety design.

## 6. Physical test instrumentation plan

| Test | Instrument / fixture | Minimum record | Status |
|---|---|---|---|
| Mass / payload / wheel reactions | Calibrated scales or load cells, level fixture | Calibration ID, resolution, each wheel reaction, repeatability | NOT RUN |
| CoG / support polygon | Four-point scales + geometry jig; controlled tilt table with restraint | X/Y/Z CoG method, load cases, tip onset margin | NOT RUN |
| Speed / stopping time / distance | Independent optical tachometer or encoder plus calibrated distance reference / high-frame-rate video; synchronized trigger | Raw time series, speed, trigger latency, stopping distance, uncertainty | NOT RUN |
| Slope / grade | Calibrated digital inclinometer and secured tilt fixture | Actual angle, surface, direction, wheel slip, stop result | NOT RUN |
| E-stop / motor inhibit | Isolated low-voltage bench supply, DMM, current probe, oscilloscope/logic analyser, guarded test fixture | Dual-channel states, contactor/drive outputs, reset behavior, fault injection | NOT RUN |
| Shutter / capture inhibit | Controlled optical setup, photodiode or image test target, DMM/current probe, bus capture trace | Shutter transmission, camera rail and data-path isolation, fail-closed behavior | NOT RUN |
| Thermal / electrical | Calibrated thermocouples, logger, DMM, DC current probe, programmable supply/load where suitable | Current/voltage/temperature vs time, ambient, duty, cutoff | NOT RUN |

Borrow/rent calibrated equipment where possible to preserve zero-cost constraint. Do not use uncalibrated consumer phone sensors as sole acceptance evidence. No moving-robot test near people, pets, stairs or unrestrained edges. Physical test requires signed risk assessment, barriers, tether/fixture, spotter and emergency isolation.

## 7. Remaining externally gated evidence
- Hokuyo: member login/download terms for STEP; exact delivered-unit COO/site/ownership/sub-tier declarations.
- SICK: exact CAD download and lifecycle/COO/site/ownership declarations.
- maxon: configured exact order code, gearhead ratio, motor/gearbox performance curve, CAD, radial/axial loading, life and manufacturing-origin evidence.
- Molicel: detailed datasheet and cell/lot COO/site declarations; pack assembler and all pack sub-tier origin declarations.
- BMS and charger: select only after pack topology/load analysis; exclude any China-origin part or manufacturing input.
- E-stop/shutter hardware: selected exact parts, schematic review and built hardware.
- Instrumented physical EVT: actual prototype, calibrated instruments, raw logs and witnessed review.

**NOT READY FOR MANUFACTURE. NOT APPROVED TO ENERGISE. NOT CERTIFIED.**
