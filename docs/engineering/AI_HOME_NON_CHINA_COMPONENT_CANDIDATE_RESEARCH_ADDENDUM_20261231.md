# AI HOME — Non-China component candidate research addendum
**Date:** 31 December 2026  
**Status:** Public-source desk research only / NOT SELECTED / NOT APPROVED / HOLD  
**Scope:** Add candidate leads for drivetrain, battery/BMS and distance sensing. No company has been contacted. No quote, sample, CAD disclosure, procurement or engineering service is authorised.

## Screening rules
- Preserve the AI HOME target envelope 270 × 320 × 304 mm and complete mass target 4–6 kg (absolute ceiling 10 kg). These are design targets, not measured prototype values.
- Do not lower safety, durability, battery or electrical quality to fit the envelope.
- China-origin or China-controlled parts, manufacturers and relevant dependencies are excluded. Unknown actual COO, manufacturing site, ownership/control or sub-tier provenance = HOLD.
- Public product claims are leads, not proof of manufacturing origin, quality, certification scope, ownership or suitability.
- Candidate selection requires exact orderable MPN, current manufacturer-issued datasheet, mass/dimensions, torque/current/thermal/duty/brake data, source CAD/STEP, actual manufacturing site, legal ownership/control and sub-tier provenance.
- Phase 1 remains zero-cost and no-contact. This research does not authorise supplier enquiries.

## 1. Drive and wheel candidates

| Candidate | Publicly stated data | Preliminary screen | Missing evidence / disposition |
|---|---|---|---|
| FAULHABER 3216.R0095 configured drive system (3216X024BXTH SC 3809 + 22GPT 196:1) | Official FAULHABER eShop lists 24 V motor, 32 mm diameter, 55.5 mm configured length, 136 g, 22 mm planetary gearhead, 196:1 ratio, output torque up to 1.3 Nm and intermittent torque up to 1.8 Nm; motor continuous output up to 20 W. | **New compact drivetrain lead with an exact configured part number.** More dimensionally plausible than industrial wheel-hub motors, but no brake is listed and torque/speed/traction adequacy cannot be assessed until wheel radius, robot mass, gradient, stopping and duty requirements are frozen. | Exact brake/encoder/controller configuration, continuous output torque at the configured ratio, shaft/radial loads, CAD revision, actual COO/manufacturing site, ownership/control and sub-tier provenance HOLD. Not selected. |
| Dunkermotoren BG 45x15 dPro CO/IO (24 V variant) | Manufacturer catalog lists 24 V variant, nominal torque 0.15 Nm, nominal speed 4,580 rpm, nominal output 71.9 W, motor mass 0.63 kg and motor length 135 mm; gearboxes, encoder and brake are optional modular items. | **Comparative industrial motor lead, probably oversized/heavy for current mass target** before gearbox, brake, wheel and mounts. | Full configured assembly CAD/mass, gearbox ratio/output torque, brake and encoder MPNs, current/thermal duty, actual COO/site and ownership/sub-tier provenance HOLD. Not selected. |
| MinebeaMitsumi / NMB BLDC wheel-hub motor | Integrated planetary gear, BLDC motor, brake and electronics; 48 V; 360 W continuous S1, 660 W intermittent S3, 1,300 W maximum; 20 A nominal; 2.2 Nm brake holding torque; RS485/CAN options | High-quality industrial architecture lead, but power class appears high for the compact 4–6 kg home robot. No wheel diameter or mass shown on the public category page. | Exact MPN, dimensions, mass, wheel diameter, rated wheel torque/speed, brake details, manufacturing site/COO, ownership and sub-tier provenance all HOLD. Not selected. |
| PMW Dynamics XR / IG via ACTRONIC-SOLUTIONS | Integrated in-wheel brushless motors; 24/48 V windings; IG family with gearbox; page lists 0.5–1.5 kW family and IGmini 320 W; ratios and optional brake variants | Technically relevant wheel-drive architecture; listed power range likely oversized except possibly the smallest IGmini configuration. | Exact model/MPN, continuous torque/current, dimensions, mass, brake/encoder configuration, thermal duty, actual COO/site and sub-tier provenance HOLD. Not selected. |
| IntelliGienic 128 mm integrated BLDC drive wheel (Taiwan) | 128 mm wheel; 24–48 VDC; 5 Nm max torque; 2,000 rpm; 15 A; industrial AMR/AGV use | 128 mm wheel is incompatible with the current 80 mm reference-wheel geometry without a controlled redesign. | Exact orderable MPN, mass, rated torque/speed, brake, encoder, dimensions, COO/site and ownership/sub-tier evidence HOLD. Do not change geometry to fit this candidate. |
| Trumman MGW160-K350E / MGW160-K350M | 160 mm wheel; 24 VDC; 350 W; 90 Nm rated torque; 350 kg maximum wheel load; encoder or electromagnetic-brake variants | REJECT for current design baseline: 160 mm wheel conflicts with 80 mm reference diameter and 90 Nm / 350 kg wheel class is grossly beyond the apparent home-robot scale. | Reconsider only after an approved architecture change; no current fit claim. |
| SDP/SI NR3-AGV060B01 kit | 60 mm frame motor; 9:1 gearbox; 156 mm wheel; 11.52 Nm wheel torque; 24/48 V; kit assembly weight 15 kg; no brake | REJECT: 15 kg kit alone exceeds AI HOME's 10 kg complete-mass ceiling, and 156 mm wheel conflicts with the 80 mm reference. |

