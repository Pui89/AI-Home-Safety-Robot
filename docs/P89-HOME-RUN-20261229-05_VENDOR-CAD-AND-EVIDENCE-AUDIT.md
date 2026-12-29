# AI HOME — Engineering Closure Run Report 05

**Date:** 29 December 2026  
**Branch:** `gpt/ai-home-first-prototype-factory-pack-20261229`  
**Disposition:** Evidence audit and dimension-proxy CAD advanced; FreeCAD and physical/supplier gates remain HOLD.

## Work performed
1. Checked official FreeCAD download page: current stable release shown as 26.3, with Windows x86_64 installer and portable options. GPT runtime has no FreeCAD executable/module; outbound DNS is unavailable. No native FCStd creation or FreeCAD execution is claimed.
2. Audited manufacturer pages/datasheets for Hokuyo UST-10LX, SICK TiM571-9950101S01, maxon DCX 16 S, Molicel INR-21700-P45B, and BMS/charger examples.
3. Built five dimension-proxy solids using published external dimensions, exported STEP, re-imported and validated all five solids.
4. Created a FreeCAD macro that will build an editable native proxy document when executed in FreeCAD 1.1.x.
5. Identified and corrected an earlier maxon 6 V current-data discrepancy: official catalogue lists 0.65 A nominal and 1.48 A stall for the 6 V column; previous 1.28 A / 4.79 A values are withdrawn pending exact configured order code.
6. Identified BesTech HCX-D685/CW1233ALJS datasheet naming a Shenzhen factory; rejected it under PUI89 no-China rule.
7. Added instrument/fixture plan for mass, CoG, stopping, grade, E-stop, shutter and thermal tests.

## CAD proxy validation
- Five solids; all valid after STEP re-import.
- Dimensions: Hokuyo 50×50×70 mm; SICK 60×60×86 mm; Molicel cell Ø21.6×70.2 mm; maxon DCX16S family simplified envelope Ø16×26.5 mm; bracket keep-out 190×70×5 mm.
- **Not vendor-supplied CAD.** No mounting detail, connectors, tolerance, cooling, FOV, exact configured part number or production geometry is implied.
- FreeCAD macro was authored but not executed because runtime absent.

## Status
- FreeCAD runtime: HOLD in GPT environment; official installer path identified.
- Vendor native CAD: HOLD (Hokuyo download requires membership; SICK CAD not obtained; maxon configured CAD not obtained).
- Manufacturer datasheets: partial; exact configured motor and pack/BMS/charger documents incomplete.
- Origin/ownership/sub-tier declarations: HOLD; no manufacturer-issued declarations.
- Hardware shutter/E-stop: architecture/protocol only; NOT BUILT.
- Stopping/stability/mobility tests: NOT RUN; instrument plan defined.
- BMS example with China factory: REJECTED.
- Charger example: HOLD; supplier/manufacturer and origin unverified.

No vendor login, supplier contact, purchase, RFQ, fabrication, energisation, physical testing, merge or certification occurred.

**NOT READY FOR MANUFACTURE. NOT APPROVED TO ENERGISE. NOT CERTIFIED.**
