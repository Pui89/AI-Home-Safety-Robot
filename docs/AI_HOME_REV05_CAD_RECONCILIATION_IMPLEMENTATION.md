# AI HOME Rev0.5 — CAD Reconciliation Implementation

**Product:** AIH-X1-001  
**Baseline reference:** GEO-DCN-001 / Rev X1  
**Status:** RECONCILIATION GATE IMPLEMENTED; PHYSICAL CAD REPAIR BLOCKED BY MISSING AUTHORITATIVE SOURCE ASSEMBLY  
**Release:** HOLD — NOT FOR MANUFACTURE

## Controlled dimensions

The provisional owner target is W 270 × D 320 × H 304 mm, with X=width, Y=depth and Z=height from the floor datum. This is a target, not a validated or frozen physical specification.

## Implemented

- Added `tools/ai_home_cad_reconciliation.py`, a standard-library-only comparison tool.
- Compares explicit source read-back and QA read-back bounding boxes against one controlled target.
- Checks source-to-QA dimensions, target dimensions, solid-count agreement when both counts are supplied, and invalid-solid counts.
- Fails closed: missing fields, malformed reports, dimension mismatches or invalid solids produce non-zero exit / HOLD.
- Added regression tests for matching geometry, the known legacy conflict, and invalid solids.

## Run

```bash
python -m unittest -v tests.test_ai_home_cad_reconciliation
python tools/ai_home_cad_reconciliation.py --source SOURCE_READBACK.json --qa QA_READBACK.json --output reports/CAD_RECONCILIATION.json
```

The tool audits evidence. It does not edit CAD geometry or manufacture evidence. Inputs must be generated from the authoritative native CAD and actual STEP read-back.

## Discrepancy disposition

Available historical evidence conflicts: one source reproduction reports 260 × 315 × 330 mm and 20 solids; a separate QA record reports 270 × 314 × 303.93 mm and 35 solids. They cannot be treated as the same assembly. The reported 3.13 mm discrepancy remains OPEN until its exact axis, source artifact, measurement method and original report are tied to immutable hashes. The 6 mm depth shortfall is the QA-vs-target observation (314 vs 320 mm), not a permitted tolerance.

## Required source intake before physical CAD repair

1. Authoritative editable native assembly and every linked part file.
2. Exact source script/configuration used to produce the QA assembly.
3. Original STEP assembly and per-part exports from the same revision.
4. Original QA report and measurement definition for the 3.13 mm discrepancy.
5. Coordinate/datum definition, suppressed-object state and export settings.

Until these are available, no component geometry is guessed, no old assembly is silently replaced, and no envelope box is represented as a repaired robot assembly.

## Release gates

- [x] Controlled provisional target and coordinate naming documented.
- [x] Automated source/QA/target reconciliation gate implemented.
- [x] Regression tests added.
- [ ] Run tests in repository CI/runtime.
- [ ] Reconcile original 3.13 mm measurement to exact source and axis.
- [ ] Repair authoritative native assembly and regenerate STEP from that source.
- [ ] Verify solids, interference/clearance, component fit and service access.
- [ ] Reconcile mass/CoG, structural analysis, safety and BOM.
- [ ] Independent review and Founder Design Freeze.

**Disposition:** Engineering tooling implementation only. CAD repair, design freeze and manufacturing release remain HOLD.
