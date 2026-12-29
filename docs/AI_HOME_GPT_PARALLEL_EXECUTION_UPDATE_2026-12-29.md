# AI HOME — GPT Parallel Execution Update
**Date:** 29 December 2026  
**Scope:** Continue the existing AI HOME factory-preparation package; no duplicate RFQ or replacement handoff package.  
**Branch:** `feat/gpt-factory-readiness-refresh-20261229`  
**Decision:** INTERNAL STRUCTURAL REVIEW PASS / ENGINEERING AND BUILD RELEASE HOLD

## 1. Executive decision

GPT has completed a fresh repository-side readback and structural audit of the existing factory-preparation package, checked the separate Rev X1 CAD pull request evidence, and inspected the current English and Thai public product pages.

The existing factory package is structurally coherent. This does **not** mean the robot is mechanically complete, component-selected, electrically integrated, safe, or ready to build. The correct current project stage remains PRE-EVT. No Production Release, G4 build authorisation, supplier approval, purchase, factory contact, fabrication, battery energisation, or movement test is authorised by this report.

## 2. Ten workstreams — current closure state

| # | Workstream | Current disposition | Evidence / remaining closure |
|---:|---|---|---|
| 1 | Rev X1 native CAD and assembly | PARTIAL / HOLD | Separate open Draft PR #187 contains a GPT-authored CadQuery reference-envelope source and STEP smoke-test artifact. Its reported STEP round-trip is one valid solid at 270 × 320 × 304 mm; it is only an envelope solid, not a chassis, shell, wheel/drive assembly, or component-level assembly. No verified native FreeCAD .FCStd master assembly or linked part set is established. |
| 2 | 2D manufacturing drawings / GD&T | HOLD | Concept/orthographic visuals are not controlled manufacturing drawings. Datums, tolerances, fits, material/process notes, GD&T, inspection dimensions and revision-controlled part drawings remain open. |
| 3 | Component-level BOM with MPN | HOLD | The existing Master BOM contains 10 subsystem placeholders. No exact manufacturer/MPN/revision, datasheet, quantity, lifecycle, approved price or installed mass is verified. |
| 4 | Non-China COO evidence | HOLD | No complete line-level evidence for manufacturing site, actual COO, sub-tier origin, material origin and ownership/control is accepted. Unknown remains HOLD; no substitution is permitted. |
| 5 | Motor torque / current calculations | HOLD | Drive topology, wheel geometry, motor/gearbox/brake SKUs, load cases, target speed, grade/threshold conditions and stopping architecture are not frozen. Numeric results would be fabricated without these inputs. |
| 6 | Battery / BMS / charger selection | HOLD | No exact compatible pack/cell/BMS/charger set, cell provenance, ratings, energy/runtime budget, protection coordination, thermal evidence or enclosure interface is approved. |
| 7 | E-stop / motor-disable circuit | HOLD | Requirements and architecture intent exist. A reviewed schematic, independent hardware path, component ratings, fault analysis and bench proof are not established. |
| 8 | Firmware integration | PARTIAL / HOLD | PR #187 reports 55 Python tests passing, compileall, repository audit and security baseline passing on tested head `554cee6276b898f4bba28fd0396c8e63eb761cc6`; one optional OpenSCAD CLI mesh test was skipped because the executable was absent. These are software/repository checks, not end-to-end firmware on selected hardware, HIL, or safety validation. |
| 9 | Simulation and fault injection | PARTIAL / HOLD | Test plans and software negative-control coverage exist. Complete robot digital-twin fidelity, parameter provenance, drive/battery/thermal simulation, sensor fault-injection results and correlation to bench measurements remain unverified. |
| 10 | Physical safety validation | NOT STARTED / HOLD | No integrated physical prototype, calibrated bench results, guarded mobility tests, E-stop measurements, stopping-distance evidence, battery/thermal tests or applicable conformity evidence is established. |

## 3. Package structural audit — GPT-side readback

The following files were fetched from this branch and parsed independently in a GPT-side JavaScript audit:

