# AI HOME Public Component and Provenance Screen — 2027-01-01

**Status: research leads only. No component selected, approved, purchased, or ZCOR-6 cleared. No supplier was contacted.** This screen uses publicly accessible manufacturer or official event/exhibitor material only. It does not establish actual country of origin for a particular shipped unit, legal beneficial ownership, all sub-tier origins, current stock, commercial-use rights, or mechanical/electrical suitability.

## 1. FAULHABER — configured 3216.R0095 motor/gearhead

- Official eShop identifies part number 3216.R0095 and a configured 3216 BXTH SC motor with 22GPT 196:1 gearhead; displayed assembly length 55.5 mm, diameter 32 mm, mass 136 g; motor output up to 20 W. Product page provides datasheet, drawing and 3D CAD downloads.
- Official company profile describes FAULHABER as an independent family-run group headquartered in Schönaich, Germany. Its locations page lists development/production locations in Germany, Switzerland, USA, Romania and Hungary, and also lists FAULHABER Drive System Technology (Taicang) Co., Ltd. in China.
- **Unresolved:** exact manufacturing site and COO for the configured 3216.R0095 assembly, product-specific sub-tier provenance, and ownership/control evidence at the required level. Corporate headquarters and family-run description are not product COO proof.
- **Disposition:** HOLD / research lead only. Do not use this corporate origin summary to infer component COO.

Sources:
- https://eshop.faulhaber.com/en/combination/3774688f6dc450547faf3b87bda4c4eb
- https://www.faulhaber.com/en/about-us/company/company-profile/
- https://www.faulhaber.com/en/about-us/locations/

## 2. ElectroCraft — MPW52 wheel drive

- Official product page lists MPW52 configured models, including MPW52-600V24-0000-S009 (no brake) and MPW52-600V24-1000-S009 (with brake), as well as 48 V variants. Exact suffix/configuration matters.
- Official MPW52 data sheet reports 1.41 kg for the 600-stack motor and gearbox only, excluding wheel and other integration items. Four units total 5.64 kg before wheels, chassis, battery, electronics, enclosure and sensors. This four-drive configuration is therefore rejected against the provisional 4–6 kg complete-robot target; this is not a final product mass assessment.
- ElectroCraft's official company page describes U.S. manufacturing facilities, while its public manufacturing statement also notes a global supplier network and overseas engineering/production facilities. A U.S. company address or U.S. facility list does not prove where a particular MPW52 unit is made.
- **Unresolved:** exact manufacturing site/COO for each configured MPW52 MPN, cell/material/sub-tier provenance where applicable, product-specific ownership/control evidence, and fit to frozen torque, speed, geometry, brake, thermal and electrical requirements.
- **Disposition:** HOLD. Four MPW52-600V24 drives are not a viable candidate under the provisional mass target; no purchase or alternate MPW52 configuration is approved.

Sources:
- https://electrocraft.com/products/wheel-drives/mpw52/
- https://electrocraft.com/files/downloads/Datasheets/gearmotors/MPW52-DataSheet-US.pdf
- https://electrocraft.com/news/electrocrafts-decades-long-commitment-to-us-motor-and-drive-manufacturing/
- https://electrocraft.com/company/usa/

## 3. Dexmart — AWJ Series integrated drive wheel

- Official event/exhibitor listing identifies Dexmart Technology Corporation's AWJ Series all-in-one drive wheel module: 48 V, 200 W, 134 mm wheel, 95 mm module length, 100 kg maximum payload per wheel, 1.0 m/s maximum speed, electromagnetic brake optional; listing states Made in Taiwan.
- Dexmart's official website describes its Taiwan motion-control business and says it designs/manufactures integrated systems. Its legal notice gives a registered address in New Taipei City, Taiwan.
- **Unresolved:** a fixed orderable MPN/configuration (the series is customizable), exact site and COO for all subcomponents, beneficial ownership/control at the required level, and sub-tier origin evidence. Public statements do not establish complete ZCOR-6 provenance.
- **Disposition:** HOLD / research lead only. Do not assume optional brake, wheel, encoder, driver or safety functions are present in an unspecified custom variant.

Sources:
- https://www.computextaipei.com.tw/en/product/CBA4659B8C39B7F7FDF1E460B5B5CAE42F29A496040D2911/info.html?cr=183&lt=data
- https://www.dexmart.com.tw/about
- https://www.dexmart.com.tw/privacypolicy

## 4. ZCOR-6 disposition and next evidence

| Candidate | Public evidence found | Unresolved for ZCOR-6 | Decision |
|---|---|---|---|
| FAULHABER 3216.R0095 | German family-run group; multi-country production network including China subsidiary; exact configured product page | Actual configured assembly COO/site, upstream materials/sub-tiers, beneficial ownership/control | HOLD |
| ElectroCraft MPW52 | U.S. manufacturing facilities; global/overseas supply/production network; exact variants and mass data | MPW52-specific factory/COO, upstream sub-tiers, beneficial ownership/control | HOLD; four 600-stack units rejected under provisional mass target |
| Dexmart AWJ Series | Taiwan company/public Made-in-Taiwan product listing and nominal series specs | Fixed MPN, exact assembly/site/COO, beneficial ownership/control, all sub-tiers | HOLD |

