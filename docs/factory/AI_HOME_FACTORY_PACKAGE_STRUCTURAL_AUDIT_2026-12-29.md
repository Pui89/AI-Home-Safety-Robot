# AI HOME Factory Handoff Package — Structural Audit Report
**Date:** 2026-12-29  
**Package:** P89-HOME-EVT-HANDOFF-001 Rev A  
**Audit mode:** GPT-side readback and deterministic structural checks  
**Decision:** STRUCTURE PASS / ENGINEERING RELEASE HOLD

## 1. Scope audited

The current feature-branch contents were fetched back from GitHub and checked for package completeness, requirement identity coverage, test-reference integrity, counts and fail-closed status. This audit is not a native execution of the committed Python validator or its unittest file.

## 2. Structural results

| Check | Expected | Observed | Result |
|---|---:|---:|---|
| Product requirements | 13 | 13 | PASS |
| Safety requirements | 9 | 9 | PASS |
| Cybersecurity requirements | 10 | 10 | PASS |
| Unique requirement IDs | 32 | 32 | PASS |
| DVP&R procedures | 58 | 58 | PASS |
| Requirement-to-test links | All resolve | 63 references resolve | PASS |
| Technical queries | 33 | 33 | PASS |
| Critical CAD inputs | 13 | 13 | PASS — all remain HOLD |
| Master BOM placeholders | 10 | 10 | PASS — all remain HOLD |
| Assembly placeholders | 10 | 10 | PASS — all remain HOLD |
| Document manifest | 13 at time of initial audit; report is an additional companion artifact | 13 | PASS |
| Requirement execution states | NOT_RUN | 32/32 NOT_RUN | PASS |
| DVP&R execution states | NOT_RUN | 58/58 NOT_RUN | PASS |
| External/build release state | NOT ISSUED / NOT AUTHORISED | Explicit HOLD | PASS |

## 3. GPT-side negative-control harness

A JavaScript-side structural harness ran five checks against the fetched repository artifacts:

1. Current package structural baseline — PASS.
2. Duplicate requirement ID is rejected — PASS.
3. Unknown DVP&R test reference is rejected — PASS.
4. A fabricated PASS status in the DVP&R is rejected — PASS.
5. Missing CAD input closure register is rejected — PASS.

**Result: 5/5 structural scenarios passed.** This is a GPT-side reimplementation of the package invariants, not execution of `tools/validate_ai_home_factory_package.py` or `tests/test_ai_home_factory_package.py` in Python. Those committed files are provided for reproducible execution after a repository checkout is available.

## 4. Engineering evaluation — still blocked

A structurally complete package is not an engineering-complete design. Current unresolved blockers are:

- Native master CAD and linked parts were not found in the inspected current-main tree.
- 13/13 critical CAD input rows remain HOLD.
- 10/10 BOM lines remain subsystem placeholders; no exact MPN, manufacturer, manufacturing site, COO, ownership/control or material evidence is accepted.
- 10/10 assembly instance rows remain placeholders.
- Geometry discrepancy remains open: provisional Rev X1 envelope STEP is one 270 × 320 × 304 mm solid; another document records Rev X2 STL at 270 × 320 × 262 mm. The native source/revision must be resolved; do not stretch an export by assumption.
- Drive topology, motors, brakes, stopping strategy, current/thermal calculations and safe-motion envelope remain unresolved.
- Battery, BMS, charger, power rails, PCB, harness, sensor SKUs and thermal design remain unresolved.
- Mass, centre of gravity, stability, payload and measured coverage are unknown.
- Physical E-stop, camera shutter/capture inhibit, microphone mute and fault-recovery tests are not run.
- Regulatory classification and market-specific conformity route are not approved.

## 4A. Existing main-branch software suite (separate evidence)

The current-main Pre-EVT review records 44/44 AI HOME unit tests passing on commit `b5d07e17f5a21f550f43fe1f485490cdd140fd40`. GitHub workflow run `52480936910` was independently read back: conclusion `success`; the dependency-free unit-test job and compileall step both completed successfully. This run occurred before the factory-package validator and regression-test files were added. It must not be represented as execution of the new factory-package tests or as mechanical/physical validation.

## 5. Committed validator and test files

- `tools/validate_ai_home_factory_package.py` checks CSV structure, all 32 requirement IDs, DVP&R test references, expected counts and fail-closed status.
- `tests/test_ai_home_factory_package.py` includes five Python unittest cases: current baseline, duplicate requirement, unknown test reference, fabricated test pass and missing CAD register.

**Execution status:** The Python validator and its unittest file have not been run in this session. The 5/5 result above is limited to the GPT-side JavaScript structural harness. Do not report Python test completion.

## 6. Release decision

**Package structure: PASS. Engineering readiness: HOLD. External release: NOT AUTHORISED. Prototype fabrication/assembly/energisation/mobility: NOT AUTHORISED.**

The package is a complete internal preparation draft with requirements traceability, DVP&R, TQ and document controls. It is not yet a manufacturing-ready drawing/BOM set. Founder approval of an exact external-release revision and closure/approval of G0–G3 are required before any factory receives it. A separate written G4 approval is required before prototype procurement or fabrication.
