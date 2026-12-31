# AI HOME Prototype 1 — Full Fast Track Execution Baseline
**Revision:** 1.5  
**Date:** 31 December 2026  
**Canonical PR:** #206 — https://github.com/Pui89/AI-Home-Safety-Robot/pull/206  
**Canonical branch:** `engineering/ai-home-prototype1-premium-nonchina-20261231`  
**Evidence snapshot:** exact PR head `71068e97aa821acb88a5bf2bbbbb42d85310aa16`

## 1. Executive decision

- **Repository/software CI:** PASS on the exact evidence snapshot; 6/6 workflows succeeded.
- **Unit tests:** 231 passed; compileall passed.
- **Reference CAD:** PASS only for the bounded static/reference reproduction checks described below.
- **Integrated engineering release gates:** 0/13 CLOSED; 6 PARTIAL; 7 OPEN / HOLD / NOT RUN.
- **Engineering:** HOLD. **EVT:** CLOSED / NOT READY. **Manufacturing:** NOT AUTHORIZED / NOT FOR MANUFACTURE.
- PR #206 remains OPEN / DRAFT / NOT MERGED. This document does not authorize procurement, supplier contact, payment, fabrication, energising, physical EVT, or release.

This baseline supersedes earlier status snapshots only for the exact commit and workflow runs recorded here. It does not transfer PASS status to later commits. Any new commit requires fresh exact-head validation.

## 2. Exact-head automated evidence

Commit: `71068e97aa821acb88a5bf2bbbbb42d85310aa16`

| Workflow | Result | Evidence |
|---|---|---|
| PUI89 AI HOME Shared AI Core v0.1 Adapter | SUCCESS | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52993583753 |
| AI HOME R04 Reference CAD Reproduction | SUCCESS | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52993583796 |
| AI HOME Controlled Component Input Package | SUCCESS | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52993583771 |
| AI HOME Full Unit Test Suite | SUCCESS — 231 tests; compileall PASS | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52993583787 |
| PUI89 Automated Repository Quality Gate | SUCCESS | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52993583846 |
| PUI89 Security Audit | SUCCESS — static baseline only | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52993583857 |

The unit-test job executed the complete suite, integrated engineering-gate audit, CAD release-artifact inventory audit, and compile step. The CAD job rebuilt reference STEP parts/assembly, validated URDF XML, ran the static 190-pair audit, checked four reference drive interfaces, ran interface contract tests, and rebuilt the envelope-only Rev X1 STEP smoke test. The component-input job verified that an empty production intake correctly fails closed and ran its contract tests.

**Scope limitation:** workflow success means the configured automated checks completed successfully. It is not evidence of product certification, physical hardware operation, supplier provenance, penetration testing, or manufacturing readiness.

## 3. Integrated implementation and function scope

PR #206 selectively integrated the strengthened controls from PR #207 without merging #207 or creating a duplicate canonical PR:
- controlled component-input package and fail-closed release-input validation;
- strict CSV/header, finite numeric, HTTPS evidence URI, SHA-256, China-origin and ownership/control checks;
- integrated 13-gate release audit;
- P1 Master Function Register with 95 unique requirement IDs and scope-policy tests;
- CAD release-artifact inventory audit;
- four-drive interface gap audit;
- electrical/harness, FEA/thermal, candidate research, factory-screen and Zero-Cost preparation material.

The 95-function register is a requirements/traceability inventory. It is **not** proof that 95 functions are implemented, integrated, or verified on a physical prototype. Do not infer that the maximum-three-deferral objective is met until each function has implementation and verification evidence.

## 4. Current engineering gate status

| Gate / evidence domain | Current status | Required closure evidence |
|---|---|---|
| Integrated release gates | 0/13 closed; 6 partial; 7 open/HOLD/NOT RUN | Objective evidence for each individual gate; independent review |
| Component intake | 0 component rows, 0 interface rows, 0 evidence rows; HOLD | Exact MPNs, interface data, controlled source files, hashes and linked official evidence |
| Production CAD inventory | 0/7 production artifact categories | Native FreeCAD master; release STEP; mesh exports; editable 2D drawings; controlled PDFs; KiCad schematic and PCB |
| Four drive interfaces | 4/4 unverified | Actual selected motor/gearbox/wheel/brake/encoder interfaces, verified geometry, loads, tolerances and functional tests |
| CAD input register | 13/13 HOLD | Complete verified inputs; no guessed dimensions or tolerances |
| Premium Non-China BOM | 28/28 HOLD | Exact manufacturer/MPN, actual COO and factory site, ownership/control and sub-tier provenance, official datasheets/certificates, CAD mapping |
| Physical verification | 0 tests run; 0 physical PASS | Real prototype, approved numerical criteria, calibrated instruments, safe fixtures, qualified labs where applicable, signed evidence |
| Safety | HOLD | Competent risk assessment/PLr, implemented safety architecture and measured physical response |
| Privacy | HOLD | Frozen camera inventory, opaque manual shutter, independent hardware capture inhibit and per-camera optical/frame-path proof |
| Power / battery | HOLD | Exact cell/pack/BMS/charger MPNs and provenance, released schematic, protection coordination, electrical and thermal evidence |
| Mechanical | HOLD | Native master assembly, approved drawings/STEP, mass/CoG, dynamic swept-volume/tolerance analysis, FEA and physical fit |
| EVT / Manufacturing Release | CLOSED / NOT AUTHORIZED | All prerequisite design, sourcing, safety, privacy, power, physical and independent approval gates |

