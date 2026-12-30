# PUI89 AI HOME Rev X1 — CAD increment 0.3

**Engineering status: development only / envelope reference / HOLD / NOT FOR MANUFACTURE.**

## Executed CAD pipeline

Run CadQuery locally with Python 3.11 and the pinned CI dependency:

```bash
python -m pip install "cadquery==2.8.0"
python build_ai_home_rev_x1_cad.py
python -m unittest -v test_ai_home_rev_x1_cad.py
```

The builder creates:
- `output/AI_HOME_REV_X1_OWNER_TARGET_ENVELOPE_REFERENCE_ONLY.step` — one 270 × 320 × 304 mm owner-target envelope solid; not a chassis.
- `output/AI_HOME_REV_X1_EVIDENCE_GATED_ASSEMBLY.step` — envelope-only until real approved component records are supplied.
- `output/AI_HOME_REV_X1_CAD_VALIDATION_REPORT.json`
- `output/AI_HOME_REV_X1_ASSEMBLY_VALIDATION_REPORT.json`
- `assembly_manifest.json` — intentionally empty; no actual vendor component has been approved.

The native FreeCAD macro is also executed by the GitHub Actions native-FreeCAD job. It creates a HOLD-state `.FCStd` and run report, which are uploaded as a temporary CI artifact. The native document currently contains only the reference envelope and an empty verified-components group. Successful macro execution is not evidence of a complete product assembly.

## Required manifest evidence schema

Each component record must include:
- Exact `manufacturer`, `mpn`, declared `country_of_origin`, vendor `step_file`, and matching `step_sha256`.
- `datasheet_evidence`: object with exactly `file` and `sha256`.
- `origin_evidence`: non-empty list of evidence objects, each with exactly `file` and `sha256`.
- `ownership_evidence`: evidence object with exactly `file` and `sha256`, supporting manufacturer/ownership traceability.
- `release_status: "APPROVED_FOR_CAD_ASSEMBLY"` and `transform_mm_deg` with exactly `x,y,z,rx,ry,rz`.

Every evidence file and STEP file must be inside the CAD manifest directory; absolute paths, traversal, symlink escapes, missing files and hash mismatches are rejected. The builder and native macro independently check the same evidence-file path/hash conditions. China/PRC/CN origin declarations are rejected.

**Important evidence limitation:** SHA-256 verifies file identity/integrity against the supplied manifest value; it does not prove that a document is authentic, that its claims are true, or that the supplier/sub-tier origin is genuinely non-China. A human evidence review against issuer/manufacturer sources remains mandatory. Synthetic evidence files are created only inside isolated temporary test fixtures; they are not present in the committed manifest and do not constitute real supplier proof.

## What remains open / not passed

- No actual component MPN, vendor STEP, manufacturer datasheet, COO proof, ownership evidence or approved component record is present.
- No native product master assembly with real components or assembly constraints.
- No collision/interference and clearance closure, tolerance stack, validated mass/CoG, wheel loads, structural/thermal/electrical analysis, E-stop or physical safety validation.
- No physical EVT, certification, manufacturing drawings/BOM, or G2 manufacturing release.

The target envelope is not a chassis or proof of manufacturability. No dimensions, component placements, supplier provenance or physical test results are inferred. Keep release at `HOLD_NOT_FOR_MANUFACTURE`; no procurement, fabrication or powered physical test is authorised by this CAD increment.