- Requirement-to-test traceability: 32 unique requirements.
- DVP&R: 58 unique proposed test procedures.
- Technical Query register: 33 unique queries.
- CAD input closure register: 13 rows; all HOLD.
- Master BOM: 10 subsystem placeholders; all HOLD.
- Assembly instance register: 10 placeholders; all HOLD.
- Factory document manifest: 14 entries.
- All requirement-to-test references resolve to a listed DVP&R test.
- All 32 traceability execution states remain NOT_RUN.
- All 58 DVP&R execution states remain NOT_RUN.
- Package release wording remains NOT ISSUED / NOT BUILD AUTHORISATION.

**Result: 10/10 structural invariants PASS.** This is an independent GPT-side structural audit of fetched text/CSV, not execution of the committed Python validator, not a CAD kernel test, and not engineering verification. The existing structural audit report separately records 5/5 negative-control scenarios in a GPT-side JavaScript harness; it explicitly states that the committed Python validator/unittest were not run in that audit.

## 4. Public EN/TH page consistency check

The current default-branch source files `home.html` and `home-th.html` in `Pui89/Pui89.github.io` were fetched and inspected. Both source files contain the current nominal target 270 × 320 × 304 mm, 4–6 kg target / 10 kg ceiling, payload TBD and Rev X2 exported STL discrepancy of 270 × 320 × 262 mm (42 mm below target), plus the no-prototype / no-validated-safety boundary. The stale 40 cm / 8 kg / 28% claims were not found in those source files.

