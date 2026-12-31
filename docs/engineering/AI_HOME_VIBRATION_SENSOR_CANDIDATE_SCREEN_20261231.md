# AI HOME — Vibration Sensor Candidate Screening Note

**Document ID:** PUI89-AIH-VIB-SCR-001  
**Revision:** 1.1  
**Date:** 31 December 2026  
**Status:** RESEARCH ONLY — NO CANDIDATE SELECTED / ZCOR-6 NOT CLEARED  
**Related functions:** MFR-051 through MFR-054  
**Related execution plan:** PUI89-AIH-FT-001

## 1. Screening result

Three technically distinct candidates have been identified. They serve different possible roles and must not be treated as interchangeable or as approved parts.

| Candidate | Technical characteristics from official manufacturer data | Potential role | Provenance / decision |
|---|---|---|---|
| Analog Devices ADXL355BEZ | 3-axis digital MEMS; 20-bit; ±2/±4/±8 g; low noise (22.5 µg/√Hz typical at ±2 g); programmable digital filters; SPI/I²C; up to 1 kHz bandwidth | Low-noise onboard chassis / low-amplitude condition-monitoring study | Exact MPN/lot COO, wafer fab, assembly, final test and sub-tier NOT VERIFIED. HOLD |
| STMicroelectronics IIS3DWBTR | 3-axis digital vibration sensor; ±2/±4/±8/±16 g; up to 6 kHz (±3 dB); 26.667 kHz ODR; 75 µg/√Hz typical with 3 axes; 1.1 mA; SPI; 3 KB FIFO; self-test | Wider-bandwidth onboard vibration study, especially higher-frequency mechanical signals | ST has a global manufacturing network that includes China facilities and external foundries/subcontractors. Product-page COO field is present but no exact value is exposed in the static public page reviewed. Exact MPN/lot route NOT VERIFIED. HOLD |
| PCB Piezotronics 354C03 | Triaxial piezoelectric ICP® accelerometer; 100 mV/g; ±50 g peak; 0.5–2 kHz (±5%); 0.2–6 kHz (±3 dB); 4-pin connector | Possible external bench/reference measurement instrument, not a default embedded robot sensor | PCB says most products are manufactured in the USA and lists US manufacturing facilities; parent is Amphenol. Exact 354C03 lot COO and sub-tier chain NOT VERIFIED. HOLD |

**No part is selected.** A sensor may be appropriate for one signal path and unsuitable for another. The robot's chassis sensor, motor/gearbox sensor placement and fixed environmental vibration nodes require separate requirements and potentially different transducers.

## 2. Candidate detail — ADXL355BEZ

| Field | Finding |
|---|---|
| Manufacturer | Analog Devices, Inc. |
| Candidate MPN | ADXL355BEZ (device family ADXL355) |
| Device type | Low-noise, low-drift, low-power 3-axis MEMS accelerometer |
| Digital interface | SPI / I²C |
| Output resolution | 20-bit ADC |
| Measurement ranges | ±2 g, ±4 g, ±8 g |
| Noise density | 22.5 µg/√Hz typical at ±2 g; 25 µg/√Hz at ±8 g |
| Low-pass filter passband | Programmable; datasheet table gives approximately 0.977 Hz to 1 kHz |
| Operating temperature | −40 °C to +125 °C |
| Package | Hermetic 14-terminal LCC; approximately 6 mm × 5.6 mm × 2.2 mm |
| Technical disposition | Candidate for further engineering evaluation only |
| COO / exact manufacturing site | NOT VERIFIED for this exact MPN / lot |
| Assembly / test site and sub-tier | NOT VERIFIED for this exact MPN / lot |
| ZCOR-6 disposition | HOLD — do not procure, specify as approved, or freeze CAD around it |

Technical values are device-family specifications, not a guarantee of the performance of an assembled AI HOME sensor board or installed system.

## 3. Candidate detail — IIS3DWBTR