## 2. Battery and BMS candidates

| Candidate | Publicly stated data | Preliminary screen | Missing evidence / disposition |
|---|---|---|---|
| Murata FORTELION LIPY041WWPCSY6 | 25.6 V / 21 Ah / 537 Wh; BMU included; CAN; IP54; IEC/UL 62133, IEC 62619, UL 2271, CE EMC/RoHS; 195 × 132 × 180 mm; approx. 6.5 kg | REJECT for the current 4–6 kg complete-robot target: the module alone weighs approx. 6.5 kg before chassis, drives, sensors or compute. | Not a viable current P1 battery candidate unless the product mass target is formally redesigned; no such change is authorised. |
| PowerTech Systems (France) PowerBrick 12V-7.5Ah Pro | Current official product page and the current PDF linked from it state 12.8 V / 7.5 Ah / 96 Wh; 0.92 kg; 151 × 65 × 92 mm; 15 A continuous (192 W), 20 A under 30 s (256 W), 105 A ±10 A instantaneous for max 100 ms, built-in BMS, IP65, CE/RoHS/UN38.3; manufacturer states up to four 12 V units in series. Two in series nominally provide 25.6 V / 7.5 Ah / 192 Wh at 1.84 kg; series current is not additive and the complete system power/fault coordination must be confirmed. | **Promising small-pack envelope lead, NOT selected.** 15 A continuous may be insufficient for some drive transients; motor and compute load budget is not frozen. | A legacy 2017 manufacturer PDF found in search conflicts (1.08 kg, 4 A continuous, 7.5 A <30 s, IP56). The current product page/current linked PDF are more recent and agree with each other, but the exact current orderable MPN/variant and revision history still require confirmation. Series BMS coordination, charger compatibility, fault isolation, actual cell manufacturer/COO, manufacturing site, ownership and sub-tier provenance remain HOLD. |
| PowerTech Systems (France) PowerBrick 24V-32Ah | Public product page states 25.6 V / 32 Ah / 819 Wh; 6.8 kg; 197 × 166 × 169 mm; 50 A continuous; integrated BMS and IP65. | **REJECT for current mass target**: 6.8 kg battery alone exceeds the 4–6 kg complete-robot target, before any other subsystem. | Do not use for current P1 baseline. The product page does not prove cell COO or full sub-tier provenance. |
| Hellpower Energy (Austria) custom pack | Company states custom LiFePO4/NMC/LTO packs, in-house engineering/production in Hausleiten, integrated BMS, CAN/SMBus/UART, matched charger, UN 38.3 / IEC 62619 / CE documentation and single-unit prototype capability | Potential custom-pack engineering lead if a small, light, low-voltage pack can be evidenced. Public claims are not independently verified. | Exact cell manufacturer/COO, pack mass/envelope, current/thermal limits, BMS schematics/firmware safety, charger, certificates and test scope, ownership and sub-tier provenance HOLD. |
| Altertek (UK) custom LFP | Company states UK design/manufacturing, custom 12.8/25.6/51.2 V packs, 50 Ah minimum listed low-voltage range, IP65/IP67 and CAN/RS485/Bluetooth BMS options | Publicly listed 50 Ah minimum appears high-capacity for this compact robot; no current pack mass/envelope is provided. | Exact pack configuration, mass, cell COO, site, certification evidence, ownership and sub-tier provenance HOLD. Not selected. |

