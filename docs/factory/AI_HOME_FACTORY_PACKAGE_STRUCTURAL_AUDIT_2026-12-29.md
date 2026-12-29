# AI HOME Factory Handoff Package — Structural Audit & Software Evidence
**Date:** 2026-12-29  
**Package:** P89-HOME-EVT-HANDOFF-001 Rev A  
**Base:** current AI HOME main at commit `38f85eeea2c47450b8be4bc13b952862c51fe5d9`; work branch created directly from that commit  
**Audit mode:** GitHub readback + GPT-side deterministic JavaScript structural checks  
**Decision:** PACKAGE STRUCTURE PASS / ENGINEERING RELEASE HOLD

## 1. Scope

The handoff package now includes the consolidated prime-contractor scope, product/safety/cybersecurity traceability, DVP&R, technical queries, CAD/BOM/assembly gap controls, mass/power template, preliminary hazard register, supplier-origin screening, deliverable acceptance checklist, itemised quotation template, manifest, validator and regression tests.

## 2. Structural results

| Register | Expected | Observed | Result |
|---|---:|---:|---|
| Product requirements | 13 | 13 | PASS |
| Safety requirements | 9 | 9 | PASS |
| Cybersecurity requirements | 10 | 10 | PASS |
| Unique requirement IDs | 32 | 32 | PASS |
| DVP&R procedures | 58 | 58 | PASS |
| Requirement-to-test links | All resolve | 63 references resolve | PASS |
| Technical queries | 33 | 33 | PASS |
| Critical CAD input blockers | 13 | 13 | PASS — all HOLD |
| Master BOM subsystem placeholders | 10 | 10 | PASS — all HOLD |
| Assembly placeholders | 10 | 10 | PASS — all HOLD |
| Mass/power budget rows | 10 | 10 | PASS — values TBD / HOLD |
| Preliminary hazard entries | 18 | 18 | PASS — risk NOT ASSESSED |
| Supplier origin/ownership groups | 10 | 10 | PASS — all HOLD |
| D-01…D-12 acceptance items | 12 | 12 | PASS — all NOT ACCEPTED |
| Quotation line categories | 16 | 16 | PASS — costs TBD |
| Controlled document manifest entries | 19 | 19 | PASS |
| Test execution states | NOT_RUN | 32/32 requirements and 58/58 DVP&R NOT_RUN | PASS — no false test pass |
| External/build release state | NOT ISSUED / NOT AUTHORISED | Explicit HOLD | PASS |

## 3. GPT-side structural negative-control harness

The current branch files were fetched back from GitHub. A deterministic JavaScript-side audit ran seven scenarios:

1. Baseline structural invariants and expected counts — PASS.
2. Duplicate requirement ID is rejected — PASS.
3. Unknown DVP&R test reference is rejected — PASS.
4. Fabricated PASS status in the DVP&R is rejected — PASS.
5. Missing CAD input register is detected — PASS.
6. Supplier marked approved without evidence is rejected — PASS.
7. Hazard rating promoted from NOT ASSESSED without review is rejected — PASS.

**Result: 7/7 GPT-side structural scenarios passed.** The harness checks the fetched CSV/document contents and negative-control mutations. It is not execution of the committed Python validator or its unittest suite.

## 4. Existing AI HOME main-branch software suite — independently verified

The current main Pre-EVT review records 44/44 AI HOME unit tests passing on commit `b5d07e17f5a21f550f43fe1f485490cdd140fd40`.

GitHub Actions run `52480936910` was independently fetched:
- Workflow: AI HOME Full Unit Test Suite
- Status: completed
- Conclusion: success
- Job: Dependency-free AI HOME unit tests — completed/successful
- Steps: full unit-test command completed; compileall completed successfully.

The main review also records repository quality and security baseline checks as passing. This existing run predates the factory-package validator and tests. It is software-only and does not include the seven newly authored package regression cases.

## 5. New Python validator and regression tests — not yet executed

- `tools/validate_ai_home_factory_package.py` checks required register presence/counts, all 32 requirement IDs, DVP&R reference resolution, 13 CAD inputs, 10 BOM and assembly placeholders, mass/power/hazard/supplier/acceptance/quotation registers, manifest size and fail-closed statuses.
- `tests/test_ai_home_factory_package.py` contains seven Python unittest cases: baseline structure, duplicate requirement, unknown test reference, fabricated test PASS, missing CAD register, premature supplier approval and fabricated hazard rating.

**Execution status: NOT RUN.** The 7/7 result in Section 3 is the separate GPT-side JavaScript harness, not the Python unittest file. No new GitHub Actions workflow was triggered.

## 6. Engineering evaluation — still blocked

A complete document pack is not a complete engineering design. Current blockers remain:

- Native master CAD and linked parts were not found in the inspected current-main tree.
- 13/13 critical CAD inputs remain HOLD.
- 10/10 BOM rows are subsystem placeholders; no exact MPN, manufacturer, manufacturing site, COO, ownership/control, material or commercial-rights evidence is accepted.
- 10/10 assembly rows remain placeholders.
- Geometry discrepancy remains open: provisional Rev X1 STEP is a single 270 × 320 × 304 mm envelope solid; current-main documents report a Rev X2 STL at 270 × 320 × 262 mm. Recover authoritative native source and resolve TQ-DIM-001; do not stretch an export by assumption.
- Drive topology, wheel/motor/gearbox/brake selections, stopping limits, torque/current/thermal calculations and safe-motion envelope remain unresolved.
- Battery, BMS, charger, power rails, PCB, harness, exact sensor SKUs and thermal design remain unresolved.
- Mass, centre of gravity, stability, payload and physical coverage are unknown.
- E-stop, camera shutter/capture inhibit, microphone mute and physical fault-recovery tests have not been run.
- Hazard risk ratings remain NOT ASSESSED; regulatory classification and market-specific conformity route are not approved.

The mass/power budget is intentionally unpopulated. The supplier register is intentionally HOLD. The quotation template has no invented costs, currency, lead time or delivery date.

## 7. Release decision

**Package structure: PASS. Existing software baseline: 44/44 PASS on main. GPT-side structural checks: 7/7 PASS. New Python package tests: NOT RUN. Engineering readiness: HOLD. External release: NOT AUTHORISED. Prototype procurement/fabrication/assembly/energisation/mobility: NOT AUTHORISED.**

This is a complete internal preparation draft with traceability, test planning, TQs, mass/power, hazards, supplier screening, acceptance and commercial templates. It is not a manufacturing-ready CAD/BOM package. Founder approval of an exact external-release revision and closure/approval of G0–G3 are required before any factory receives it. Separate written G4 approval is required before prototype procurement or fabrication.
