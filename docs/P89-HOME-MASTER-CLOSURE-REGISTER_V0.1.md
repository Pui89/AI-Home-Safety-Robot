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
| MCR-01 | CAD master, assembly and drawings | Parametric CadQuery packaging model; 14-solid STEP; envelope STEP; 5-solid published-dimension proxy STEP; FreeCAD macro; interface register | **PASS-LIMITED** | Native FreeCAD FCStd not generated (runtime absent); vendor CAD, clash/clearance, mass/CoG, tolerance stack and production drawings remain HOLD. |
| MCR-02 | BOM and CAD-to-BOM | Candidate BOM with item IDs, published data, source links and explicit origin HOLD | **GPT-CLOSED / RELEASE HOLD** | Actual MPNs, quantities, approved materials/alternates, lifecycle, supplier/site, COO and ownership evidence. |
| MCR-03 | Mechanical calculations | Input-validated calculator; 486-case sensitivity sweep; regression tests; 2-drive vs 4-drive trade study | **PASS-LIMITED** | Measured mass, wheel radius/friction, load distribution, CoG, turning scrub, duty/thermal map and stopping architecture. |
| MCR-04 | Motor/gearbox/wheel/brake | maxon DCX16S family catalogue audited; 6 V column 0.65 A nominal / 1.48 A stall; proxy envelope only | **CANDIDATE ONLY / HOLD** | Exact configured order code, GPX ratio/curve, torque/life/radial load, encoder, brake, mounting CAD and origin. Prior 1.28 A / 4.79 A values withdrawn. |
| MCR-05 | Electrical/battery/protection | Load schedule and P45B cell research; one China-factory BMS example explicitly rejected | **GPT DEFINITION COMPLETE / HOLD** | Exact loads, pack topology, non-China BMS, fuse, disconnect, charger, DC/DC, wire/connector ratings, fault current and thermal review. No energisation approval. |
| MCR-06 | Sensors/compute/radio | Hokuyo UST-10LX and SICK TiM571 comparison; Raspberry Pi CM5 application-compute candidate | **CANDIDATE ONLY / HOLD** | Exact SKU/carrier, safety-rated protective sensing, cliff/low-object coverage, bumper/ToF/IMU/encoder MPNs, antenna/radio and offline diagnostics. |
| MCR-07 | Non-China traceability | Per-line origin/ownership evidence fields and HOLD disposition | **HOLD — NO ORIGIN CLEARANCE** | Signed delivered-unit COO, actual factory, materials/sub-tier/equipment inputs, beneficial ownership/control, JV/strategic-partner and distribution-chain evidence. |
| MCR-08 | Privacy/E-stop/physical safety | Shutter/capture-inhibit and E-stop requirements; physical test protocol | **GPT PROTOCOL COMPLETE / NOT RUN** | Camera decision, actual hardware, calibrated test rig, physical robot, raw logs, witnessed E-stop/stopping/stability/mobility/recovery tests. |

## Latest evidence audit (Run 05 — 29 Dec 2026)
- Added five-solid vendor-dimension proxy STEP. All five solids passed validity and STEP re-import checks. This is **not vendor CAD**.
- Added a FreeCAD macro to create an editable native dimension-proxy FCStd when run in FreeCAD 1.1.x. Macro not executed; GPT runtime lacks FreeCAD and network DNS.
- Official FreeCAD 26.3 Windows installer/portable path identified; user-side runtime installation remains required.
- Hokuyo UST-10LX official page exposes STEP/IGES download rows but requires member registration/login and has restrictive terms. Vendor CAD not downloaded.
- SICK TiM571 official datasheet confirms 60×60×86 mm, 250 g, 9–28 V, typical 4 W, 270°, 15 Hz, typical one-scan response 67 ms. Vendor CAD not obtained.
- maxon DCX16S family catalogue reviewed: 6 V variant 0.65 A nominal and 1.48 A stall; prior 1.28 A / 4.79 A values are withdrawn pending exact configured order code.
- Molicel P45B official page confirms cell dimensions and ratings; full datasheet download requires contact details. No pack design.
- BesTech HCX-D685/CW1233ALJS BMS example names Shenzhen factory and is REJECTED under the no-China rule. HP0180WL1 charger remains HOLD due unverified manufacturer/site/origin and pack compatibility.
- Physical instrument plan added. No hardware or physical test was performed.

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


## Run 05 additional engineering findings
- Motor screening: with maxon DCX16S 6 V family nominal values and 0.75 assumed gearbox efficiency, 50:1 gives about 0.201 N·m at 75.2 rpm (about 0.299 m/s with 38 mm wheel); the illustrative 2-drive-wheel target is about 0.202 N·m per wheel. This leaves effectively no margin and is not accepted. 62:1 gives about 0.249 N·m at 60.6 rpm (about 0.241 m/s), below the proposed 0.30 m/s cap. Exact gear ratio/configuration/efficiency remain unverified. 4-drive topology remains an alternative study only.
- Hardware safety architecture draft added for monitored E-stop, drive contactor, independent driver inhibit, feedback/EDM, manual reset, and camera power/data isolation if camera is fitted.
- Combined local test suite: 12/12 PASS (9 existing calculation/geometry tests + 3 proxy geometry tests). This remains software/geometry validation only.

