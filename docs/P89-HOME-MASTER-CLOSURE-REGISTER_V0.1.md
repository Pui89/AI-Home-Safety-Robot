# AI HOME — Master Closure Register V0.1

**ID:** P89-HOME-MCR-001  
**Date:** 29 December 2026  
**Branch:** `gpt/ai-home-first-prototype-factory-pack-20261229`  
**Authority:** GPT engineering working document; not Founder-approved and not a manufacturing release.

## Closure rules
- **PASS-LIMITED** = only the stated software/geometry scope passed.
- **GPT-CLOSED** = GPT created the definition/evidence package; it does not imply physical validation.
- **HOLD** = owner decision, vendor evidence, qualified review or physical measurement remains outstanding.
- **NOT RUN** = physical test has not occurred.
- Never infer an MPN, material grade, COO, manufacturing site, ownership, test result or certification.
- This is the single index for the eight closure workstreams. Extend the existing package; do not restart or duplicate the release pack.

## Eight-workstream register

| ID | Workstream | GPT deliverable / evidence | Current status | Remaining closure evidence |
|---|---|---|---|---|
| MCR-01 | CAD master, assembly and drawings | Parametric CadQuery packaging model; 14-solid STEP; envelope STEP; mechanical interface register | **PASS-LIMITED** | Native FreeCAD FCStd, vendor part CAD, clash/clearance review, mass/CoG, tolerance stack and production drawings. FreeCAD unavailable in current runtime. |
| MCR-02 | BOM and CAD-to-BOM | Candidate BOM with item IDs, published data, source links and explicit origin HOLD | **GPT-CLOSED / RELEASE HOLD** | Actual MPNs, quantities, approved materials/alternates, lifecycle, supplier/site, COO and ownership evidence. |
| MCR-03 | Mechanical calculations | Input-validated calculator; 486-case sensitivity sweep; regression tests; 2-drive vs 4-drive trade study | **PASS-LIMITED** | Measured mass, wheel radius/friction, load distribution, CoG, turning scrub, duty/thermal map and stopping architecture. |
| MCR-04 | Motor/gearbox/wheel/brake | maxon DCX16S + GPX16 candidate investigation and screening | **CANDIDATE ONLY / HOLD** | Exact configured order code, operating curve, torque/life/radial load, encoder, brake, mounting drawing and origin. |
| MCR-05 | Electrical/battery/protection | Load schedule, architecture, sizing equations and candidate cell research | **GPT DEFINITION COMPLETE / HOLD** | Exact loads, pack topology, BMS, fuse, disconnect, charger, DC/DC, wire/connector ratings, fault current and thermal review. No energisation approval. |
| MCR-06 | Sensors/compute/radio | Hokuyo UST-10LX and SICK TiM571 comparison; Raspberry Pi CM5 application-compute candidate | **CANDIDATE ONLY / HOLD** | Exact SKU/carrier, safety-rated protective sensing, cliff/low-object coverage, bumper/ToF/IMU/encoder MPNs, antenna/radio and offline diagnostics. |
| MCR-07 | Non-China traceability | Per-line origin/ownership evidence fields and HOLD disposition | **HOLD — NO ORIGIN CLEARANCE** | Signed delivered-unit COO, actual factory, materials/sub-tier/equipment inputs, beneficial ownership/control, JV/strategic-partner and distribution-chain evidence. |
| MCR-08 | Privacy/E-stop/physical safety | Shutter/capture-inhibit and E-stop requirements; physical test protocol | **GPT PROTOCOL COMPLETE / NOT RUN** | Camera decision, actual hardware, calibrated test rig, physical robot, raw logs, witnessed E-stop/stopping/stability/mobility/recovery tests. |

