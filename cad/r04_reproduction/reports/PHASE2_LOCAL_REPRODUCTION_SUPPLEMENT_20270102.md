# AI HOME Phase 2 CAD Reproduction — Supplement
**Date:** 2027-01-02  
**Scope:** Local reproduction of the current R04-derived concept geometry; not a manufacturing release.

## Additional verification
- Master assembly STEP re-imported: PASS.
- Master assembly read-back: 20 solids, 0 invalid solids.
- Master assembly bounds: 270 × 320 × 304 mm.
- Derived master STL generated: 596,884 bytes; SHA-256 `f59376ba4edbdc81a49e73fbee68d45d31386d02411876b7040f67c746e03c91`.
- URDF XML parsed; four wheel links and four wheel joints.
- The complete downloadable reproduction archive was created and ZIP integrity checked: `PUI89_AI_HOME_Phase2_CAD_Reproduction_20270102.zip`.
- Archive SHA-256: `a9199fe54fcfcd8a3b2f510330cc0283a9b7ddd097ae82bc501f0cc4a4abbd3c`.

## Engineering boundary
STEP and STL are outputs of the R04-derived concept generator. STEP is an editable neutral CAD exchange format; STL is a derived mesh. No native FreeCAD FCStd, approved component selection, swept-volume/suspension verification, FEA, mass/CoG validation, physical EVT, COO verification, certification or manufacturing release is claimed.

## Mainline protection
The evidence report is committed on a dedicated working branch because direct writes to protected `main` are rejected by repository rules. No merge or reset was performed.