## Run 05 file references
- `docs/P89-HOME-VENDOR-EVIDENCE-AND-FREECAD-BOOTSTRAP_V0.1.md`
- `cad/P89_AI_HOME_BUILD_DIMENSION_PROXY.FCMacro`
- `docs/P89-HOME-RUN-20261229-05_VENDOR-CAD-AND-EVIDENCE-AUDIT.md`
- `docs/P89-HOME-HARDWARE-SAFETY-ARCHITECTURE_V0.1.md`
- `tests/test_vendor_proxies.py`


## Run 06 implementation addendum — 29 Dec 2026
- Added `docs/P89-HOME-REQUIREMENTS-TRACEABILITY-MATRIX_V0.1.csv`: 18 requirements linked to design artifacts, verification methods, evidence and release gates. Physical evidence remains HOLD / NOT RUN.
- Added `tools/drive_topology_screen.py` and `tests/test_drive_topology_screen.py`: 2-drive vs 4-drive comparison over seven assumed ratios. Model is first-order only; it excludes turning scrub, wheel load distribution, motor thermal curves, battery sag, dynamic braking and lifetime.
- Added `engineering/one-person-build/AI_HOME_ORIGIN_OWNERSHIP_EVIDENCE_REGISTER.csv`: 18 component groups and required non-China COO/ownership/sub-tier evidence. Every line remains HOLD until exact delivered-unit evidence is reviewed.
- Corrected candidate shortlist to V0.2 to remove conflicting legacy DCX16S current/torque data. Use Run 05 audited family values only as provisional; exact configured MPN remains unknown.
- No factory contact, RFQ, purchase, fabrication, physical testing, energisation or certification occurred.
- Run 06 source and test files were committed to the existing GPT branch only. No merge to main.
- New test execution status: see Run 06 report and repository test results; do not infer PASS from file creation alone.

- Run 06 screening result correction: at the 6 kg / 38 mm / 5% grade / Crr 0.02 / 0.20 m/s² / 1.5 factor reference point, required per-motor torque is 0.2021 N·m (2-drive) or 0.1011 N·m (4-drive). The 50:1 family-data estimate provides 0.2010 N·m, so 2-drive margin ratio is 0.9945 and fails the point; 4-drive has greater idealized margin but remains a trade-study candidate only.
- Six Run 06 topology regression cases were executed in isolated Python validation: **6/6 PASS, 0 failures, 0 errors**. This is calculation software validation only; it does not validate the physical drivetrain or safety.


## Run 07 engineering implementation addendum — 29 Dec 2026
- Added electrical architecture and protection worksheet: power-domain separation, dual-channel NC E-stop concept, K1 contactor/EDM feedback, independent driver inhibit, conditional camera power/data isolation, protection-coordination input checklist and preliminary published load register.
- Catalogue candidates identified for research only: Pilz PNOZ X2.8P 787301 (24 VAC/DC) / 777302 (24–240 VAC/DC), TRACO TSR 1-2450 (5V/1A non-isolated), Littelfuse 04980921GXM5 inline MIDI holder (32VDC max holder). These are not selected, not procurement-approved and not cleared for no-China origin/ownership. No exact DC contactor released.
- Added drive load distribution/current-duty calculator and seven tests. **7/7 PASS** in local Python test run; arithmetic only.
- **Run 06 discrepancy correction:** Run 06 stated 38mm wheel radius but quoted 0.2021 N·m per motor for the two-drive reference case. Recalculation with the stated 38mm radius gives **0.1516 N·m**; 0.2021 N·m corresponds to 50mm radius. Do not use the Run 06 quoted torque with 38mm wheel radius. Run 07 uses the 38mm value.
- Added 14-row CAD/BOM/wiring/signal/requirements/test interface matrix. It is a traceability skeleton; exact MPN, dimensions, pinouts and evidence remain HOLD.
- Thermal analysis remains HOLD: no exact configured motor winding resistance, thermal resistance/time constants, gearbox loss map or validated duty/ambient profile. The calculator explicitly does not claim thermal pass.
- FreeCAD native assembly/drawing generation remains BLOCKED because FreeCAD runtime is unavailable in the GPT execution environment; the existing macro remains unexecuted. No FCStd or production drawing claimed.
- Electrical architecture definition is GPT-CLOSED / design review HOLD. Protection coordination, fuse/wire/contactor sizing, pack/BMS/charger and all no-China origin/ownership evidence remain HOLD. Physical tests NOT RUN.
- No factory contact, RFQ, purchase, fabrication, physical test, energisation, GitHub Actions, main update or merge occurred.
