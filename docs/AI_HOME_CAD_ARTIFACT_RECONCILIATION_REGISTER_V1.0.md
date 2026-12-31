# PUI89 AI HOME — CAD Artifact Reconciliation Register v1.0

**Control date:** 2026-12-31  
**Branch:** `engineering/ai-home-evidence-gate-integration-20261231`  
**Status:** EVIDENCE RECONCILIATION — NOT DESIGN FREEZE / NOT FOR MANUFACTURE  
**Purpose:** Prevent measurements from different CAD revisions, exports and reference models being treated as one contradictory or interchangeable assembly.

## 1. Controlled owner target

**Single source of dimensional truth:** `cad/AI_HOME_MASTER_ENVELOPE.json`, configuration `AIH-ENV-270-320-304`, revision `ENV-001`. All active/generated reference CAD sets must read W 270 × D 320 × H 304 mm from this file. Local nominal overrides are prohibited. Historical source measurements are retained only as labelled evidence.


The provisional owner target is **W 270 × D 320 × H 304 mm** (X=width, Y=depth, Z=height). Complete robot mass target is 4–6 kg, with 10 kg as a design ceiling. These are design targets, not measured prototype specifications and not a frozen manufacturing envelope.

## 2. Artifact identity register

| Evidence ID | Artifact / revision identity | Reported dimensions W×D×H (mm) | Solids / parts | Evidence source | Correct interpretation | Disposition |
|---|---|---:|---:|---|---|---|
| CAD-EV-001 | R04 / Global Design Baseline concept STEP reproduction | 270 × 320 × 304 | 20 STEP solids; 190 static pairs | `cad/r04_reproduction/reports/PUI89_AI_HOME_R04_GEOMETRY_REPORT.json`; `AI_HOME_GLOBAL_DESIGN_QA.json` | Reference concept geometry matches provisional envelope. Four drive interfaces remain physically unconnected; suspension is not modeled. | REFERENCE GEOMETRY ONLY |
| CAD-EV-002 | Rev X2 exported STL, as recorded in controlled dimension baseline | 270 × 320 × 262 | Not stated in cited dimension record | `docs/AI_HOME_CONTROLLED_PRODUCT_DIMENSIONS_AND_AREA_CAPACITY_BASELINE_V1.0.md` | Exported STL is 42 mm below target height. Preview-only envelope is excluded. Native source repair and STEP round-trip evidence are still absent. | HOLD — HEIGHT DISCREPANCY |
| CAD-EV-003 | Historical R05 reference record | 260 × 315 × 334 | 20 solids in historical record | `docs/AI_HOME_REV05_CAD_RECONCILIATION_IMPLEMENTATION.md` | Historical dimensions; not the current target and not proven to be the same assembly as CAD-EV-004. | HISTORICAL — DO NOT SUBSTITUTE |
| CAD-EV-004 | Separate historical QA record | 270 × 314 × 303.93 | 35 solids | `docs/AI_HOME_REV05_CAD_RECONCILIATION_IMPLEMENTATION.md` | Separate QA evidence. The 6 mm depth shortfall and 3.13 mm discrepancy must remain tied to this record until source, axis and measurement method are identified. | HISTORICAL / UNASSIGNED |
| CAD-EV-005 | Native FreeCAD master assembly and linked source parts | Not available in inspected repository snapshot | Not established | Rev05 reconciliation intake statement | No authoritative native source was available in the inspected snapshot; this does not prove files do not exist elsewhere. | HOLD — SOURCE INTAKE |\n| CAD-EV-006 | Rev X1 envelope-only STEP regenerated from master config | 270 × 320 × 304 | 1 valid envelope solid | `cad/ai_home_rev_x1_reference/GEOMETRY_VALIDATION.json`; SHA-256 `08e40fef…01897ae` | STEP round-trip bbox and datum check PASS on CI; envelope only, not an assembly. | PASS — REFERENCE ONLY |\n| CAD-EV-007 | v0.1 envelope-only STEP regenerated from master config | 270 × 320 × 304 | 1 valid envelope solid | `cad/ai_home_v0_1/GEOMETRY_VALIDATION.json`; SHA-256 `aa06aec2…dd94c99` | STEP round-trip bbox and geometry validity PASS on CI; envelope only, not an assembly. | PASS — REFERENCE ONLY |