## 3. Distance-sensor candidate

| Candidate | Publicly stated data | Preliminary screen | Missing evidence / disposition |
|---|---|---|---|
| Terabee TB-IND-TOF-1-RS485 | 24 V; 0.5–12.5 m; 94 × 56 × 31 mm; 99 g; IP65; RS485 Modbus; 11 ms distance-measurement access; ±4 cm in first 4 m; 0–24 V NO/NC output | Useful optional industrial distance/presence sensor lead. The stated ±4 cm near-range accuracy is not enough to claim safety-rated obstacle protection or precise close-range collision avoidance. | Exact current revision/lifecycle, manufacturing COO/site, ownership/sub-tier provenance, optical performance on target surfaces, sunlight limitations and system-level coverage HOLD. It must not replace an independently validated safety system or certified alarm. |

## 4. Additional environmental and presence-sensor candidates

| Candidate | Publicly stated data | Preliminary screen | Missing evidence / disposition |
|---|---|---|---|
| Sensirion SHT41-AD1F humidity/temperature sensor | Manufacturer product page lists typical RH accuracy 1.8% RH, temperature accuracy 0.2°C, response times 4 s RH / 2 s temperature, 1.08–3.6 V supply, I²C, average supply current 0.4 µA and 1.5 × 1.5 × 0.69 mm package; filter-membrane variant. | **Compact ambient temperature/humidity sensing lead.** Bare board-level sensor, not a complete module; PCB layout, protection, filter exposure, thermal placement and enclosure airflow must be designed and verified. | Exact ordering suffix/revision and datasheet hash, assembly/PCB compatibility, actual COO/site, legal ownership/control and sub-tier provenance HOLD. Swiss company identity or product branding is not proof of manufacturing COO. Not selected. |
| OMRON D6T-44L-06 MEMS thermopile array | Manufacturer datasheet lists a 4 × 4 (16-element) array, 4.5–5.5 V supply, 5 mA typical current, 44.2° × 45.7° viewing angle, I²C output, object-temperature detection range 5–50°C and ambient-temperature detection range 5–45°C. Manufacturer describes the D6T family as able to detect stationary presence using non-contact thermal radiation. | **Camera-independent presence / surface-temperature indication lead.** A low-resolution thermopile array is not an image camera and does not perform face recognition. Field-of-view, target distance, room airflow, occlusion and thermal-background effects require system validation; not a safety sensor. | Board/connector/harness integration, exact package drawing and current revision, thermal coverage and false-positive/negative validation, actual COO/site, ownership/control and sub-tier provenance HOLD. Japanese manufacturer identity is not proof of product COO. Not selected. |

Both candidates remain public-source technical leads only. Do not place either in the approved BOM or claim Non-China clearance until actual manufacturing site, COO, ownership/control and upstream provenance are evidenced.