**Live deployment caveat:** a separate live-page read returned an older English evidence block (R05 260 × 315 × 334 mm, last reviewed 7 November 2026) and did not expose the current Rev X2 discrepancy near the top of the page. The live Thai page could not be independently read in that check. The latest GitHub Pages deployment workflow for source commit `bdd1307b0592ebdc3420a62fb26ca37987334a92` completed successfully (build and deploy jobs both PASS), but the web text extraction still returned an older English block; live EN/TH content parity should therefore be confirmed after cache refresh. A follow-up bilingual source update was created in the separate website Draft PR [#902](https://github.com/Pui89/Pui89.github.io/pull/902): it replaces the stale 44/44 test figure with the latest 55 Python tests passed plus one optional OpenSCAD CLI test skipped, and clearly limits the claim to software/repository checks. The new website PR remains Draft; no deployment of that follow-up change is claimed.

## 5. Geometry and branch control

Do not conflate the separate open Draft PR #187 with this factory-readiness branch. PR #187 is based on `feat/ai-home-rev-x1-freecad-native-foundation`; this package branch is `feat/gpt-factory-readiness-refresh-20261229`. The branches have diverged. Do not merge or cherry-pick blindly. Reconcile against current `main`, preserve the existing factory package as the single handoff source, and avoid creating another RFQ or duplicate release package.

The provisional nominal envelope remains 270 × 320 × 304 mm. The Rev X2 exported STL discrepancy remains an open technical query. No silent scaling, stretching, or substitution of a reference envelope is allowed.

## 6. Parallel closure actions

These tasks may proceed in parallel, with dependent design outputs held until their inputs are controlled:

1. **CAD/source authority:** recover and hash native source and linked parts; reconcile the 304 mm target with the 262 mm Rev X2 export; create one controlled assembly and part register.
2. **Requirements/ODD and interfaces:** freeze indoor floor conditions, thresholds, clutter, operating speed, supervision, privacy states and measurable acceptance limits.
3. **Non-China component evidence:** research exact candidates from primary manufacturer documents only; verify MPN, factory, COO, ownership/control, rights, dimensions, mass, power, lifecycle and price. Do not purchase.
4. **Mechanical/electrical integration:** once exact interfaces exist, complete mounts, harness, protection, power, thermal, mass/CG, stability, torque/current and stopping calculations.
5. **Firmware/AI/safety:** implement deterministic sensor-health, stale-data rejection, offline behavior, recovery, physical privacy-state interfaces and independent motor inhibit; keep AI advisory only.
6. **Simulation/verification:** pin simulation parameters to source evidence; add dropout, stuck-value, skew, drift, contradictory-sensor, communication-loss and stop-chain fault scenarios; report limits and correlation.
7. **Factory handoff:** update the existing handoff package in place only after drawings, BOM, origin evidence, inspection criteria and gate approvals are accepted.

## 7. Approval boundary

- **Approved by GPT for internal document structure:** the fetched package passes the 10 structural invariants listed above.
- **Not approved:** design freeze, component selection, Non-China supplier/COO, electrical safety, E-stop, battery, physical performance, EVT, procurement, external release, G4 build authorisation or Production Release.
- **Release decision:** PRE-EVT / ENGINEERING HOLD / NOT FOR MANUFACTURE.

No status may be changed to PASS merely because a document, CAD preview, script, simulation plan or candidate list exists. Only exact, reproducible evidence accepted against a controlled requirement can close a gate.


## 8. Additional GPT-authored cost-down implementation

After the structural audit, GPT added two controlled internal work instructions to the same existing package branch (not a second RFQ or release package):

1. `docs/AI_HOME_GPT_PRE_FACTORY_EXECUTION_BACKLOG_2026-12-29.md` — decomposes pre-factory engineering into 14 workstreams (W00–W13), defines dependencies and acceptance evidence, prioritises geometry/source authority and measurable ODD requirements, specifies traceable calculation models, and defines the evidence required before a production-intent prototype quotation.
2. `docs/AI_HOME_NON_CHINA_SUPPLIER_EVIDENCE_AND_PROTOTYPE_COST_CONTROL_2026-12-29.md` — defines line-level manufacturer/site/COO/sub-tier/material/ownership evidence, supplier questions, quote itemisation, one-unit prototype cost model, tooling deferral, payment controls and native-file/IP handover requirements.

These documents are planning/control artifacts. They do not close the existing CAD, BOM, COO, electrical, safety, simulation or physical-test HOLDs. No exact part, supplier, price, origin or manufacturing process has been approved. No factory RFQ, purchase, prototype build or release is authorised.

**Cost-down principle:** spend Founder cash only on capabilities that require qualified physical facilities, calibrated equipment or hands-on fabrication/integration after GPT has completed the feasible engineering and evidence preparation. Do not lower safety, quality, traceability or Non-China requirements to reduce the quote.


## 9. Additional implementation pass — controlled registers and fail-closed checks

GPT updated the existing source-of-truth registers in place (no parallel BOM or CAD register):

- `engineering/one-person-build/MASTER_BOM.csv`: retained 10 subsystem placeholder lines and added 16 evidence/commercial-control columns covering datasheet revision, factory site, sub-tier/raw-material provenance, beneficial ownership/control, lifecycle, dated quote, currency/price, MOQ, lead time, COO document, supplier change notification and approval. All 10 lines remain HOLD.
- `cad/ai_home_v0_2/CAD_INPUT_CLOSURE_REGISTER.csv`: retained all 13 input IDs and added priority, GPT pre-factory work, factory-only physical work, minimum closure evidence, prohibited assumptions and Founder cost-avoidance rationale. All 13 remain HOLD.
- `engineering/one-person-build/AI_HOME_ENGINEERING_CALCULATION_INPUT_REGISTER.csv`: created 30 evidence-controlled calculation inputs spanning mass, payload, wheel geometry, mobility, slope/obstacles, speed, stopping latency/distance, traction, motor/gearbox, current, battery, BMS, charging, duty-cycle power, thermal, E-stop, fault response, CG/stability, privacy and Non-China sourcing. Every row remains HOLD; no design value has been invented.
- `tools/validate_ai_home_factory_package.py`: extended the structural validator to require the calculation register, its 30 rows and evidence fields, expanded BOM provenance fields, enriched CAD closure fields and fail-closed HOLD states.
- `tests/test_ai_home_factory_package.py`: added a regression test to reject a calculation input row falsely marked PASS.
- Updated the controlled factory handoff package and document manifest to identify these artifacts.

**Verification boundary:** GitHub content API read/write confirmed the changed files and commits. The Python validator/test suite has not yet been independently executed in a local repository runtime in this work pass; wait for the PR workflow result before reporting execution. These checks cannot prove CAD geometry, calculations, supplier origin, safety or physical performance. All G0–G3 technical blockers remain open; no G4 authorisation is issued.


### 9.1 Automated verification result for implementation commit

For head commit `170691d6007adf7437b46dcdd42668cf80cecea1`, GitHub Actions completed:
- AI HOME Full Unit Test Suite — **SUCCESS** (complete unit-test suite and compile step).
- PUI89 Security Audit — **SUCCESS**.
- PUI89 Automated Repository Quality Gate — **SUCCESS**.

These are repository/software checks only. They do not establish a physical design pass, correct engineering input values, complete CAD, approved MPN/COO, electrical/battery safety, or prototype readiness. The calculation inputs remain HOLD and the manufacturing release remains blocked.


## 10. GPT documentation closure pass — 2026-12-29

GPT has completed the documentation/control work for the currently defined internal AI HOME Pre-EVT scope to the maximum extent supported by available evidence. This is document authorship/indexing closure, not engineering release.

New and reconciled artifacts:
- Created `docs/AI_HOME_DOCUMENTATION_COMPLETION_AND_CONTROL_REGISTER_2026-12-29.md` as the canonical index of 27 controlled documents, registers, tools and tests.
- Expanded `docs/factory/AI_HOME_FACTORY_DOCUMENT_MANIFEST_REV_A.csv` to 27 entries. Read-back audit confirmed all 27 manifest paths resolve in the current feature-branch tree and all rows have five columns.
- Updated the existing factory handoff, release-readiness index, integrated Pre-EVT gate review and structural audit to point to the documentation completion register and state the latest successful software checks.
- Updated the 12-workstream parallel tracker to distinguish completed documentation from remaining engineering/evidence blockers.
- Corrected stale statements about the validator/test execution result. GitHub Actions for commit `170691d6007adf7437b46dcdd42668cf80cecea1` passed the AI HOME Full Unit Test Suite, PUI89 Security Audit and PUI89 Automated Repository Quality Gate.
- Read-back audit confirmed 27 document-index IDs, no missing indexed paths, 27 manifest entries, and 12 tracker rows.

**Documentation authorship:** COMPLETE for the current internal Pre-EVT scope.  
**Engineering evidence:** HOLD / NOT_RUN as recorded in the controlled registers.  
**Factory/external release:** NOT AUTHORISED. No RFQ, supplier contact, CAD disclosure, purchase, fabrication, assembly or energisation is authorised by this documentation closure.

## 11. Further GPT engineering execution — 29 December 2026

GPT added an input-required preliminary engineering calculator and its regression tests:
- `tools/ai_home_preliminary_engineering_calculator.py` calculates first-order grade/rolling/acceleration force, per-driven-wheel torque with a user-supplied margin, idealized latency-plus-braking stopping distance, and nominal/usable battery energy and idealized runtime.
- `tests/test_ai_home_preliminary_engineering_calculator.py` covers nominal arithmetic, missing inputs, non-finite values, invalid driven-wheel count, invalid efficiency and the no-hidden-default rule.
- GPT-side isolated execution: **6/6 tests passed**. This is not a native repository test run and no GitHub Actions result is claimed for these new commits.
- The calculator requires all inputs explicitly. Test fixture values are test-only and are not AI HOME design values. No component, payload, speed, braking performance, battery, runtime, or manufacturing design is selected or approved.
- Manifest now contains 29 entries; DOC-028 and DOC-029 index the calculator and tests.

### Evidence status remains unchanged where evidence is missing

| Work item | Current disposition | Why GPT cannot truthfully mark PASS yet |
|---|---|---|
| Master BOM — 10 subsystem lines | HOLD | No exact approved MPNs, datasheets, manufacturing sites, COO, material/sub-tier and beneficial-ownership evidence, lifecycle records or dated quotations |
| CAD — 13 closure inputs | HOLD | Native master CAD and linked source parts are not present in the inspected repository tree; geometry discrepancy and interfaces remain unresolved |
| Calculation inputs — 30 | HOLD | The calculator is ready, but verified input values and reviewed assumptions are not available |
| Assembly — 10 placeholders | HOLD | No approved part-level CAD/BOM, instance quantities, datums, fastener groups or service paths |
| DVP&R — 58 procedures | NOT RUN | Numerical acceptance limits, approved fixtures/instruments and controlled physical/software evidence are not available for the full plan |
| Technical queries — 33 | OPEN / HOLD | Most require Founder decisions, native CAD, exact component evidence, supplier records, independent review or physical tests |

**Next execution priority:** obtain/recover the authoritative native CAD and linked parts; freeze the measurable operating design domain and payload/use cases; then progress exact candidate component research against official manufacturer evidence and the Non-China ownership/origin gate. Do not contact factories, issue RFQs, procure, energise or fabricate without separate Founder approval.
