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