## 5. Evidence sources (manufacturer/product pages)
- FAULHABER configured 3216.R0095 drive system: https://eshop.faulhaber.com/en/combination/3774688f6dc450547faf3b87bda4c4eb
- Dunkermotoren BG 45 catalog: https://www.dunkermotoren.de/-/media/project/oneweb/oneweb/dunkermotoren/downloads/pdf/downloads/catalogues/de-and-en/dunkermotoren_product_catalog.pdf
- NMB Technologies / MinebeaMitsumi BLDC wheel hub: https://nmbtc.com/product-category/bldc-wheel-hub-motor/
- ACTRONIC-SOLUTIONS / PMW Dynamics in-wheel motors: https://actronic-solutions.de/in-wheel-motors.html
- IntelliGienic 128 mm integrated BLDC wheel: https://www.intelligienic.com/product-page/128mm-integrated-bldc-drive-wheel-agv-amr
- Trumman MGW160 motor wheel: https://www.trumman.com.tw/en/2017products/jp-MGW160.html
- SDP/SI NR3-AGV060B01 kit: https://sdp-si.com/products/Motors-Gearheads-and-Motion-Control/AGV060B01-AGV-Geared-Kits-60mm.php
- Murata FORTELION 24 V battery module: https://www.murata.com/en-global/products/batteries/stbm
- PowerTech Systems current 12V-7.5Ah product page: https://www.powertechsystems.eu/products/12v-lithium-battery-pack-powerbrick/7-5ah-12v-lithium-ion-battery-pack-powerbrick/
- PowerTech Systems current linked 12V-7.5Ah datasheet: https://www.powertechsystems.eu/wp-content/uploads/specs/PowerBrick_PRO%2B_12V_7.5Ah_Lithium-Ion_battery.pdf
- PowerTech Systems legacy 2017 12V-7.5Ah datasheet (conflicting; treat as superseded pending confirmation): https://www.powertechsystems.eu/wp-content/uploads/sites/5/2017/11/PowerBrick_7.5Ah_EN.pdf
- PowerTech Systems 24V-32Ah: https://www.powertechsystems.eu/products/24v-lithium-battery-pack-powerbrick/32ah-24v-lithium-ion-battery-pack-819wh-powerbrick-lithium/
- PowerTech Systems: https://www.powertechsystems.eu/
- Hellpower Energy custom battery packs: https://www.hellpower.at/en/solutions/custom-battery-pack-manufacturer-europe
- Altertek LFP packs: https://www.bmfenergy.com/lithium-iron-phosphate-battery-packs/
- Terabee IND-TOF-1 datasheet: https://www.terabee.com/wp-content/uploads/2019/06/IND-TOF-1_specification-sheet.pdf
- Sensirion SHT41-AD1F manufacturer specification: https://sensirion.com/products/catalog/SHT41-AD1F
- OMRON D6T MEMS thermal sensor manufacturer datasheet (D6T-44L-06 specifications and CAD): https://components.omron.com/us-en/datasheet_pdf/A274-E1-07.pdf

## 6. Decision
No new candidate is promoted to the BOM. The strongest additional public leads are PowerTech Systems for a small LFP pack (current page/current datasheet versus legacy 2017 datasheet discrepancy recorded), FAULHABER 3216.R0095 for a compact configured motor/gearhead, Hellpower for custom battery engineering, NMB/MinebeaMitsumi and PMW Dynamics for wheel-drive architecture screening, and Terabee for optional distance sensing. Murata LIPY041WWPCSY6 and the Trumman/SDP wheel kits are rejected against the current mass or geometry targets. IntelliGienic remains HOLD due wheel-size mismatch. Every remaining lead is HOLD pending exact technical and Non-China evidence.

This is public-source research only. No factory/supplier/lab contact, RFQ, purchase, sample order, prototype, charging, energisation, powered motion or EVT is authorised during Phase 1.


## 6. Follow-up screening: Dexmart AWJ and ElectroCraft MPW52 (public sources only)

This section reconciles the previously screened integrated wheel-drive leads with currently accessible manufacturer/product sources. It does not constitute a supplier enquiry; Phase 1 remains no-contact.

### 6.1 Dexmart AWJ Series — HOLD, strongest Taiwan-origin lead but not an exact orderable part

The COMPUTEX TAIPEI 2026 product listing identifies the product model only as **AWJ Series** and states: 48 VDC, 200 W, 134 mm wheel diameter (customizable), 95 mm module length, 100 kg maximum single-wheel payload, 1.0 m/s maximum vehicle speed, dual encoder, optional electromagnetic brake, and EtherCAT/CANopen/Modbus. The listing describes an integrated motor, gearbox, encoder, brake, wheel and motor driver and says Made in Taiwan. Dexmart's own website also uses a Made in Taiwan statement and describes the company as a Taiwan motion-control designer/manufacturer.

**Not established:** exact orderable MPN/configuration; actual factory/site for the AWJ configuration; wheel-inclusive module mass; controlled dimensioned drawing; native CAD/STEP; rated/peak output torque and speed curve; continuous/peak current and thermal duty; brake and encoder exact variants; shaft/hub and mounting interface; legal ownership/control; and critical sub-tier/material provenance. The public AWJ page says 134 mm wheel diameter is customizable, but no approved 80 mm custom configuration or its performance is evidenced. Do not assume the 134 mm module fits the current 80 mm R04 reference-wheel geometry.

