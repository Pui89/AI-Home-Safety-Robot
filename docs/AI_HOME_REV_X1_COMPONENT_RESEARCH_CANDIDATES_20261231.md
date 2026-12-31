# AI HOME Rev X1 — Component & Supplier Provenance Research Dossier

**Record:** P89-AIHOME-COMP-RESEARCH-20261231  
**Research date:** 31 December 2026  
**Owner:** GPT/PUI89  
**Status:** Candidate discovery only — no component approved  
**Assembly manifest:** `cad/ai_home_rev_x1_cad_v0_2/assembly_manifest.json` remains empty  
**Procurement / supplier contact / account creation:** Not authorised

## 1. Executive result

Official manufacturer sources now identify several real, exact component candidates with technical data and, for some mechanical items, official STEP downloads. This is useful progress for G-01, but **none is promoted into the approved BOM or native assembly**. Product datasheet and public CAD availability do not prove the manufacturing country of the delivered lot, the origin of subassemblies/materials, or acceptable ownership/control.

No manufacturer document has been copied into the controlled CAD directory in this research pass. Official STEP downloads are linked below; where CAD access is login-gated, it is explicitly recorded. Before redistributing vendor CAD inside the repository, the licence/terms must be checked. No vendor account has been created.

## 2. Component candidate register

Status meanings:
- **RESEARCH_ONLY:** exact candidate found; technical/provenance review incomplete.
- **HOLD:** cannot be used in CAD/BOM as an approved component.
- **NOT SELECTED:** no system architecture, interface, quantity or duty point has been approved.

