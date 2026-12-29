# AI HOME — Candidate Component Shortlist V0.2
**Research only. No component is selected, approved or authorized for procurement.**

## Drive system — maxon DCX16S family screening only
The Run 05-reviewed 6 V family data are the only provisional values to use in this workpack: 5.36 mN·m nominal torque, 0.65 A nominal current, 1.48 A stall current and 3,760 rpm nominal speed. Exact configured motor order code, tolerances, thermal curve and datasheet configuration are not established.

The GPX gearbox is not yet configured or selected. Any assumed ratio or efficiency in `tools/drive_topology_screen.py` is a sensitivity input, not a claim of orderable availability. Do not reuse earlier conflicting values (1.28 A nominal / 4.79 A stall / 5.45 mN·m) as approved data.

## Drive topology comparison
Run 06 compares 2-drive and 4-drive concepts across assumed ratios. Four-drive halves the idealized torque requirement per driven motor but may increase mass, electrical demand, wiring, control complexity and turning scrub. No topology is selected. See:
- `tools/drive_topology_screen.py`
- `tests/test_drive_topology_screen.py`
- `docs/P89-HOME-RUN-20261229-06_ENGINEERING_IMPLEMENTATION.md`

## Navigation LiDAR
| Parameter | Hokuyo UST-10LX | SICK TiM571-9950101S01 |
|---|---:|---:|
| Supply | 10–30 VDC | 9–28 VDC |
| Published power/current | ≤150 mA; startup 450 mA | Typical 4 W |
| Field | 270° | 270° |
| Update | 25 ms | 15 Hz |
| Size | 50×50×70 mm | 60×60×86 mm |
| Mass | 130 g | 250 g |

Navigation candidates only; neither is accepted as a safety-rated protective scanner. Separate cliff/low-object coverage, bumper, edge detection and fault diagnostics remain required.

## Battery/BMS/charger
- Molicel INR-21700-P45B is a cell candidate only. No pack, BMS, fuse, charger or pack-level safety case is selected.
- BesTech HCX-D685/CW1233ALJS BMS example lists a Shenzhen factory and is **REJECTED** under the no-China rule.
- HP0180WL1 charger remains **HOLD**: manufacturer/site/origin and pack compatibility unverified.

## Application compute and radio
Raspberry Pi Compute Module 5 remains an application-compute candidate only. Exact SKU, carrier, radio variant, antenna, cooling, power and origin remain HOLD. Linux/ROS/network/cloud must never be relied upon for E-stop or protective stop.

## No-China evidence gate
Use `engineering/one-person-build/AI_HOME_ORIGIN_OWNERSHIP_EVIDENCE_REGISTER.csv`. Each line requires exact MPN, legal manufacturer entity, beneficial ownership/control, JV/strategic partner disclosure, actual factory, delivered-unit COO, material/sub-tier/critical equipment origin and authorized distribution evidence. Unknown = HOLD; known China-origin = REJECT.

Official references:
- https://www.hokuyo-aut.jp/search/single.php?serial=167
- https://www.sick.com/media/pdf/9/49/849/dataSheet_TiM571-9950101S01_1079742_en.pdf
- https://www.maxongroup.us/medias/sys_master/root/9394601394206/Cataloge-Page-EN-105.pdf
- https://www.molicel.com/product/inr-21700-p45b/
- https://www.freecad.org/download/

**No procurement, vendor contact, fabrication, energisation or certification is authorized by this shortlist.**


## Run 07 electrical catalogue candidates — not selected
| Function | Candidate identifier | Published screening facts | Gate |
|---|---|---|---|
| E-stop safety relay | Pilz PNOZ X2.8P 787301 | 24 VAC/DC, dual-channel input options, 3 NO safety contacts + 1 NC auxiliary | HOLD: control voltage, DC inductive output duty, contactor interface, reset/EDM, actual factory/COO and ownership unverified |
| E-stop safety relay alternative | Pilz PNOZ X2.8P 777302 | 24–240 VAC/DC, 3 NO + 1 NC | HOLD: same evidence and integration checks; wider input range not needed unless design requires it |
| 5V low-current rail only | TRACO TSR 1-2450 | 6.5–36V input, 5V/1A, non-isolated, short-circuit protection | HOLD: not sized for compute peaks or safety rail; transient/thermal and COO/ownership unverified |
| Main fuse holder only | Littelfuse 04980921GXM5 | Inline MIDI holder, 32VDC max, holder up to 200A; fuse sold separately | HOLD: holder rating is not a fuse rating; interrupt/I²t/coordination and COO/ownership unverified |

No candidate is cleared by brand nationality, catalogue or distributor stock location. Delivered-unit COO, legal manufacturer, beneficial ownership/control, actual factory, sub-tier/material/equipment origin and authorised distribution evidence remain mandatory. No DC contactor or battery/BMS/charger has been selected.

## Run 07 drive screening correction
The Run 06 reference text mixed a 38mm wheel radius with a 0.2021 N·m per-motor result that corresponds to 50mm. At 38mm, 6kg, 5% grade, Crr 0.02, 0.20m/s² and 1.5 factor, the corrected first-order per-wheel demand is 0.1516 N·m for two driven wheels and 0.0758 N·m for four. This does not approve either topology; motor thermal and actual wheel-load/traction evidence remain HOLD.