**Disposition: HOLD — first no-contact public-research lead for a possible 48 V architecture, not selected and not Non-China-cleared.** “Made in Taiwan” is a useful origin claim but does not establish exact MPN, exact manufacturing site, ownership/control or upstream provenance.

Sources: https://www.computextaipei.com.tw/en/product/CBA4659B8C39B7F7FDF1E460B5B5CAE42F29A496040D2911/info.html ; https://www.dexmart.com.tw/about ; https://www.dexmart.com.tw/ .

### 6.2 ElectroCraft MPW52 — exact configured orderable variants found; HOLD / reject for current four-drive mass budget

The manufacturer MPW52 page identifies a 150 mm standard wheel, 9:1 gear ratio, 24 V and 48 V variants, optional encoder and electromagnetic brake, 20,000-hour stated service life, and published torque/current/speed data. The manufacturer rapid-delivery listing exposes configured orderable examples including **MPW52-600V24-0000-S009** (24 V, 9:1, 150 mm wheel, 2048-line differential commutating optical encoder, no brake), **MPW52-600V24-1000-S009** (24 V, encoder and brake), and corresponding 48 V variants. The product page lists the 600-stack motor+gearbox at 1.41 kg **without wheel**; the 300-stack is listed at 1.25 kg without wheel. Wheel-inclusive mass is not published in the reviewed page.

For the 600-stack variants, the catalog lists up to 12.4 Nm peak torque, 6.1 Nm continuous stall torque, 4.5 Nm continuous torque at rated speed, and 300 rpm continuous rated wheel speed for the 48 V version / 278 rpm for 24 V. The rapid-delivery text separately describes 12 Nm peak and 4 Nm continuous at 330 rpm for a 600-stack configured part. Treat this difference in published continuous torque/speed descriptions as a configuration/document discrepancy to resolve against the exact manufacturer drawing and revision; do not mix values as if they were one guaranteed operating point. The 24 V 600-stack current table lists 11.4 Arms continuous-stall and 26.5 Arms peak; this has major consequences for battery, driver, fuse, connector and harness sizing.

**Mass screen:** four 600-stack motor+gearbox units alone total approximately **5.64 kg before wheels, brakes, cabling, mounts, chassis, battery, compute or sensors**. This exceeds the 4–6 kg complete-robot target before the rest of the robot is included. Therefore the 600-stack MPW52 is **REJECT for the current four-drive AI HOME mass budget**; retain only as a two-drive or formally revised architecture comparison, not as a selected part. The 300-stack is lighter at 1.25 kg without wheel, but the exact configured orderable MPN, wheel-inclusive mass, torque margin and exact non-China production route remain unverified; it is not approved.

ElectroCraft publicly lists manufacturing facilities in the United States, Taiwan and China, and its Zhuhai site is explicitly a motor/gearbox manufacturing facility. The product page does not tie any MPW52 MPN to one specific factory. Consequently the brand's US headquarters or Taiwan facility cannot be used to infer MPW52 COO. Exact MPN-to-site-to-COO-to-sub-tier evidence is mandatory; until then **ZCOR-6 HOLD** applies.

Sources: https://electrocraft.com/products/wheel-drives/mpw52/ ; https://electrocraft.com/company/locations/ ; https://electrocraft.com/company/usa/ ; https://electrocraft.com/company/taiwan/ ; https://electrocraft.com/company/china/ ; https://electrocraft.com/products/gearmotors/MPW52/ .

### 6.3 Comparative disposition