| ID | Subsystem | Exact candidate / manufacturer part ID | Official evidence located | CAD / dimensional evidence | COO / ownership finding | Decision |
|---|---|---|---|---|---|---|
| DRV-CAND-001 | Drive motor | FAULHABER 3274G024BP4; Part No. **3274.00001** | 24 V; rated torque up to 158 mNm; no-load speed 8,820 rpm; Ø32 × 74 mm; 325 g. Official product page and datasheet. | Official 3D-CAD ZIP and dimension drawing available from product page. | FAULHABER public location list includes a Taicang, China subsidiary; that does not prove this motor is China-made. Exact plant/lot COO, sub-tier origins and acceptable ownership/control evidence remain unverified. | RESEARCH_ONLY / HOLD |
| DRV-CAND-002 | Drive motor alternative | maxon EC-i 30, 50 W, Hall sensors; Part No. **539477** | 24 V; nominal torque 55.5 mNm; nominal speed 8,830 rpm; stall current 33 A; 240 g. | Official STEP ZIP (227 KB) and dimension drawing on product page. | maxon says Braun-family-owned, Swiss-headquartered, with eleven production sites worldwide. Exact production site/lot COO and all sub-tier inputs remain unknown. | RESEARCH_ONLY / HOLD |
| DRV-GEAR-CAND-001 | Gearhead | FAULHABER **32GPT 24:1** | Exact displayed configuration: 2 stages, 24:1, max continuous torque 3 Nm, intermittent 4 Nm, Ø32 × 34.7 mm, approx. 157 g. | Official 3D-CAD ZIP and datasheet available. Product page shows family/configuration; exact order/article variant still needs confirmation. | Manufacturing site and lot/sub-tier origin not verified; FAULHABER China subsidiary exposure remains to be screened. | RESEARCH_ONLY / HOLD |
| DRV-GEAR-CAND-002 | Gearhead alternative | maxon GP 32 HD; Part No. **526091** | 111:1; max continuous torque 8 Nm; intermittent 12 Nm; Ø32 mm; length 55.1 mm; 277 g; max motor shaft diameter 4 mm. | Official STEP CAD ZIP listed on product page. | maxon family ownership is documented, but exact product site/lot COO and sub-tier origins are not. Do not pair with motor 539477 until shaft diameter, flange, pinion, load and manufacturer combination are verified. | RESEARCH_ONLY / HOLD |
| MOB-CAND-001 | Passive support caster | Blickle **LEX-POEV 80XR-SG**; ID **611061**, EAN 4047526611064 | 80 × 32 mm; 140 kg dynamic at 4 km/h; 350 kg static; 102 mm total height; 100 × 85 mm plate; 80 × 60 mm bolt spacing; roller bearing; 0.6 kg. | Official product page has full dimensions. CAD download requires registered account/login; not downloaded. | Blickle describes itself as family-run and manufactures products in-house in Germany. Exact item/lot COO and origin of materials/subcomponents still need evidence. | RESEARCH_ONLY / HOLD; passive caster only |
| MOB-CAND-002 | Passive support caster alternative | TENTE Agila **2470PJP075P40**; Order No. **990004471** | 75 mm wheel; 100 mm overall height; 75 kg capacity; 60 × 60 mm square plate. Official datasheet listed. | CAD files require login; not downloaded. | Exact production site, lot COO, sub-tier origin and ownership evidence remain unverified. | RESEARCH_ONLY / HOLD; passive caster only |
| BAT-CELL-CAND-001 | Battery cell | Saft **MP 176065 xtd**; UN 38.3 report identifies model/part number MP 176065 xtd or 1P MP 176065 xtd; tested-type Part No. **07947H** (same-type numbers 70007H, 70127C, 70530E) | 3.65 V; 5.6 Ah; 20.4 Wh; 11 A continuous / 22 A pulse; 60.5 × 68.7 × 18.65 mm; 135 g. Manufacturer page says manufactured in EU; UL 1642 and IEC 62133 Ed. 2 design claims. | Official dimensional drawing and datasheet located; no manufacturer STEP found in this pass. | Saft is wholly owned by TotalEnergies and operates multiple manufacturing sites. Exact factory and delivered-lot COO, sub-tier inputs, and ownership/control policy review remain open. | RESEARCH_ONLY / HOLD; no pack/BMS design implied |
| BAT-CELL-CAND-002 | Battery cell alternative | Murata **US18650VTC6** | 3.6 V; 3,120 mAh nominal; 46.6 g; Ø18.5 × max 65.2 mm. Official datasheet includes 30 A discharge test curves at 23 °C; this is not treated as a standalone continuous-current approval. | Official dimensional drawing and product datasheet; no official STEP located. | UN 38.3 summary identifies Tohoku Murata Manufacturing Co., Ltd. in Fukushima, Japan as cell manufacturer/test lab, but this is not lot-specific COO proof. Delivered lot must be documented as Japan-made; Murata's global supply chain remains to be screened. | RESEARCH_ONLY / HOLD |
| BAT-CELL-CAND-003 | Battery cell alternative — strong Taiwan-site evidence | Molicel **INR-21700-P45B** | Official product datasheet: 3.6 V nominal; 4.5 Ah typical / 4.3 Ah minimum; 16.2 Wh typical; manufacturer-rated continuous discharge 45 A (80 °C cut-off); 21.55 × 70.15 mm max; 70 g max. 2024 IEC 62133-2 certificate identifies model and Taiwan manufacturer/factory. | Official dimensional drawing and datasheet; no official STEP located. | Molicel states E-One Moli is a TCC Group subsidiary. TCC consolidated statements at 30 Sep 2024 list TCC Recycle Energy Technology as 100% owner of E-One Moli Energy; the 2024 IEC certificate identifies the Kaohsiung factory for this model. However, TCC reported a 2025 incident at the Xiaogang/Kaohsiung plant and production reallocation to Tainan, and its current ESG page describes a Malaysia contract-manufacturing site for mature products. The exact current P45B production site and delivered-lot COO must therefore be re-confirmed. Parent beneficial-control and upstream material screening remain open. | RESEARCH_ONLY / HOLD — strongest battery candidate for provenance follow-up, not approved |
| SNS-CAND-001 | Humidity / temperature | Sensirion **SHT45-AD1B-R2**; Material No. **3.000.645** | Official ordering table identifies exact part; typical accuracy ±1.0 %RH and ±0.1 °C. | Official package outline and land-pattern guidance; this is a PCB sensor, so ECAD footprint/package outline is the relevant interface, not a large mechanical STEP assembly. | Sensirion Holding AG is Swiss-domiciled; exact package assembly/test site, wafer/fab and lot COO, sub-tier origin and ownership/control evidence remain unverified. | RESEARCH_ONLY / HOLD |
| SNS-CAND-002 | Environmental gas / pressure / humidity / temperature | Bosch Sensortec **BME688** | Official datasheet and product page; 8-pin LGA, 3.0 × 3.0 × 0.93 mm; detects VOCs and other gases including CO/H₂ in the ppb range. Gas scanning is application-specific and may require BME AI-Studio training/configuration. | Package dimensions/datasheet; no manufacturer STEP located in this pass. ECAD footprint required. | Exact package manufacturing site, lot COO, sub-tier origin and ownership/control evidence not verified. Not a certified smoke, CO or gas alarm and must not replace certified household alarms. | RESEARCH_ONLY / HOLD |
| PWR-CAND-001 | Battery monitor / protector IC | Texas Instruments **BQ76952** | Active; 3–16 series Li-ion/Li-polymer/LiFePO₄ monitor/protector; voltage/current/temperature protection, cell balancing and diagnostics. | Official datasheet and package details; complete BMS PCB is not supplied by this IC. | TI global manufacturing/fab and assembly/test site for a delivered lot not verified; ownership/control and sub-tier evidence still required. | RESEARCH_ONLY / HOLD |
| PWR-CAND-002 | 3-phase motor gate-driver IC | Texas Instruments **DRV8323** | Active; 6–60 V three-phase smart gate driver; current-shunt amplifier variants and protection/diagnostic features. | Official datasheet/package information; not a complete motor controller, power stage or safety stop. | TI lot manufacturing site, sub-tier origin and provenance remain unverified. | RESEARCH_ONLY / HOLD |
| PWR-CAND-003 | Multi-cell charger IC | Analog Devices **LTC4162-L** | 4.5–35 V input; 1–8 series Li-ion/polymer cells; up to 3.2 A charge; PowerPath and I²C telemetry; JEITA temperature control. | Official datasheet/product page; no complete charger PCB/adapter/pack supplied. Not assumed compatible with the Saft candidate until cell/series/charge profile is engineered. | ADI lot manufacturing site, sub-tier origin and ownership/control evidence remain unverified. | RESEARCH_ONLY / HOLD |
| PWR-CAND-004 | DC/DC regulator | TRACO POWER **TSR 2-2450** | Active; 6.5–36 V input; 5 V / 2 A output; 14 × 7.5 × 10.1 mm; 2.6 g; non-isolated. | Official datasheet and public STEP file link located. | Exact manufacturing site/lot COO, sub-tier origin and ownership/control remain unverified. This is a point-of-load regulator, not a battery charger or complete power-protection design. | RESEARCH_ONLY / HOLD |

