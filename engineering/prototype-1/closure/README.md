# Prototype 1 Engineering Closure Package

This directory contains controlled engineering work packages for the six open AI HOME issues: native CAD, drive/caster interfaces, BOM, Non-China provenance, safety hardware and physical verification.

| File | Purpose | Current status |
|---|---|---|
| `AI_HOME_P1_ENGINEERING_CLOSURE_PLAN_V0.1.md` | Inputs, design rules, work sequence, acceptance and release effects | Design requirements defined; all open hardware-dependent gates remain HOLD |
| `AI_HOME_P1_INTERFACE_CONTROL_REGISTER_V0.1.csv` | Left/right drive, left/right caster, per-camera privacy and safety interfaces | HOLD pending exact components and drawings |
| `AI_HOME_P1_BOM_PROVENANCE_EVIDENCE_REGISTER_V0.1.csv` | Part-level MPN, manufacturer evidence, COO, site and ownership evidence | Empty intake schema; no components approved |
| `AI_HOME_P1_PHYSICAL_EVT_VERIFICATION_MATRIX_V0.1.csv` | Ten integrated EVT summary tests mapped to the original physical procedures | NOT_RUN; no physical prototype |
| `AI_HOME_P1_PHYSICAL_VERIFICATION_37_REGISTER_V0.1.csv` | All 37 original physical verification procedures with evidence, calibration, result and reviewer fields | 10 HOLD / 27 NOT RUN; no physical prototype |
| `AI_HOME_PROTOTYPE_MANUFACTURING_DELIVERABLE_REGISTER_V0.1.csv` | Controlled 30-item factory/prototype deliverable index mapped to existing source documents | PARTIAL/HOLD; no manufacturing release |
| `audit_engineering_closure.py` | Fail-closed audit of 95 New Functions, Legacy source status, interfaces, BOM, physical EVT, 13 gates, 30 deliverables, 30 P1 sub-items and 37 physical procedures | Structural checks only; product status remains HOLD |
| `tests/test_ai_home_engineering_closure_audit.py` | Regression tests for scope and release-state invariants | Included in full unit-test suite |

## Controls

- This package supplements, and does not overwrite, `engineering/one-person-build/MASTER_BOM.csv`, `cad/ai_home_v0_2/CAD_INPUT_CLOSURE_REGISTER.csv`, or the integrated release-gate matrix.
- Existing Architecture A is retained as a development candidate: two powered fixed wheels and two passive casters, exactly four wheels.
- No MPN, material, dimension, rating, COO, ownership or test result is invented.
- ZCOR-6: confirmed China origin/control = reject; unknown/conflicting evidence = HOLD.
- Physical tests require a prototype, calibrated instruments, qualified operators and separately authorised safe-test execution.
- No factory contact, CAD disclosure, procurement, fabrication, energisation or powered movement is authorised by these documents.
- This is not an EVT build release, Manufacturing Release or regulatory approval.


The deliverable register maps the 30 required handoff document categories to existing repository sources and states whether each is present, partial or blocked. It is an index, not a substitute for missing CAD, drawings, approved BOM or physical evidence. The closure audit must continue to return HOLD until objective release evidence is complete.