| Candidate | Exact MPN status | Mass / geometry screen | Non-China evidence | Current disposition |
|---|---|---|---|---|
| Dexmart AWJ | Family name only; exact orderable MPN not public | 134 mm standard wheel; 95 mm length; mass not published; 80 mm reference-wheel fit unproven | “Made in Taiwan” claim only; exact site, ownership/control and sub-tier not verified | HOLD; first public-research lead, not selected |
| ElectroCraft MPW52-600V24-0000-S009 / -1000-S009 | Exact configured orderable examples publicly listed | 1.41 kg motor+gearbox without wheel; four units ≈5.64 kg before wheels and all other subsystems; 150 mm wheel | US/Taiwan/China manufacturing network; exact MPN site/COO/sub-tier not tied down | REJECT for current four-drive 4–6 kg mass budget; HOLD for any alternate layout/provenance |
| ElectroCraft MPW52-300V24 | Family model specified; exact suffix/configuration not confirmed in reviewed source | 1.25 kg motor+gearbox without wheel; wheel-inclusive mass absent | Same unresolved multi-country manufacturing network | HOLD; technical comparison only |

No supplier contact, email, inquiry, sample request, RFQ, CAD request or purchase has been made. No candidate is approved or added to the physical BOM. This public research does not close G05 or G07 and does not authorise a drive architecture decision.


## 6.4 Additional official manufacturing-footprint screen — 31 December 2026

This section records company-level manufacturing-footprint evidence discovered in official manufacturer sources. It is **not** product-level COO evidence. A company having a non-China headquarters, a non-China production site, or a global quality system does not prove where a particular MPN or subcomponent was made.

| Candidate | Official public footprint evidence | ZCOR-6 consequence |
|---|---|---|
| FAULHABER 3216.R0095 | FAULHABER identifies development/production locations in Germany, Switzerland, USA, Romania and Hungary, and separately lists FAULHABER Drive System Technology (Taicang) Co., Ltd. in China. The Schönaich site is a documented production location; the Hungary and Romania sites also describe production activities. | **HOLD.** This establishes a multi-country group footprint that includes China. It does not establish the factory or COO of configured part 3216.R0095, nor the origin of its motor, gearhead, encoder, brake or sub-tier parts. Do not treat German headquarters or a European sales channel as product COO. Exact MPN-to-site and upstream provenance remain mandatory. |
| PowerTech Systems PowerBrick 12V-7.5Ah Pro | PowerTech Systems states it is a French company and that most manufacturing takes place in France; it also describes an extensive supplier network. | **HOLD.** A majority-France manufacturing statement is not a product-specific declaration and does not identify the cell maker, cell COO, BMS origin, sub-tier materials or the actual assembly site for this exact pack revision. |
| Sensirion SHT41-AD1F | Sensirion's official 2024 sustainability report states that sensor wafers are processed in Stäfa and that higher-value modules are further processed in facilities in Hungary, China, South Korea and Switzerland. Sensirion's official careers page identifies Shanghai as one of its global manufacturing centres. | **HOLD; China-manufactured variants are excluded.** The public sources prove a China manufacturing footprint within the group but do not identify the production route for SHT41-AD1F. Do not assume Switzerland or Hungary COO from the corporate headquarters or sensor design origin. Require exact lot/product manufacturing site and wafer/package/sub-tier provenance. |
| OMRON D6T-44L-06 | OMRON's 2012 D6T release names OMRON Switch & Devices Corporation as the production plant. OMRON's 2023 official production-site table identifies its Kurayoshi, Tottori site as producing sensors and modules. OMRON also discloses other overseas manufacturing entities, including an electronic-components operation in Shenzhen. | **HOLD pending exact product-route confirmation.** Japanese production capability is documented, but the reviewed sources do not explicitly tie current D6T-44L-06 lots to the Kurayoshi site or identify all MEMS/ASIC/sub-tier origins. A group-wide footprint cannot be used to infer the MPN's COO. |

### Official sources reviewed

- FAULHABER company profile and manufacturing locations: https://www.faulhaber.com/en/about-us/company/company-profile/ ; https://www.faulhaber.com/en/about-us/locations/ ; https://www.faulhaber.com/en/about-us/locations/dr-fritz-faulhaber-gmbh-co-kg-de/ ; https://www.faulhaber.com/en/about-us/locations/faulhaber-motors-hungaria-kft-hu/ ; https://www.faulhaber.com/en/motion/faulhaber-motors-romania-srl-extends-production-location/
- PowerTech Systems company and manufacturing statement: https://www.powertechsystems.eu/about-us/
- Sensirion official manufacturing footprint: https://sensirion.com/career/locations/china ; https://sensirion.com/media/media/file/911D6C8A/67FFA6AE/Sustainability_Report_2024.pdf
- OMRON D6T production-plant statement and production footprint: https://www.omron.com/global/en/news/2012/06/e0627.html ; https://www.omron.com/global/en/news/2023/05/c0511.html ; https://www.omron.com/global/en/assets/file/ir/irlib/annual_securities_report_2023e.pdf

