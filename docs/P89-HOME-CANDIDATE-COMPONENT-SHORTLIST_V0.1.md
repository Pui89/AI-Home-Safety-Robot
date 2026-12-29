# AI HOME — Candidate Component Shortlist V0.1

**Research only. No component is selected, approved or authorized for procurement.**

## Drive system — maxon candidate
- DCX 16 S configurable 6 V family: published 12,700 rpm no-load, 9,400 rpm nominal, 5.45 mNm nominal/continuous torque, 1.28 A nominal current, 4.79 A stall current, 26 g.
- GPX 16: 3-stage standard maximum continuous gearbox torque 0.35 N·m; maximum efficiency 75%; available ratios include 150:1 and 186:1.
- 38 mm provisional wheel radius implies 75.4 rpm at 0.30 m/s. A 150:1 ratio is a possible speed-range investigation only. Exact combination, loaded operating point, thermal duty, radial load, life, brake, encoder, mounting and COO remain unverified.

## Navigation LiDAR
| Parameter | Hokuyo UST-10LX | SICK TiM571-9950101S01 |
|---|---:|---:|
| Supply | 10–30 VDC | 9–28 VDC |
| Published power/current | ≤150 mA; startup 450 mA | Typical 4 W |
| Field | 270° | 270° |
| Update | 25 ms | 15 Hz |
| Size | 50×50×70 mm | 60×60×86 mm |
| Mass | 130 g | 250 g |

Both are navigation candidates only. Neither is accepted as a safety-rated protective scanner. Separate cliff/low-object coverage, bumper, edge detection and fault diagnostics are required.

### Motor data correction
The maxon family catalogue reviewed in Run 05 gives the 6 V DCX16S variant as 0.65 A nominal current and 1.48 A stall current (5.36 mNm nominal torque, 12.6 mNm stall torque). Earlier figures of 1.28 A / 4.79 A are withdrawn pending exact configured order code. No configured MPN is selected.

### Battery/BMS/charger evidence
- Molicel INR-21700-P45B official product page: 3.6 V nominal, 4.5 Ah typical, 45 A discharge, Ø21.6 × 70.2 mm max, 69 g max. Cell only; official datasheet download requires contact details.
- BesTech HCX-D685/CW1233ALJS BMS datasheet lists a Shenzhen factory address: **REJECTED** under PUI89's no-China supply-chain rule.
- HP0180WL1-12V/8A charger datasheet is hosted by a distributor, not accompanied by manufacturer-issued factory/origin declarations. **HOLD**; do not assume compatibility.

## Application compute
Raspberry Pi Compute Module 5 is a candidate application computer, not a safety controller. SKU, RAM/storage, carrier board, cooling, radio variant, power and software support remain TBD. E-stop and protective-stop functions must not depend on Linux, ROS, network or cloud.

## Battery cell
Molicel INR-21700-P45B publishes 3.6 V nominal, 4.5 Ah typical, 45 A max discharge and 69 g max. This is a cell only. No S/P pack configuration, BMS, fuse or charger is selected.

## Supply-chain rule
Brand headquarters or a public datasheet does not prove delivered-unit COO. Every BOM line requires signed exact-MPN, factory-site, COO, material/sub-tier, critical equipment/input, ownership/beneficial-control, JV/strategic-partner and authorized-distribution evidence. Until reviewed, **HOLD — ORIGIN NOT CLEARED**.

Official links:
- https://www.hokuyo-aut.jp/search/single.php?serial=167
- https://www.sick.com/media/pdf/9/49/849/dataSheet_TiM571-9950101S01_1079742_en.pdf
- https://www.maxongroup.com/medias/sys_master/root/8882577244190/EN-21-341.pdf
- https://www.maxongroup.com/maxon/view/product/motor/dcmotor/DCX/DCX16/DCX16S01GBSL512?download=show
- https://pip-assets.raspberrypi.com/categories/944-raspberry-pi-compute-module-5/documents/RP-008180-DS-7-cm5-datasheet.pdf?disposition=inline
- https://www.molicel.com/product/inr-21700-p45b/


## Additional official evidence references
- FreeCAD official download: https://www.freecad.org/download/
- SICK TiM571 official datasheet: https://www.sick.com/media/pdf/9/49/849/dataSheet_TiM571-9950101S01_1079742_en.pdf
- maxon DCX 16 S family catalogue: https://www.maxongroup.us/medias/sys_master/root/9394601394206/Cataloge-Page-EN-105.pdf
- BesTech 3S BMS datasheet (rejected due China factory): https://bestechpower.com/wp-content/uploads/2025/04/Same-port-D685-3S-Li-ion-BesTech-Power-datasheet.pdf
- HP0180WL1 charger datasheet (origin unverified): https://www.master-instruments.com.au/file/67122/1/Enecharger-HP0180WL1%20%283S8A%29.pdf


## Motor ratio screening — disposition remains HOLD
Using 6 V DCX16S family nominal catalogue data (5.36 mNm, 3760 rpm) and an assumed 75% gearbox efficiency:
- 50:1 yields approximately 0.201 N·m and 75.2 rpm; at a 38 mm wheel, approximately 0.299 m/s. The illustrative 2-drive-wheel target is approximately 0.202 N·m per wheel after the stated design factor/efficiency assumptions. This is effectively zero margin and is not an acceptable frozen selection.
- 62:1 yields approximately 0.249 N·m and 60.6 rpm; approximately 0.241 m/s with a 38 mm wheel, below the proposed 0.30 m/s maximum.
- Exact GPX16 ratio availability, efficiency map, motor thermal curve, radial load, life and exact configured MPN remain unverified. No motor/gearbox selection is approved.

## Safety architecture
See `docs/P89-HOME-HARDWARE-SAFETY-ARCHITECTURE_V0.1.md` for the proposed hardwired E-stop/drive-inhibit and camera shutter power/data isolation concept. It is not a released schematic or a substitute for qualified electrical safety review.
