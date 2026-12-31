# AI HOME Rev0.6 — Source Reconciliation & Test Evidence

**Date:** 2026-12-30  
**Repository base audited:** `main` at `c4336f4d20f96721e4edab14d14556912cf9cc9c`  
**Evidence status:** DEVELOPMENT ONLY — NOT A MANUFACTURING RELEASE

## 1. CAD source execution and STEP read-back

Recovered and executed `AI_HOME_CAD_Rev0.4_Parametric.py` with CadQuery 2.8.0. The source produced 35 component objects. Assembly and exploded STEP files were regenerated and read back.

| Check | Result |
|---|---|
| Python syntax compile | PASS |
| CAD source execution | PASS — 35 component objects |
| Assembly STEP read-back | PASS — 35 solids, 0 invalid |
| Exploded STEP read-back | PASS — 35 solids, 0 invalid |
| Assembly envelope | 270.0 × 314.0 × 300.8 mm |
| Exploded envelope | 326.0 × 358.0 × 552.8 mm |
| STL export | Generated; 40,460 triangles |
| STL mesh winding | Consistent |
| Combined assembly STL watertight | NO — requires per-part mesh validation; do not interpret as confirmed component defect |

The historical QA record claims 270 × 314 × 303.93 mm. The regenerated assembly height differs by 3.13 mm. The current controlled owner target is 270 × 320 × 304 mm, so the regenerated model is 6 mm short in depth and 3.2 mm short in height. These differences are not to be hidden by editing report values or forcing geometry without an approved engineering change.

## 2. Spatial screening

A placement-aware AABB screen considered 595 possible component pairs and identified 67 overlap candidates. They are not confirmed collisions. Exact solid interference and joint-intent classification remain OPEN.

## 3. Repository CI evidence

Latest available GitHub Actions runs for the audited base commit:

| Workflow | Run | Result |
|---|---:|---|
| AI HOME Full Unit Test Suite | #43 | PASS — 53 tests |
| PUI89 Automated Repository Quality Gate | #302 | PASS with 2 warnings |
| PUI89 Security Audit | #487 | PASS with 2 workflow-hardening warnings |

Unit-test log reports **53 tests run, all OK**, followed by successful Python compileall for `src`, `pui89_models`, `tools` and `tests`.

Repository quality audit: 133 files scanned, 0 errors, 2 warnings for repeated image references in `README.md` and `README.th.md`.

Security baseline: 147 tracked text files scanned, no high-confidence secret patterns detected by this limited scanner. Two workflow action references are not pinned to full commit SHAs. This is not a penetration test or proof of security.

These are the latest recorded CI results on the audited commit, not a claim that new GitHub Actions runs were triggered during this session.

## 4. BOM / assembly / release input gate

The repository's current `MASTER_BOM.csv` contains 10 subsystem-placeholder rows; `ASSEMBLY_INSTANCE_REGISTER.csv` contains 10 placeholder rows. They do not establish physical part selection, quantity, fit, MPN, material grade, manufacturing site, COO or ownership screening. The CAD release-input gate therefore remains HOLD.

## 5. Open release blockers

1. Resolve the 3.13 mm historical QA height discrepancy and current target-envelope shortfalls (6 mm depth, 3.2 mm height) against source datums and approved design intent.
2. Classify all 67 AABB candidates using assembly intent and exact solid interference checks.
3. Validate component-level mesh closure; combined assembly STL is not watertight.
4. Close drivetrain, wheel sweep, braking, service access, cable routing and component fit.
5. Replace BOM and instance placeholders with evidence-backed physical parts and instances.
6. Verify Non-China country of origin, manufacturing site, ownership and sub-tier provenance.
7. Select and verify battery, BMS, charger, electrical protection and harness.
8. Complete approved-material FEA, mass/CG, stability and thermal analysis with independent review.
9. Complete safety analysis, independent E-stop/interlock checks and physical EVT.
10. Complete applicable conformity assessment and controlled manufacturing documentation.

## 6. Release decision

**HOLD — NOT MR.** Evidence is for engineering development and reconciliation only. No procurement, fabrication, energization, charging, powered motion, production or external manufacturer release is authorized by this report. No physical safety validation, COO verification, certification or manufacturing readiness is claimed.