The ST datasheet identifies a 3-axis digital vibration sensor with a 6 kHz (±3 dB) bandwidth, 26.667 kHz output data rate, ±2/±4/±8/±16 g ranges, 3 KB FIFO and embedded self-test. The manufacturer describes use in industrial vibration and condition monitoring.

**Potential advantage:** greater specified bandwidth than ADXL355, making it a useful alternative to evaluate for higher-frequency motor, gearbox or bearing-related signatures.

**Limitations:** higher noise density than ADXL355 on the cited typical values; a higher data rate increases data-handling and aliasing requirements; the sensor's package/PCB mounting transfer function still requires validation. A datasheet does not establish detection performance for any AI HOME mechanical fault.

**Provenance hold:** ST's public corporate material lists manufacturing sites in multiple countries, including Shenzhen, China, and reports use of external foundries / OSATs. The IIS3DWBTR product page includes a Country of Origin field but the reviewed public page did not expose an exact value. This does not prove the part is China-origin; it means the exact MPN/lot origin and route remain unverified. Under ZCOR-6 it cannot be selected or procured without authoritative part/lot evidence.

## 4. Candidate detail — PCB Piezotronics 354C03

The manufacturer's product page identifies the 354C03 as a triaxial ceramic-shear ICP® accelerometer with 100 mV/g sensitivity, ±50 g peak range, a 4-pin connector and a 0.5–2 kHz frequency range at ±5% (0.2–6 kHz at ±3 dB).

**Potential role:** a possible external reference/bench sensor for future controlled vibration testing. It is not a low-power digital MEMS device and would require compatible signal conditioning / constant-current excitation, cabling, acquisition hardware and a calibrated measurement chain. This is not a purchase recommendation and no such equipment is authorised in the current zero-cost phase.

**Provenance:** PCB states that most of its products are manufactured in the USA and publicly lists US manufacturing facilities for sensors and signal-conditioning electronics. PCB Piezotronics is a wholly owned subsidiary of Amphenol Corporation. These corporate and facility facts do not prove the country of origin, exact production site or sub-tier chain for model 354C03 or any particular lot. Exact MPN/lot evidence and ownership/control review remain required. HOLD.

## 5. Potential fit and limitations across the candidates

- Three-axis measurements permit orientation-aware vibration analysis, but sensor orientation, mounting stiffness, board resonance and transfer path must be documented.
- The ±2/±4/±8 g ranges of ADXL355 may not be sufficient for every shock or impact condition; IIS3DWB adds ±16 g. The PCB 354C03 offers a higher peak range but requires an external measurement chain.
- The maximum bandwidth or output data rate does not by itself define usable system bandwidth. Sampling, anti-alias filtering, mounting resonance, mechanical coupling, timestamp jitter and acquisition integrity must be assessed.
- A board-level sensor does not directly measure motor shaft, gearbox tooth, wheel bearing or fastener condition unless placement and mechanical transfer path are demonstrated.
- A single onboard sensor cannot provide whole-house vibration coverage. Environmental monitoring needs separately placed fixed nodes with their own power, communication, privacy, provenance and calibration assessment.
- No anomaly thresholds, fault diagnoses, detection rates or false-alarm performance may be claimed from datasheet values or synthetic data.

## 6. Non-China provenance review

Corporate-level manufacturing footprints are screening clues, not product-origin proof:
- Analog Devices describes a hybrid network with internal sites and external foundry / assembly / test partners, including the US, Ireland, Thailand, Malaysia and the Philippines. This does not identify the ADXL355BEZ wafer fab, assembly location, final test site or sub-tier route.
- ST publicly lists manufacturing facilities in Europe and Asia, including Shenzhen, China, and reports external foundry / OSAT use. This does not establish the IIS3DWBTR route, but it makes exact part/lot evidence essential.
- PCB Piezotronics states most products are made in the USA and publishes US facility information; it is owned by Amphenol. This does not prove the 354C03 MPN/lot origin or all upstream materials.