## 3. Key engineering cautions before any pairing

1. **Motor and gearhead are not a drive unit yet.** A gear ratio, output shaft, coupling, wheel, bearing support, brake, controller, encoder and thermal duty must be selected as a compatible manufacturer combination. The 24 V motor candidates have high no-load speeds; do not infer wheel torque/speed from catalogue maxima.
2. **The passive caster candidates are not powered drive wheels.** Their overall height (100–102 mm) and plate footprint must be compared against the actual 270 × 320 × 304 mm envelope, chassis deck height, wheel sweep and floor-clearance requirements. Their large rated load does not establish suitability for this robot.
3. **Battery cell is not a battery pack.** Cell count, topology, pack interconnect, fuse, contactor/MOSFETs, BMS, enclosure, thermal sensing, charging connector and charger are not selected. No cells should be combined into a pack from this research alone.
4. **Sensors are not safety alarms.** BME688's gas scanner requires application-specific configuration/training and is cross-sensitive to multiple gases; it cannot be represented as a certified CO/smoke detector or alarm. SHT45 is a humidity/temperature sensor.
5. **The TI/ADI parts are IC-level candidates.** They do not replace complete schematics, PCB, MOSFET selection, current sensing, thermal design, firmware, independent hardware shutdown or safety validation.
6. **A CAD file is not an interface approval.** Every vendor STEP must be checked against exact MPN/revision, datasheet, dimension drawing, coordinate system and hash. STEP geometry alone does not supply tolerances, material properties, mass accuracy or manufacturing acceptance.
7. **No selected candidate has been placed in the assembly.** The manifest stays empty until G-01/G-02 review and separate Founder approval.

