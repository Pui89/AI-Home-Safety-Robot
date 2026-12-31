# AI HOME — Vibration Sensor Candidate Screening Note

**Document ID:** PUI89-AIH-VIB-SCR-001  
**Revision:** 1.0  
**Date:** 31 December 2026  
**Status:** RESEARCH ONLY — CANDIDATE NOT SELECTED / ZCOR-6 NOT CLEARED  
**Related functions:** MFR-051 through MFR-054  
**Related execution plan:** PUI89-AIH-FT-001

## 1. Screening result

One technically relevant component candidate was identified from the official manufacturer documentation:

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
| Intended screening role | Possible onboard chassis/condition-monitoring sensor; not yet an approved environmental sensor node |
| Technical disposition | Candidate for further engineering evaluation only |
| COO / exact manufacturing site | NOT VERIFIED for this exact MPN / lot |
| Assembly / test site and sub-tier | NOT VERIFIED for this exact MPN / lot |
| ZCOR-6 disposition | HOLD — do not procure, specify as approved, or freeze CAD around it |

Technical values above are from the ADXL354/ADXL355 Rev. D datasheet and official ADI product information. They are device-family specifications, not a guarantee of the performance of an assembled AI HOME sensor board or installed system.

## 2. Potential fit and limitations

**Potential fit**
- Three axes permit orientation-aware vibration measurements.
- Low noise density and low offset drift are attractive for low-amplitude condition-monitoring research.
- Digital filtering and SPI/I²C simplify a local embedded acquisition interface.
- Low current draw is favourable for a battery-powered robot.

**Limitations / unresolved engineering**
- The ±2/±4/±8 g ranges may not be sufficient for every shock, impact or high-vibration condition. Define the real measurement envelope before selecting a range.
- The 1 kHz maximum low-pass passband is not a universal guarantee of usable vibration bandwidth in the assembled system. Board resonance, mounting stiffness, sampling configuration, filtering, alias rejection and timestamp jitter must be assessed.
- A board-level sensor does not directly measure motor shaft, gearbox tooth, wheel bearing or fastener condition unless its location and mechanical transfer path are demonstrated.
- A single onboard sensor cannot provide whole-house vibration coverage. Environmental monitoring needs separately located fixed nodes with their own power, communication, privacy, provenance and calibration assessment.
- No anomaly thresholds, fault diagnoses, detection rates or false-alarm performance may be claimed from datasheet values or synthetic data.

## 3. Non-China provenance review

ADI's public corporate material describes a hybrid manufacturing network with internal sites and external foundry / assembly / test partners. Publicly identified operations include facilities in the United States, Ireland, Thailand, Malaysia and the Philippines. ADI also reports use of third-party wafer foundries and subcontractors.

This corporate-level footprint does **not** establish the actual country of origin or manufacturing route of ADXL355BEZ. It does not identify the wafer fab, assembly location, final test site, package material sources or sub-tier chain for a particular MPN/lot. It also does not replace current ownership/control screening.

Required before any ZCOR-6 clearance:
1. Manufacturer or authorised supply-chain declaration for exact ADXL355BEZ MPN and lot.
2. Wafer fabrication country/site and any external foundry disclosure sufficient for PUI89 policy.
3. Assembly, packaging and final test country/site.
4. COO certificate or authoritative product/lot-level origin evidence.
5. Package, die, substrate and other relevant sub-tier provenance where required.
6. Current manufacturer legal entity, ownership/control and relevant strategic/control relationships.
7. Official datasheet, product lifecycle status, revision, traceability and change-notification information.
8. Confirmation that the exact proposed board/module does not introduce China-origin or China-controlled components, PCB, firmware, tooling or assembly inputs.

If the manufacturer or supply chain cannot provide adequate evidence without a paid engagement, keep this candidate on HOLD. Do not pay, order samples or contact suppliers under this zero-cost preparation baseline.

## 4. Required next engineering steps (no hardware purchase)

1. Define separate measurement requirements for chassis, motor/gearbox, wheel/bearing and ambient/room vibration.
2. Establish target frequency bands and peak acceleration from credible system operating assumptions and future reference measurements; do not invent acceptance limits.
3. Compare the ADXL355 family against at least two alternative manufacturers using official datasheets and documented origin evidence.
4. Build a sensor interface contract independent of any chosen MPN: axes, units, timestamp, sample rate, full-scale range, clipping, missing samples, calibration state, sensor health and mounting identity.
5. Implement deterministic signal-processing tests with synthetic sine, multi-tone, impulse, swept-frequency, drift, clipping, saturation, missing-sample and timestamp-jitter inputs.
6. Keep simulation results labelled SOFTWARE / SYNTHETIC ONLY.
7. Once a provenance-cleared physical candidate and calibrated reference instrument are available under separate authorization, define bench tests for sensor noise, frequency response, repeatability, mounting transfer, motor/load/speed variation and false alarms.

## 5. Authoritative public references

- Analog Devices, ADXL355 official product page: https://www.analog.com/en/products/adxl355.html
- Analog Devices, ADXL354/ADXL355 Rev. D datasheet: https://www.analog.com/media/en/technical-documentation/data-sheets/adxl354_adxl355.pdf
- Analog Devices, Choosing the Most Suitable MEMS Accelerometer for Your Application — Part 1: https://www.analog.com/en/resources/analog-dialogue/articles/choosing-the-most-suitable-mems-accelerometer-for-your-application-part-1.html
- Analog Devices, Thailand manufacturing facility announcement (19 March 2026): https://www.analog.com/en/newsroom/press-releases/2026/3-19-2026-adi-strengthens-manufacturing-resilience-thailand-facility.html
- Analog Devices FY2026 Form 10-K, production resources and manufacturing network: https://www.sec.gov/Archives/edgar/data/6281/000000628126000089/adi-20261031.htm

## 6. Decision

**ADXL355BEZ = TECHNICAL CANDIDATE ONLY / ZCOR-6 HOLD.** It is not an approved part, supplier, country of origin, manufacturing site, BOM selection or purchase authorization. The vibration subsystem remains HOLD until its requirements, architecture, executable tests, exact part provenance, calibration and physical bench evidence are separately closed.