## 3. Why these records are not contradictory

CAD-EV-001 and CAD-EV-002 identify different artifact revisions and export paths. The R04, Rev X1 and v0.1 generated reference sets now share the same controlled 270 × 320 × 304 mm envelope. The Rev X2 exported STL still measures 270 × 320 × 262 mm and is the outstanding dimensional exception; its native source is not present in the inspected repository snapshot, so it has not been altered or falsely marked fixed.

Historical R05 and historical QA measurements also have different reported part counts and have not been proven to describe the same configuration. They must not be averaged, merged, relabelled as one revision, or used to infer a repair dimension.

## 4. Confirmed mechanical drive gap

The R04 reference geometry audit reports four motor/wheel pairs with:
- Motor reference envelope to corresponding wheel reference: **25.831 mm gap**.
- Motor reference envelope to structural chassis: **43.382 mm gap**.
- Shaft/output, gearbox interface, bearing support, mounting bracket, retention hardware and chassis load path: **NOT MODELED / NOT VERIFIED**.

A static collision-free result for reference solids is not proof of a connected or functional drivetrain. Do not add an invented bracket, shaft, spacer, gear or adapter. Exact selected MPN, manufacturer drawing/CAD, output interface, wheel hub, load ratings, mass, duty/thermal data and ZCOR-6 provenance are prerequisites.

## 5. Reconciliation decisions

1. Keep 270 × 320 × 304 mm as the provisional owner target, clearly labelled not frozen/not physically validated.
2. Keep the R04 20-solid concept report and the regenerated Rev X1/v0.1 one-solid envelopes as reference-only evidence, all tied to the shared master configuration.
3. Keep the Rev X2 270 × 320 × 262 mm STL measurement as the sole outstanding known dimensional exception; close it only after native source intake, controlled repair, export and read-back verification.
4. Do not use R05 or 35-solid historical QA measurements as the current assembly baseline.
5. Do not claim native CAD repair, assembly closure, production fit, structural integrity, mass/CoG compliance or manufacturing readiness.
6. Preserve unknown component origin, ownership/control or sub-tier provenance as HOLD under ZCOR-6.
7. Do not authorise supplier contact, purchase, paid engineering, fabrication, energisation or powered motion.

## 6. Required source intake before geometry repair

- Authoritative FreeCAD `.FCStd` master and every linked part.
- Exact Rev X2 source and the preview/body separation definition.
- Original STEP exports and any source scripts/configuration used to generate them.
- Datum, axis, coordinate-frame, suppressed-object and external-envelope definitions.
- Drawings, material assignments and component interface evidence.
- Original historical QA reports, including the exact source and method behind the 3.13 mm discrepancy.
- SHA-256 manifest and revision/change history.

After intake: hash and inventory → open/recompute native master → enumerate bodies/links/instances → resolve preview geometry → repair only from approved requirements and verified interfaces → export/reopen STEP → reconcile bbox/solids/validity/volume → run pairwise and swept-volume checks → reconcile BOM/mass/CoG/tolerances → independent review → Founder Design Freeze.

## 7. Gate status

| Gate | Status |
|---|---|
| Provisional dimensional target identified | DOCUMENTED |
| R04 reference envelope reproduction | PASS — REFERENCE ONLY |
| Rev X2 STL height discrepancy | HOLD |
| Historical R05 / QA identity reconciliation | HOLD |
| Authoritative native CAD source intake | HOLD |
| Functional drive interfaces | HOLD |
| Complete assembly and swept-volume validation | NOT RUN |
| BOM / mass / CoG / FEA / thermal | HOLD / NOT RUN |
| Physical EVT and safety verification | NOT RUN |
| Design Freeze / Manufacturing Release | NOT APPROVED |

**Final disposition: PRE-EVT / ENGINEERING HOLD / NOT FOR MANUFACTURE.**