**Disposition:** no change to candidate approval status and no BOM additions. These findings narrow the evidence gap but do not close G05 or G07. No supplier has been contacted; no inquiry, quote, sample request, RFQ, CAD request or purchase has been made.


## 6.5 Primary-source recheck — 1 January 2027

A second public-source pass checked whether the current candidate evidence is strong enough to promote any item into the BOM. It is not. The following details are added to prevent family-level or company-level claims from being mistaken for exact product qualification.

### Sensirion SHT41-AD1F — exact product page reconfirmed; ZCOR-6 remains HOLD

The current manufacturer catalog page for SHT41-AD1F identifies a filtered sensor variant and lists typical RH accuracy 1.8 %RH (maximum 2.5 %RH), typical temperature accuracy 0.2 °C, RH response time 4 s, temperature response time 2 s, 1.08–3.6 V supply, I²C, 0.4 µA average supply current and 1.5 × 1.5 × 0.69 mm package. The page exposes the variant SHT41-AD1F-R2 and links the SHT4x datasheet dated April 2025. These are useful exact product-family inputs for a future PCB footprint and signal/power design, but they do not establish the production site of an individual lot, wafer/package sub-tier origin, assembly route, or beneficial ownership/control for the supplied part. Sensirion's documented China manufacturing footprint therefore keeps this candidate on HOLD pending product/lot-specific origin evidence. Do not use it in a released BOM.

### OMRON D6T-44L-06 — stronger Japan production-site lead, still not product-lot COO

OMRON's current D6T catalog/datasheet A274-E1-07 includes the D6T-44L-06 mechanical drawing and connector pinout. The manufacturer product announcement identifies the D6T-44L-06 as a 4 × 4 array, dimensions 18 × 14 × 8.8 mm, I²C output and target temperature detection range 5–50 °C with stated output accuracy within ±1.5 °C; the same announcement names OMRON Switch & Devices Corporation as production plant. OMRON's corporate 2010 announcement identifies the switch-and-devices operation and its Okayama location; OMRON's 2023 domestic production-site table identifies the Kurayoshi, Tottori site as producing sensors and modules. These are mutually supportive company/site leads, but the public material reviewed still does not unambiguously bind a current D6T-44L-06 orderable lot to that exact Japanese manufacturing site or disclose all MEMS/ASIC/sub-tier origins. The model remains HOLD under ZCOR-6 until exact lot/site and upstream evidence exist.

### Dexmart AWJ — source-quality qualification

The accessible AWJ Series technical listing is on the COMPUTEX exhibition directory, not a controlled manufacturer-issued datasheet. It states 48 VDC, 200 W, 134 mm wheel diameter (customizable), 95 mm module length, up to 100 kg single-wheel payload, 1.0 m/s maximum vehicle speed, dual encoder, optional electromagnetic brake and EtherCAT/CANopen/Modbus. It also claims Made in Taiwan. This is a discovery lead only. No controlled MPN, wheel-inclusive mass, dimensioned drawing, rated torque/speed curve, continuous/peak current, thermal duty, brake MPN, native CAD or official product revision was found in the reviewed public source set. The 134 mm standard wheel also does not match the current 80 mm reference geometry. Keep HOLD; do not substitute or redesign around it.

### PowerTech Systems PowerBrick 12V-7.5Ah Pro — current source pair consistent, cell provenance unresolved

The manufacturer's current product page and linked current PDF both report 12.8 V, 7.5 Ah, 96 Wh, 0.92 kg, 151 × 65 × 92 mm, 15 A continuous discharge, 20 A for less than 30 s, 105 A ±10 A for up to 100 ms, built-in BMS and IP65. The current PDF identifies the pack label as PowerBrick 12-7.5-Pro and shows Faston 6.35 mm terminals. These are stronger configuration and envelope inputs than the legacy 2017 PDF, which remains recorded as conflicting historical evidence. No cell manufacturer, cell MPN/COO, BMS component provenance, actual pack assembly site for this exact revision, charger pairing, series-system fault coordination or sub-tier origin has been verified. HOLD; no charging or procurement.