## 4. Ownership and Non-China screening — current public evidence

| Manufacturer | Public ownership / footprint evidence found | Open provenance risk | Status |
|---|---|---|---|
| maxon | Official 2026 statement: Braun family owns the group; Swiss headquarters; eleven production sites worldwide. | Exact site for each MPN/lot; magnet, winding, bearing, encoder and electronics origins; sub-tier and production-input mapping. | HOLD |
| Blickle | Official history states family business since 1953; legal notice identifies German GmbH & Co. KG; company claims in-house manufacture / Made in Germany. | Exact 611061 manufacturing batch/site and raw-material/bearing/nylon/rubber origin; documentary ownership register still required. | HOLD |
| FAULHABER | Officially describes itself as an independent family-run group; its stated development/production locations include Germany, Switzerland, USA, Romania and Hungary. Its locations directory also lists a Taicang, China subsidiary. | The existence of a China subsidiary is a supply-chain exposure, not proof this motor is China-made. Exact production site/lot, subassemblies, materials and sub-tier origin remain unverified. | HOLD |
| Saft | Officially states wholly owned subsidiary of TotalEnergies; Saft has 16 manufacturing sites. Product page says MP 176065 xtd manufactured in EU. | Exact EU factory, batch COO, sub-tier inputs, and ownership/control review against PUI89 policy. | HOLD |
| Murata | Official manufacturer/test summary names Tohoku Murata Manufacturing in Fukushima, Japan for US18650VTC6. | Exact production lot/site and upstream materials; global manufacturing exposure and traceability. | HOLD |
| Molicel / E-One Moli | TCC consolidated statements at 30 Sep 2024 show TCC Recycle Energy Technology held 100% of E-One Moli Energy; a 2024 IEC certificate names a Kaohsiung factory for P45B. | TCC reported a 2025 Xiaogang plant incident and production reallocation to Tainan; its 2025 ESG page also refers to Malaysia contract manufacturing. Current factory/site allocation, lot COO, parent beneficial control and upstream material/sub-tier origin must be re-verified. | HOLD — prioritise provenance follow-up; site continuity risk |
| Sensirion | Swiss-listed Sensirion Holding AG. Its 2025 annual report discloses 3%+ voting-right holders; the reported beneficial owner of 7-Industries Holding B.V. is Israeli and other named significant holders are Swiss. No China-linked significant holder is disclosed in that table. | The report does not disclose every sub-3% holder; exact package assembly/test, wafer/fab, lot COO and sub-tier evidence remain open. No conclusion of zero Chinese shareholders is justified. | HOLD |
| Bosch Sensortec | Official product and datasheet documentation available. | Exact manufacturing site, package assembly/test, upstream fab, ownership/control and sub-tier origin. | HOLD |
| Texas Instruments | Officially reports seven assembly/test sites worldwide and a global manufacturing footprint that includes Chengdu, China as well as Malaysia, Japan, the US and other sites. | China manufacturing exposure exists at supplier level. Exact BQ76952/DRV8323 fab and assembly/test sites per lot must be documented; only a fully traceable non-China lot could be considered. | HOLD / HIGH PROVENANCE RISK |
| Analog Devices | Official product documentation and current datasheet available. | Exact fab/assembly/test site per lot; sub-tier provenance and ownership/control screening. | HOLD |
| TRACO POWER | Official product, datasheet and STEP reference available. | Exact manufacturing site and sub-tier origins for the model; ownership/control evidence. | HOLD |
| TENTE | Official exact product and datasheet listing available. | Exact production plant, lot COO, materials and sub-tier provenance; ownership evidence. | HOLD |