## CAD and software verification
- CadQuery 2.8.0 generated a multi-solid STEP packaging concept.
- STEP re-import: **14 solids; all report valid B-rep**.
- Packaging bounds: **270 × 286 × 304 mm** (X × Y × Z).
- Outer-envelope bounds: **270 × 320 × 304 mm**, floor datum Zmin=0.
- Model parts are simplified keep-out blocks, not purchased components. Upper shell is a volume envelope; intentional packaging overlaps remain. No clash-free assembly, FEA, mass/CoG result or manufacturing drawing is claimed.
- Sensitivity sweep: **486 cases**, varying mass 4/6/10 kg, wheel radius 35/38/50 mm, driven wheels 2/4, grade 0/5/10%, assumed Crr 0.01/0.02/0.04 and assumed efficiency 0.65/0.80/0.90.
- Unit tests: **9/9 PASS, 0 FAIL, 0 ERROR**. Tests cover calculation regression, invalid inputs, ideal stopping arithmetic, STEP import/solid validity and envelope bounds.
- Tests are software/geometry checks only; they do not validate real motor, battery, E-stop, privacy, braking, stability, mobility or safety.

## Screening reference case — not a motor selection
6 kg; 50 mm wheel radius; 2 driven wheels; 0.30 m/s; 0.20 m/s²; 5% grade; assumed Crr 0.02; assumed drivetrain efficiency 0.80; factor 1.50:
- tractive force 5.3188 N;
- total wheel torque 0.26594 N·m;
- design output torque per driven wheel 0.24932 N·m;
- wheel speed 57.30 rpm;
- ideal aggregate electrical input estimate 2.992 W.
The estimate omits turning scrub, caster loss, stall/transient, thermal limits, battery sag, braking and other real effects.

## Candidate research only
- Hokuyo UST-10LX: 10–30 VDC, ≤150 mA operating, 450 mA startup, 50×50×70 mm, 130 g, 270°, 25 ms. Navigation candidate only; not a safety-rated protective scanner.
- SICK TiM571-9950101S01: 9–28 VDC, typical 4 W, 60×60×86 mm, 250 g, 270°, 15 Hz. Comparator only; not accepted as protective safety device.
- maxon DCX16S candidate: 6 V configuration, 5.45 mNm nominal/continuous torque, 1.28 A nominal, 4.79 A stall. GPX16 3-stage standard: 0.35 N·m max continuous torque, max efficiency 75%; ratios include 150:1 and 186:1. Exact combination not configured or approved.
- Raspberry Pi CM5: 40×55 mm module; carrier, SKU, RAM/storage, cooling and power remain TBD.
- Molicel INR-21700-P45B: 3.6 V nominal, 4.5 Ah typical, 45 A max discharge, 69 g max. Cell only, not a pack.

Official references:
- https://www.hokuyo-aut.jp/search/single.php?serial=167
- https://www.sick.com/media/pdf/9/49/849/dataSheet_TiM571-9950101S01_1079742_en.pdf
- https://www.maxongroup.com/medias/sys_master/root/8882577244190/EN-21-341.pdf
- https://www.maxongroup.com/maxon/view/product/motor/dcmotor/DCX/DCX16/DCX16S01GBSL512?download=show
- https://pip-assets.raspberrypi.com/categories/944-raspberry-pi-compute-module-5/documents/RP-008180-DS-7-cm5-datasheet.pdf?disposition=inline
- https://www.molicel.com/product/inr-21700-p45b/

## Owner decisions and release status
1. Approve/amend proposed ODD and motion limits in P89-HOME-DB-001.
2. Confirm camera fitted or omitted for EVT. If fitted, physical opaque shutter and independent hardware capture inhibit are mandatory.
3. Decide drive topology after wheel loading, turning and fault-stop evidence.
4. Set runtime only after measured load profile.
5. Separately authorize any vendor contact, RFQ, purchase or fabrication.

**NOT READY FOR MANUFACTURE. NOT APPROVED TO ENERGISE. NOT CERTIFIED.** Physical and supplier evidence gates remain HOLD.
