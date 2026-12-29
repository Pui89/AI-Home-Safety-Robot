# AI HOME — Engineering Closure Run Report 03

**Document ID:** P89-HOME-RUN-20261229-03  
**Date:** 29 December 2026  
**Branch:** `gpt/ai-home-first-prototype-factory-pack-20261229`  
**Disposition:** ENGINEERING DEFINITION ADVANCED / ALL PHYSICAL RELEASE GATES HOLD

## 1. Work added in this run

1. `docs/P89-HOME-DB-001_FOUNDER_DESIGN_BASIS_PROPOSAL_V0.1.md` — proposed initial ODD, speed/acceleration/grade and stopping targets, payload policy, privacy/safety constraints, electrical architecture and owner decisions.
2. `docs/P89-HOME-MEC-TRADE-001_DRIVE_ARCHITECTURE_TRADE_STUDY_V0.1.md` — two-drive-plus-support-wheel versus four-drive trade study and illustrative first-order sizing.
3. `docs/P89-HOME-ELEC-WS-001_ELECTRICAL_LOAD_PROTECTION_WORKSHEET_V0.1.md` — per-load schedule, battery energy/current/fuse/voltage-drop/thermal calculations and evidence requirements.
4. `docs/P89-HOME-TEST-001_EVT_PHYSICAL_SAFETY_MOBILITY_PROTOCOL_V0.1.md` — E-stop, hardware inhibit, privacy shutter, stopping, stability and mobility physical test procedures.

All four documents are drafts written to the existing engineering branch. No main-branch change, purchase, factory contact, RFQ or fabrication authorisation occurred.

## 2. Design basis proposed (not owner-approved)

- Initial ODD proposal: dry indoor hard floors only; no wet floor, outdoor, stairs, thresholds or payload operation until separately qualified.
- Provisional speed cap: 0.30 m/s.
- Provisional acceleration cap: 0.20 m/s².
- Provisional grade boundary: 5%.
- Preliminary stop target for test planning: 1.0 s / 0.15 m from 0.30 m/s, subject to safety review and instrumented validation.
- 6.0 kg calculation point; 10 kg absolute target ceiling. Neither is an as-built measurement.
- Four-wheel platform retained; drive topology not frozen.
- Two driven wheels plus two passive supports recommended only as first trade-study candidate due lower motor/driver count. Four-drive remains comparator. No topology selected.
- Battery chemistry/voltage/capacity, BMS, fuse, charger and all MPNs intentionally remain TBD pending load schedule and manufacturer evidence.
- Payload and runtime remain unapproved until mass/load measurements and measured electrical duty profiles exist.

## 3. Executed tests this run

Python 3.13.5, CadQuery 2.8.0 and unittest in the available GPT-side environment.

| Test | Result | Meaning |
|---|---|---|
| Calculator force/torque/power | PASS | Formula consistency for supplied screening inputs |
| Ideal stop-distance arithmetic | PASS | Ideal constant-deceleration equation only |
| Reject invalid efficiency | PASS | Input validation |
| Reject invalid driven wheel count | PASS | Input validation |
| Reject negative grade | PASS | Input validation |
| Reject NaN mass | PASS | Input validation |
| Reject infinite speed | PASS | Input validation |
| Reject fractional wheel count | PASS | Input validation |
| Envelope B-rep geometry | PASS | One valid envelope solid, 270 × 320 × 304 mm, Zmin=0 |
| STEP export/re-import | PASS | Re-imported valid one-solid geometry; 17,157-byte STEP in execution workspace; bounds preserved |

**Unit tests: 9/9 PASS, 0 failures, 0 errors.** STEP round-trip is an additional geometry check, not an extra unit test.

The calculator's illustrative 6 kg / 50 mm radius / 0.30 m/s / 0.20 m/s² / 5% grade / Crr 0.02 / 2 driven wheels / 0.80 efficiency / 1.50 factor scenario gives approximately:
- tractive force 5.319 N
- total wheel torque 0.266 N·m
- indicative output torque per driven wheel 0.249 N·m
- wheel speed 57.3 rpm
- estimated aggregate motor input 2.99 W

These figures are idealised screening only and omit turning scrub, caster losses, stall/transient loads, wheel unloading, thermal duty, battery sag and other real effects. They are not a motor selection or rated operating requirement.

## 4. Environment and tool limitations

- Python and CadQuery are available.
- FreeCAD executable and FreeCAD Python modules were not found.
- The STEP geometry is a single outer keep-in envelope solid. It is not an assembly of actual parts and cannot substitute for FCStd.
- No verified manufacturer vendor STEP models or exact MPN evidence were available in the repository materials inspected.
- Therefore no native FreeCAD master, production drawing, component BOM, selected motor, battery pack, BMS, charger, sensor or compute MPN is claimed.

## 5. Current closure status

| Workstream | Result |
|---|---|
| Proposed ODD and requirements definition | DRAFT COMPLETE — OWNER APPROVAL REQUIRED |
| Drive topology | TRADE STUDY COMPLETE — DECISION HOLD |
| Motor/gearbox selection | HOLD — exact inputs and vendor evidence required |
| Electrical load/protection design | WORKSHEET COMPLETE — load data and MPNs HOLD |
| CAD envelope reference | PASS — envelope only |
| Native FreeCAD assembly and production drawings | HOLD |
| Exact sensor/compute MPN | HOLD |
| China-free COO/site/ownership/sub-tier evidence | HOLD |
| Physical shutter/capture inhibit | HOLD — not built/tested |
| Physical E-stop | HOLD — not built/tested |
| Physical stability/stopping/mobility | HOLD — not run |

## 6. Decisions needed to freeze the next design iteration

Owner review is needed for the proposed initial ODD and motion targets, especially dry-hard-floor-only operation, no payload, 0.30 m/s maximum speed, 0.20 m/s² acceleration, 5% grade and the preliminary 1.0 s / 0.15 m stopping target. Camera inclusion in EVT also needs confirmation. Runtime should be set only after measured load profiling.

## 7. Release decision

**NOT READY FOR MANUFACTURE.** No physical safety claim, origin/ownership clearance, component approval, production drawing or factory release is made. All physical and supply-chain evidence gates remain HOLD. The proposed design basis does not become binding until owner approval and engineering review.