**Non-China gate is not passed for any candidate.** A brand's nationality, headquarters, family ownership, “Made in Germany” marketing or a manufacturer test-lab address is not a substitute for actual lot-specific COO and full sub-tier/input traceability. The PUI89 policy excludes China-origin or China-controlled inputs; unknown or conflicting evidence remains HOLD.

## 5. Official source links

### Drive
- FAULHABER 3274G024BP4 / 3274.00001: https://eshop.faulhaber.com/en/3274G024BP4/3274G024BP4
- FAULHABER 3274 BP4 dimension drawing: https://www.faulhaber.com/fileadmin/Import/Media/EN_3274_BP4_DFF.pdf
- FAULHABER locations: https://www.faulhaber.com/en/about-us/locations/
- FAULHABER 32GPT 24:1: https://eshop.faulhaber.com/en/32GPT-24-1/32GPT-24-1
- maxon EC-i 30 539477: https://www.maxongroup.com/maxon/view/product/motor/ecmotor/EC-i/539477
- maxon GP 32 HD 526091: https://www.maxongroup.com/maxon/view/product/gear/planetary/gp32/526091
- maxon ownership and production-site statement (2026): https://www.maxongroup.com/en-us/news-and-events/news/new-chair-of-the-board-of-directors-and-stable-fiscal-year-at-maxon-301718
- Bosch parent ownership structure: https://www.bosch.com/company/\n- TI global manufacturing / assembly-test sites: https://www.ti.com/en-us/about-ti/worldwide-manufacturing/assembly-test

### Mobility / caster
- Blickle LEX-POEV 80XR-SG (611061): https://www.blickle.com/product/lex-poev-80xr-sg-611061
- Blickle ownership / company history: https://www.blickle.com/company/about-blickle
- Blickle legal entity / register details: https://www.blickle.com/imprint
- TENTE 2470PJP075P40 (Order 990004471): https://www.tente.com/en-ca/index.php/detail/019b1ac0f6d17314ab9a4d849cfa8114

### Battery
- Molicel INR-21700-P45B official product page: https://www.molicel.com/inr-21700-p45b/
- Molicel INR-21700-P45B official datasheet: https://www.molicel.com/wp-content/uploads/%E7%84%A6%E9%BB%9E%E7%94%A2%E5%93%81INR21700P45B_1.4_Product-Data-Sheet-of-INR-21700-P45B-80109.pdf
- Molicel IEC 62133-2 certificate (2024; manufacturer/factory listed in Taiwan): https://www.molicel.com/wp-content/uploads/IEC-62133_CN243FND-001_Cert_JPTUV-160335_extsigned.pdf
- Molicel UN 38.3 test report (2021; same model, older rated capacity): https://www.molicel.com/wp-content/uploads/1201-UN-INR21700P45B-Enex.pdf
- Molicel manufacturing sites: https://www.molicel.com/contact/
- TCC 2024 Q3 consolidated statements (ownership chain): https://www.tccgroupholdings.com/uploads/files/shares/report/2024/2024%203Q%20Consolidated%20Financial%20Statements.pdf
- TCC official 2025 Xiaogang plant incident / production reallocation updates: https://www.tccgroupholdings.com/en/news/68772006e03bd ; https://www.tccgroupholdings.com/en/news/688741ca3dea1
- TCC 2025 ESG / manufacturing resilience statement: https://www.tccgroupholdings.com/en/esg/energy-transmission
- TCC 2025 Annual Report: https://media.taiwancement.com/web_tcc/comm/pdf/Annual_Report/en/2025%20Annual.pdf
- Saft MP 176065 xtd product datasheet/dimensions: https://saft4u.saft.com/fr/download_file/58d1fabc-9a46-4c07-8df1-0a00d3a1e7a9/English
- Saft UN 38.3 test summary: https://saft4u.saft.com/en/download_file/9127e9d1-122d-418b-8266-5bbf4978d66a/English
- Saft ownership and manufacturing footprint: https://saft.com/en/about-saft/saft-in-brief
- Murata US18650VTC6 datasheet: https://www.murata.com/-/media/webrenewal/products/batteries/cylindrical/datasheet/us18650vtc6-product-datasheet.ashx?cvid=20250324010000000000&la=ja-jp
- Murata US18650VTC6 UN 38.3 summary: https://www.murata.com/-/media/webrenewal/products/batteries/cylindrical/pdf/us18650vtc6-boat.ashx?cvid=20191210051622000000&la=en-us
- Murata cylindrical battery product lineup: https://www.murata.com/en-us/products/batteries/cylindrical

