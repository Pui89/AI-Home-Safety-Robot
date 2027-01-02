# Prototype 1 Engineering Closure Package

This directory contains controlled engineering work packages for the six open AI HOME issues: native CAD, drive/caster interfaces, BOM, Non-China provenance, safety hardware and physical verification.

| File | Purpose | Current status |
|---|---|---|
| `AI_HOME_P1_ENGINEERING_CLOSURE_PLAN_V0.1.md` | Inputs, design rules, work sequence, acceptance and release effects | Design requirements defined; all open hardware-dependent gates remain HOLD |
| `AI_HOME_P1_INTERFACE_CONTROL_REGISTER_V0.1.csv` | Left/right drive, left/right caster, per-camera privacy and safety interfaces | HOLD pending exact components and drawings |
| `AI_HOME_P1_BOM_PROVENANCE_EVIDENCE_REGISTER_V0.1.csv` | Part-level MPN, manufacturer evidence, COO, site and ownership evidence | Empty intake schema; no components approved |
| `AI_HOME_P1_PHYSICAL_EVT_VERIFICATION_MATRIX_V0.1.csv` | Physical EVT procedures, preconditions, instruments and acceptance evidence | NOT_RUN; no physical prototype |

## Controls

- This package supplements, and does not overwrite, `engineering/one-person-build/MASTER_BOM.csv`, `cad/ai_home_v0_2/CAD_INPUT_CLOSURE_REGISTER.csv`, or the integrated release-gate matrix.
- Existing Architecture A is retained as a development candidate: two powered fixed wheels and two passive casters, exactly four wheels.
- No MPN, material, dimension, rating, COO, ownership or test result is invented.
- ZCOR-6: confirmed China origin/control = reject; unknown/conflicting evidence = HOLD.
- Physical tests require a prototype, calibrated instruments, qualified operators and separately authorised safe-test execution.
- No factory contact, CAD disclosure, procurement, fabrication, energisation or powered movement is authorised by these documents.
- This is not an EVT build release, Manufacturing Release or regulatory approval.