Required before any ZCOR-6 clearance:
1. Manufacturer or authorised supply-chain declaration for exact MPN and lot.
2. Wafer / sensing-element fabrication country and site; external foundry disclosure sufficient for PUI89 policy.
3. Assembly, packaging and final test country/site.
4. COO certificate or authoritative product/lot-level origin evidence.
5. Package, die, substrate, crystal / sensing material and other relevant sub-tier provenance where required.
6. Current manufacturer legal entity, ownership/control and relevant strategic/control relationships.
7. Official datasheet, product lifecycle status, revision, traceability and change-notification information.
8. Confirmation that the exact proposed board/module does not introduce China-origin or China-controlled components, PCB, firmware, tooling or assembly inputs.

If the manufacturer or supply chain cannot provide adequate evidence without a paid engagement, keep the candidate on HOLD. Do not pay, order samples or contact suppliers under this zero-cost preparation baseline.

## 7. Required next engineering steps (no hardware purchase)

1. Define separate measurement requirements for chassis, motor/gearbox, wheel/bearing and ambient/room vibration.
2. Establish target frequency bands and peak acceleration from credible system operating assumptions and future reference measurements; do not invent acceptance limits.
3. Compare candidate signal quality, bandwidth, range, power, mounting and acquisition complexity against the actual requirements.
4. Build a sensor interface contract independent of any chosen MPN: axes, units, timestamp, sample rate, full-scale range, clipping, missing samples, calibration state, sensor health and mounting identity.
5. Extend deterministic tests with synthetic sine, multi-tone, impulse, swept-frequency, drift, clipping, saturation, missing-sample and timestamp-jitter inputs.
6. Keep simulation results labelled SOFTWARE / SYNTHETIC ONLY.
7. Once a provenance-cleared physical candidate and calibrated reference instrument are available under separate authorization, define bench tests for sensor noise, frequency response, repeatability, mounting transfer, motor/load/speed variation and false alarms.

## 8. Authoritative public references

- Analog Devices, ADXL355 official product page: https://www.analog.com/en/products/adxl355.html
- Analog Devices, ADXL354/ADXL355 Rev. D datasheet: https://www.analog.com/media/en/technical-documentation/data-sheets/adxl354_adxl355.pdf
- Analog Devices, MEMS accelerometer selection guidance: https://www.analog.com/en/resources/analog-dialogue/articles/choosing-the-most-suitable-mems-accelerometer-for-this-application-part-1.html
- Analog Devices, Thailand manufacturing facility announcement: https://www.analog.com/en/newsroom/press-releases/2026/3-19-2026-adi-strengthens-global-manufacturing-resilience-thailand-facility.html
- Analog Devices FY2026 Form 10-K: https://www.sec.gov/Archives/edgar/data/6281/000000628126000089/adi-20261031.htm
- STMicroelectronics IIS3DWB official product page: https://www.st.com/en/mems-and-sensors/iis3dwb.html
- STMicroelectronics IIS3DWBTR Rev. 8 datasheet: https://www.st.com/resource/en/datasheet/iis3dwb.pdf
- ST manufacturing facilities: https://www.st.com/content/st_com/en/about/manufacturing-at-st/our-facilities.html
- ST FY2025 manufacturing and subcontracting disclosure: https://investors.st.com/static-files/89fd46b2-3d02-49db-93a2-652c38ac38b2
- PCB Piezotronics 354C03 official product page: https://www.pcb.com/products?m=354c03
- PCB Piezotronics manufacturing history: https://www.pcb.com/about/history
- PCB Piezotronics responsible manufacturing and ownership: https://www.pcb.com/about/our-values
- PCB Piezotronics quality certificate and listed US manufacturing sites: https://www.pcb.com/ContentStore/mktg/Quality/PCB%20AS9100%20Certification.pdf

## 9. Decision

**ADXL355BEZ, IIS3DWBTR and PCB 354C03 = RESEARCH CANDIDATES ONLY / ZCOR-6 HOLD.** No part, supplier, COO, manufacturing site, sub-tier chain, BOM line or purchase is approved. Choose by measured requirement fit only after origin and ownership are verified. The vibration subsystem remains HOLD until its requirements, architecture, executable tests, exact part provenance, calibration and physical bench evidence are separately closed.
