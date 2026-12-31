# AI HOME Rev0.5 — CAD Reconciliation & Repair Gate

**Product:** AIH-X1-001  
**Control reference:** GEO-DCN-001 / nominal target Rev X1  
**Status:** AUDIT TOOLING IMPLEMENTED; AUTHORITATIVE GEOMETRY REPAIR BLOCKED  
**Release:** HOLD — NOT FOR MANUFACTURE

## One controlled dimensional baseline

Nominal provisional owner target: **W 270 × D 320 × H 304 mm**, with X=width, Y=depth and Z=height. This is a design target, not a validated or frozen physical specification.

The repository's latest controlled dimension record states that the **Rev X2 exported STL is 270 × 320 × 262 mm**, i.e. the recorded mesh is 42 mm below the nominal height target. The 6 mm depth shortfall (314 vs 320 mm) belongs to a separate historical QA record and must not be mixed with Rev X2. Historical R05 260 × 315 × 330 mm / 20 solids and a separate QA record 270 × 314 × 303.93 mm / 35 solids are not proven to be the same assembly. The reported 3.13 mm discrepancy remains unassigned to an exact axis and source artifact.

## Implemented in this branch

- Standard-library-only source/QA/target bounding-box reconciliation.
- Explicit source-to-QA, QA-to-target, solid-count and invalid-solid checks.
- Rejects missing, malformed, non-finite and non-positive dimensions; rejects invalid solid counts and invalid tolerance.
- Fails closed with HOLD; never changes CAD geometry or invents source measurements.
- Regression tests cover matching evidence, conflicting historical evidence, Rev X2's recorded 42 mm height shortfall, invalid solids, non-finite dimensions, invalid counts and negative tolerance.

## Run locally

```bash
python -m unittest -v tests.test_ai_home_cad_reconciliation
python tools/ai_home_cad_reconciliation.py --source SOURCE_READBACK.json --qa QA_READBACK.json --output reports/CAD_RECONCILIATION.json
```

The first command validates the audit logic only. A geometry PASS is not manufacturing approval.

## Why native CAD cannot yet be repaired

The inspected repository source-control audit reports no native `.FCStd`, STEP/STP, IGES, STL, 3MF or SCAD source geometry in the inspected default-branch tree. The R05 source assembly and its reported STEP exports are not present in that snapshot. The CAD input closure register also lists 13 required inputs as HOLD. A repository snapshot finding does not prove that source files do not exist elsewhere.

Required intake: authoritative FreeCAD `.FCStd` assembly and all linked parts; current Rev X2 source and preview/body separation; original STEP export set; drawings; exact source scripts/configuration; datum/coordinate definitions; suppressed-object state; material assignments; original QA report and 3.13 mm measurement method; and SHA-256 manifest.

Without those files, it is unsafe to fabricate an enclosure, add a 42 mm spacer, scale the STL, or substitute a bounding-box envelope for the actual robot. Any such operation could break wheel geometry, mounting interfaces, clearances, centre of gravity, mass, privacy shutter, sensor placement or service access.

## Closure sequence after source intake

1. Hash and inventory every native and neutral CAD file; identify one authoritative revision.
2. Open/recompute the native assembly in the pinned FreeCAD release; enumerate bodies, links, instances and suppressed objects.
3. Separate preview-only geometry from the physical assembly; confirm coordinate datums and external envelope rules.
4. Repair parametric source only from approved requirements and verified component interfaces.
5. Re-export STEP from the repaired native source; reopen and compare bbox, solids, validity and volume.
6. Run pairwise interference/clearance, wheel sweep, service access, cable routing and drawing-to-model checks.
7. Reconcile exact BOM, material density, mass, CoG, inertia, structural/thermal analysis and safety interfaces.
8. Independent review and Founder Design Freeze before any fabrication package.

## Gate disposition

- [x] Provisional target and axis naming controlled.
- [x] Automated reconciliation tool hardened and regression-tested in local execution.
- [ ] Authoritative native CAD and linked source files received.
- [ ] Rev X2 height discrepancy repaired in native source and verified by STEP round-trip.
- [ ] Historical 3.13 mm discrepancy tied to exact axis, source and measurement method.
- [ ] Assembly, interference, clearance, BOM, mass/CoG and structural checks closed.
- [ ] Independent review and Design Freeze.
- [ ] EVT / manufacturing release approval.

**Disposition: PRE-EVT / NOT READY FOR EVT / NOT FOR MANUFACTURE.**

## Revision identity control

The R04 concept-reference geometry report (270 × 320 × 304 mm, 20 STEP solids) is a separate artifact from the Rev X2 exported STL (270 × 320 × 262 mm). The R04 result does not close the Rev X2 height discrepancy. Historical R05 and separate 35-solid QA records must also remain distinct until their source identity is proven. The controlling artifact matrix is [AI HOME CAD Artifact Reconciliation Register v1.0](AI_HOME_CAD_ARTIFACT_RECONCILIATION_REGISTER_V1.0.md).


## Outstanding dimensional exception — explicit hold

The Rev X2 exported STL record remains an **outstanding dimensional exception**: its recorded height is 262 mm against the provisional 304 mm owner target (42 mm short). The historical 3.13 mm discrepancy remains unassigned to an axis and exact source artifact. Neither value is silently corrected, scaled, padded or promoted to an approved geometry. Closure requires the authoritative native source, exact STEP read-back and controlled measurement evidence.