### Sensors
- Sensirion SHT4x datasheet: https://sensirion.com/media/documents/33FD6951/6555C40E/Sensirion_Datasheet_SHT4x.pdf
- Sensirion SHT4x product support: https://d.sensirion.com/product-support/sht4x-humidity-and-temperature-sensor
- Sensirion Annual Report 2025 (shareholders and corporate governance): https://sensirion.com/media/media/file/23149187/69AF0241/Sensirion_Annual_Report_2025_EN.pdf
- Bosch Sensortec BME688: https://www.bosch-sensortec.com/en/products/environmental-sensors/gas-sensors/bme688
- Bosch BME688 datasheet: https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bme688-ds000.pdf

### Power electronics
- TI BQ76952: https://www.ti.com/product/BQ76952
- TI DRV8323: https://www.ti.com/product/DRV8323
- Analog Devices LTC4162-L: https://www.analog.com/en/products/LTC4162-L.html
- TRACO POWER TSR 2-2450: https://www.tracopower.com/model/tsr-2-2450
- TRACO POWER TSR 2 datasheet: https://www.tracopower.com/sites/default/files/products/datasheets/tsr2_datasheet.pdf
- TRACO POWER official STEP file endpoint (ZIP): https://www.tracopower.com/media/1884/download?attachment=

## 6. G-01 / G-02 closure plan

### G-01 — component evidence
1. Choose the architecture and requirements for each subsystem before selecting a candidate.
2. For each exact MPN, obtain official current datasheet, outline drawing, STEP/ECAD footprint, lifecycle status, manufacturer site and technical support evidence.
3. Match the STEP and drawing to the exact MPN/revision; record file hashes and source URLs.
4. Obtain exact factory and lot COO; collect material/subassembly/sub-tier evidence, not only distributor invoice or generic declaration.
5. Check exact interfaces, mass, electrical/thermal ratings and system-level suitability.
6. Keep candidates in research-only until technical review and explicit Founder approval.

### G-02 — supplier and supply-chain evidence
1. Obtain current official registry and shareholder/beneficial-control documents for the legal manufacturer and critical sub-tier manufacturers.
2. Identify the actual manufacturing site for each MPN and delivered lot.
3. Map critical subassemblies, materials, processing, production inputs and test/packaging sites.
4. Exclude China-origin/China-controlled items and any supplier with undisclosed or unverifiable control/origin.
5. Verify certifications by certificate number, issuer, scope, site and validity dates; a logo alone is not evidence.
6. Reassess for every lot or approved supplier/site change.

## 7. Release decision

- G-01 Component MPN / datasheet / STEP / COO: **HOLD** — real candidates identified; no candidate fully qualified.
- G-02 Ownership / Non-China: **HOLD** — some corporate ownership evidence located, but no complete manufacturer/site/sub-tier/lot proof.
- G-03 Native master assembly: **HOLD** — no approved components; manifest remains empty.
- G-04 through G-10: **HOLD** — no approved geometry/electrical design/physical prototype or test evidence.
- G-11 Factory / G2: **HOLD** — no factory qualification or Founder-authorised engagement.

**No product part has been selected or approved. No vendor has been contacted. No CAD has been sent to a vendor. No RFQ, account registration, purchase, procurement, fabrication or physical test has been authorised.**