## 5. Reference CAD — strictly bounded PASS

The R04 workflow reports 20 reference parts, 190 static pairs, 0 volumetric collision pairs, 0 static clearance-fail pairs, and 3.22 mm minimum non-contact clearance. The Rev X1 envelope-only smoke test reports one valid solid at 270 × 320 × 304 mm.

These are reference/static checks only. They do not prove a complete production assembly, functional drive joints, dynamic clearance, tolerances, serviceability, FEA, mass/CoG, ingress, safety, or physical fit. All four drive interfaces remain unverified. A separate reported Rev X2 export discrepancy (target 270 × 320 × 304 mm versus reported 270 × 320 × 262 mm) remains unresolved and must not be silently normalized.

## 6. Physical verification plan

The physical verification plan contains 37 planned test cases across vibration, mobility, safety/E-stop, privacy/shutter, power/battery/charging, mechanical, ingress, EMC and durability.

- Real-prototype tests run: **0**
- Physical PASS: **0**
- Physical FAIL: **0** (no physical test has been run; this is NOT a pass)
- All 37 planned tests remain NOT RUN or HOLD pending exact hardware, approved criteria, calibrated instruments, safe fixtures and qualified facilities as applicable.
- Destructive or battery-abuse testing is restricted to a qualified laboratory.

The test-plan contract tests verify document/matrix completeness only. They do not execute the physical tests.

## 7. Non-China provenance and supplier controls

ZCOR-6 remains fail-closed:
- exact manufacturer and orderable MPN required;
- actual country of origin and manufacturing site required;
- ownership/control and relevant sub-tier provenance required;
- official manufacturer datasheets/certificates and traceable evidence required;
- unknown or incomplete evidence = HOLD;
- China origin or China control = REJECT.

No supplier/component is approved. GPV is excluded from the current target shortlist. Synergy Technology is a research-only, no-cost, non-binding due-diligence lead, not a selected or approved factory; legal entity, Thai site, capabilities, ownership/control and supply chain remain unverified. C.E. ANTS and Kimball Electronics Thailand are research leads only. No factory has been contacted and no confidential CAD has been disclosed.

No RFQ award, PO, paid engagement, purchase, deposit, fabrication, battery assembly, charging, energising, powered movement or physical EVT is authorized. A future factory interaction, if separately authorized, is limited to non-binding capability/source-intake/DFM feasibility review after due diligence.

## 8. Zero-Cost and product-safety constraints

Use only verifiably free preparation and local/standard GitHub-hosted execution. No paid APIs, subscriptions, cloud/GPU rentals, hidden-cost services or paid testing are authorized under the current preparation scope. Do not lower safety, durability, battery, electrical or material quality to meet a budget.

AI HOME must not use face recognition. Every camera requires an opaque manual physical shutter and independent hardware capture inhibit. Closed, unknown or fault states must fail closed; software, network and remote commands must not override the physical privacy barrier or remotely open the shutter.

## 9. Next closure sequence

1. Reconcile the authoritative 95-function register with actual code, subsystem interfaces and verification evidence; mark each function IMPLEMENTED / PARTIAL / NOT IMPLEMENTED / NOT VERIFIED with evidence links. Do not claim the maximum-three-deferral target until proven.
2. Close software-only gaps with deterministic code, synthetic tests, static checks and independent review where the required inputs are known. Keep unknown physical inputs as HOLD.
3. Populate component, interface and evidence intake only from official, verifiable manufacturer sources; reject unknown or China-controlled provenance.
4. Resolve geometry/interface conflicts and create editable native CAD and production drawing artifacts only from approved source inputs; run exact-head CAD regression after every change.
5. Complete safety, privacy, power, thermal, FEA and dynamic-clearance engineering when exact hardware and validated inputs exist.
6. Conduct physical EVT and applicable EMC/battery/lab testing only after safe hardware, approved criteria, qualified facilities and explicit Founder authorization exist.
7. Re-run the complete Fast Track validation on the final candidate commit. Record exact SHA, workflow run IDs, test counts, artifacts, unresolved failures and gate decisions. Never carry forward an older commit's PASS.

## 10. Change control

This is a controlled evidence snapshot, not a declaration of completion. If the PR head changes, all status claims must be re-evaluated against the new exact SHA. A workflow not triggered, cancelled, skipped, or missing required evidence is NOT PASS. A passing validator that correctly reports HOLD is a PASS for the validator, not a PASS for the blocked product gate.