### FAULHABER 3216.R0095 and ElectroCraft MPW52 — configured-product data not enough for ZCOR-6

The FAULHABER eShop currently exposes the configured part number 3216.R0095 and lists a 55.5 mm configured length, 32 mm diameter and 136 g mass. This improves the mechanical mass/envelope evidence but does not resolve the group's disclosed China production footprint or exact MPN-to-site route. ElectroCraft's MPW52 product page and datasheet provide useful family/configuration torque, speed and current data, but the manufacturer discloses manufacturing sites in the USA, Taiwan and China without tying the exact MPW52 MPN to a single site. Both remain HOLD (and the four-unit MPW52-600 mass screen remains REJECT for the current 4–6 kg complete-robot target).

### Source-quality and decision register

| Candidate | New source-quality result | Technical use permitted now | ZCOR-6 / BOM decision |
|---|---|---|---|
| SHT41-AD1F / SHT41-AD1F-R2 | Exact current product catalog page and linked SHT4x datasheet found | Preliminary footprint and sensor-interface design input only | HOLD; not approved |
| D6T-44L-06 | Current official catalog drawing plus OMRON product and production-site announcements found | Preliminary envelope, connector and sensor-coverage study only | HOLD pending exact lot/site/sub-tier evidence |
| Dexmart AWJ | Exhibition-directory listing only; no controlled manufacturer datasheet found | Discovery lead only; do not freeze CAD or electrical inputs | HOLD; not approved |
| PowerBrick 12V-7.5Ah Pro | Current manufacturer page and linked PDF agree; legacy 2017 conflict retained | Preliminary mass/envelope and current-limit screening only | HOLD; not approved |
| FAULHABER 3216.R0095 | Exact configured manufacturer product page found | Preliminary mass/envelope/gear ratio study only | HOLD; not approved |
| ElectroCraft MPW52 | Manufacturer product page and family datasheet available; group has China sites | Preliminary torque/current/mass exclusion analysis only | HOLD for origin; 600-stack four-drive layout rejected |

**Official/public sources checked in this pass**
- Sensirion SHT41-AD1F product page: https://sensirion.com/products/catalog/SHT41-AD1F
- Sensirion SHT4x datasheet (April 2025): https://sensirion.com/media/documents/33FD6951/662A593A/HT_DS_Datasheet_SHT4x.pdf
- OMRON D6T catalog/datasheet A274-E1-07: https://components.omron.com/us-en/datasheet_pdf/A274-E1-07.pdf
- OMRON D6T-44L-06 product announcement: https://www.omron.com/media/press/2012/06/e0627.html
- OMRON Switch & Devices establishment/site announcement: https://www.omron.com/media/press/2010/03/e0331.html
- OMRON 2023 domestic production-site table: https://www.omron.com/global/en/news/2023/05/c0511.html
- COMPUTEX AWJ Series listing (exhibition directory, not manufacturer datasheet): https://www.computextaipei.com.tw/en/product/CBA4659B8C39B7F7FDF1E460B5B5CAE42F29A496040D2911/info.html
- PowerBrick current product page: https://www.powertechsystems.eu/products/12v-lithium-battery-pack-powerbrick/7-5ah-12v-lithium-ion-battery-pack-powerbrick/
- PowerBrick current linked datasheet: https://www.powertechsystems.eu/wp-content/uploads/specs/PowerBrick_PRO%2B_12V_7.5Ah_Lithium-Ion_battery.pdf
- FAULHABER configured part page: https://eshop.faulhaber.com/en/combination/3774688f6dc450547faf3b87bda4c4eb
- ElectroCraft MPW52 product page: https://electrocraft.com/products/gearmotors/MPW52/
- ElectroCraft MPW52 datasheet: https://electrocraft.com/files/downloads/Datasheets/gearmotors/MPW52-DataSheet-US.pdf

**Disposition:** no candidate promoted; no BOM/instance register change; G05/G07/G08 remain open. This pass adds documentary specificity, not engineering approval. No supplier contact, quote, sample, purchase, assembly, charging, energisation, powered movement or EVT occurred.