No candidate is cleared solely by brand nationality, headquarters address, marketing statement, trade-show listing, or a generic corporate manufacturing statement. Continue only with exact public primary-source evidence and maintain unknown fields as HOLD. Supplier outreach, RFQ, NDA, disclosure, purchase, or physical integration remains outside this work increment and requires separate Founder authorization.


## 5. PowerTech Systems — PowerBrick 12V-7.5Ah Pro

- The current official product page identifies the PowerBrick 12V-7.5Ah Pro and lists several product-code variants (BT1-700 through BT4-700). It reports 12.8 V, 96 Wh, 0.92 kg and 151 × 65 × 92 mm; the page describes an integrated BMS and IP65 enclosure.
- The official product page states that most manufacturing takes place in France, and the current linked manufacturer PDF identifies PowerTech Systems SAS in France. This is evidence of the company's manufacturing footprint and document issuer, not proof that this exact pack/lot was assembled in France or that its cells and sub-tier materials are non-China.
- A separate older MSDS identifies LiFePO4 chemistry but does not close exact cell-maker, lot COO, manufacturing-site or upstream origin.
- **Unresolved:** exact orderable pack MPN/variant among the listed codes, cell manufacturer and cell COO, pack assembly site/lot, BMS board and firmware provenance, charger compatibility, beneficial ownership/control and sub-tier evidence.
- **Disposition:** HOLD. Do not select or purchase; do not assume two 12 V units in series are a qualified 24 V pack without manufacturer confirmation and independent electrical review.

Sources:
- https://www.powertechsystems.eu/products/12v-lithium-battery-pack-powerbrick/7-5ah-12v-lithium-ion-battery-pack-powerbrick/
- https://www.powertechsystems.eu/wp-content/uploads/specs/PowerBrick_PRO%2B_batterie_Lithium-Ion_12V_7.5Ah.pdf
- https://www.powertechsystems.eu/

## 6. Sensirion — SHT41-AD1F humidity/temperature sensor

- Official Sensirion product material identifies SHT41-AD1F as a filtered humidity/temperature sensor. Public specifications include typical RH accuracy 1.8% RH, typical temperature accuracy 0.2 °C, 1.08–3.6 V supply, I²C and a 1.5 × 1.5 × 0.69 mm package. The current catalog exposes SHT41-AD1F-R2 as an inventory variant.
- **Unresolved:** exact die fabrication, assembly/test site and lot COO for the exact SHT41-AD1F-R2, PCB/module assembly origin if used, ownership/control and sub-tier provenance. Public performance specifications do not establish ZCOR-6.
- **Disposition:** HOLD / technical candidate only. Do not freeze a PCB footprint or select a module until exact supply-chain evidence and calibration/placement requirements are reviewed.

Sources:
- https://sensirion.com/products/catalog/SHT41-AD1F
- https://sensirion.com/products/catalog/SHT41-AD1F?show_inventory=SHT41-AD1F-R2

## 7. Terabee — TB-IND-TOF-1-RS485

- The official Terabee specification sheet identifies the exact product code TB-IND-TOF-1-RS485, with 0.5–12.5 m range, 11 ms measurement access, RS485/Modbus, 94 × 56 × 31 mm, 99 g and IP65. The sheet warns that performance depends on target reflectivity and lighting; its stated near-range accuracy is ±4 cm in the first 4 m.
- A distributor listing currently marks this exact part number obsolete. This is a lifecycle warning from a distributor, not a manufacturer-issued end-of-life notice; obtain authoritative current lifecycle confirmation before considering it.
- **Unresolved:** current orderability/lifecycle, exact manufacturing site and COO, module sub-tier provenance, ownership/control, and performance on target surfaces and under actual AI HOME lighting.
- **Disposition:** HOLD; not suitable as a safety-rated obstacle sensor on the public accuracy statement alone.

Sources:
- https://www.terabee.com/wp-content/uploads/2019/06/IND-TOF-1_specification-sheet.pdf
- https://www.digikey.com/en/products/detail/terabee-sas/tb-ind-tof-1-rs485/13682866

## 8. PCB Piezotronics — 354C03 vibration reference candidate

- The official product page provides model-specific technical and accessory information for 354C03; the manufacturer's corporate page states PCB Piezotronics is a wholly owned subsidiary of Amphenol Corporation.
- PCB's corporate manufacturing statements and facility information are not proof of the 354C03 lot's COO, assembly/test site or upstream sub-tier route.
- **Unresolved:** exact 354C03 production site/lot COO, sensor element and connector/cable provenance, beneficial ownership/control and complete measurement-chain requirements.
- **Disposition:** HOLD / possible future reference instrument only; no purchase or test equipment acquisition authorised.

Sources:
- https://www.pcb.com/products?m=354c03
- https://www.pcb.com/about

## 9. ZCOR-6 research conclusion

Public-source research has added technical details and better-defined lifecycle/provenance questions, but it has **not** cleared any of these candidates. Exact lot/site COO, ownership/control and relevant sub-tier provenance remain mandatory. No brand nationality, company headquarters, distributor listing or generic statement that most manufacturing occurs in a country is accepted as proof of exact product origin. Unknown = HOLD; China origin/control = REJECT. Supplier contact, RFQ, paid service, samples and procurement remain unauthorised.
