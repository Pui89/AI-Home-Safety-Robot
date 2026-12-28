# AI HOME — Engineering Audit, Local Test and Factory-Pack Readiness Report

**Report ID:** P89-HOME-AUDIT-20261229-01  
**Date:** 29 December 2026  
**Repository reviewed:** Pui89/AI-Home-Safety-Robot  
**Base branch reviewed:** main  
**Working branch:** gpt/ai-home-first-prototype-factory-pack-20261229  
**Scope:** Read-only source review, selected local CPU tests, factory RFQ draft preparation  
**Overall status:** ENGINEERING / BUILD READINESS HOLD

## 1. Executive result

The repository contains a substantial engineering requirements and procurement-preparation baseline. It is **not yet a fabrication-ready package**. The main blockers are explicit in the source documents: the available Rev X1 CAD is only a single bounding-envelope solid; the historical R05 source assembly is not present in the inspected repository tree; the complete BOM has placeholders rather than selected verified parts; payload, drive, battery, sensor and acceptance limits remain open; and physical safety/privacy implementation is not verified.

I executed three local test groups against source copied from the repository:
- Browser decision-logic self-tests: **14/14 PASS**.
- Rev X1 STEP envelope generation / round-trip geometry test using CadQuery 2.8.0: **1/1 PASS**.
- Python deterministic safety-gate tests: **6/6 PASS**.

**Total local checks: 21/21 PASS.** These are narrow software/reference-geometry checks only. They do not establish a complete robot design, component fit, manufacturing readiness, physical safety, sensor accuracy, battery safety, mobility or regulatory compliance.

A draft factory RFQ for one integrated prototype has been prepared on the working branch. It requests an itemised technical/commercial proposal from one accountable prime contractor and expressly prevents assumptions, unapproved substitutions and premature fabrication. It has not been sent to any factory.

## 2. Repository evidence reviewed

The following current-main files were inspected:
- `docs/PUI89_AI_HOME_FACTORY_ENGINEERING_HANDOFF_V1.0.md`
- `docs/engineering/PUI89_AI_HOME_SINGLE_PRIME_TURNKEY_REQUIREMENTS_V1.0.md`
- `docs/AI_HOME_GEOMETRY_BASELINE_DECISION_GEO-DCN-001.md`
- `docs/AI_HOME_FIRST_PRODUCT_PARALLEL_EXECUTION_PLAN_V1.0.md`
- `docs/AI_HOME_BUILD_TEAM_AND_MANUFACTURER_SCREENING_V1.0.md`
- `docs/AI_HOME_POWER_AND_FIVE_SENSE_ENGINEERING_BASELINE.md`
- `docs/engineering/PUI89_HOME_HARDWARE_SAFETY_GATE_V1.0.md`
- `docs/TEST_AND_VALIDATION_PLAN.md`
- `docs/AI_HOME_R05_CAD_SOURCE_CONTROL_AND_28_PART_AUDIT_V1.0.md`
- `engineering/one-person-build/MASTER_BOM.csv`
- `cad/ai_home_rev_x1_reference/README.md`
- `cad/ai_home_rev_x1_reference/GEOMETRY_VALIDATION.json`
- `cad/ai_home_rev_x1_reference/build_ai_home_rev_x1_reference.py`
- `cad/ai_home_rev_x1_reference/test_geometry.py`
- `demo/ai-home-dashboard/core.js`
- `demo/ai-home-dashboard/tests.js`
- `src/pui89_home/safety_gate.py`
- `tests/test_safety_gate.py`

## 3. Local test execution record

| Test group | Source / method | Result | What it proves | What it does not prove |
|---|---|---:|---|---|
| Dashboard decision logic | Existing `core.js` and `tests.js`, executed in Node.js v22.16.0 with a minimal DOM test harness | 14/14 PASS | The 14 listed synthetic threshold, stale/disconnected/invalid, missing-input, fail-closed and human-review cases pass | Browser rendering/accessibility, real sensor data, calibration, physical robot or hazard detection |
| CAD envelope STEP round-trip | Existing generator and test; Python 3.13.5, CadQuery 2.8.0 | 1/1 PASS | One valid STEP envelope solid round-trips with exact 270 × 320 × 304 mm bounding dimensions and datum checks | Native FreeCAD assembly, components, fit, interference, tolerances, mass, CoG, strength, thermal, mobility or manufacturability |
| Safety gate | Existing `safety_gate.py` and `test_safety_gate.py`, Python unittest | 6/6 PASS | Missing/unsafe evidence holds; restricted actuation categories and execution requests are blocked; positive outcome only requests human review | Hardware E-stop, motor inhibit, firmware integration, physical safety or certified protection |

**Environment note:** the local tests were executed in an isolated temporary working directory using source retrieved from the repository. No repository files were changed by the test execution. No GitHub Actions run was started.

## 4. Design and manufacturing findings

### 4.1 Geometry
- Current owner target: **W 270 × D 320 × H 304 mm**, provisional and not frozen.
- Historical R05: **W 260 × D 315 × H 334 mm**, reference-only; do not manufacture.
- The Rev X1 STEP generator creates one rectangular envelope solid only.
- The geometry report explicitly lists chassis, wheels, motors, gearboxes, battery, BMS, compute, sensors, wiring, connectors, fasteners, guards, dock and payload as not represented.
- Native FreeCAD assembly, component fit, interference, clearances, tolerances, mass, centre of gravity, stability, strength, thermal, electrical safety, mobility and manufacturability remain unverified.

### 4.2 BOM and supply chain
- The inspected master BOM has ten subsystem placeholder rows (TBD-001 through TBD-010), all marked HOLD.
- No exact manufacturer/MPN, material grade, approved supplier, manufacturing site, COO or ownership clearance is established by those rows.
- Do not claim the prototype BOM is China-free. Every line remains HOLD until authoritative manufacturer, site, origin and ownership/control evidence is reviewed.
- No supplier, factory or subcontractor is approved by this audit.

### 4.3 Safety, privacy and system definition
- Payload, drive architecture, battery chemistry/voltage/capacity, exact sensors, compute, speed, stopping distance and runtime remain open.
- Hardware safety-gate documentation is specified but explicitly not implemented/tested/validated in hardware.
- Physical camera privacy shutter is a documented requirement; mechanical design, firmware integration and verification remain not implemented/not verified.
- AI HOME must not be treated as a certified alarm, medical device, caregiver substitute or life-safety system.
- No face identification or resident profiling.

## 5. Build-readiness gate assessment

| Gate / area | Status | Evidence / blocker |
|---|---|---|
| Requirements baseline | PARTIAL / REVIEW REQUIRED | Requirements documents exist; primary use case and operating domain still require owner approval |
| Native CAD and packaging | HOLD | Only outer-envelope reference is currently available in the inspected tree; native assembly and component fit absent |
| Mechanical calculations | HOLD | Payload, wheel loads, stability, structural load cases and stopping design not closed |
| Electrical and battery | HOLD | No selected verified battery/BMS/charger, released schematics or protection calculations |
| Sensors / compute / AI | HOLD | Exact components, origin, calibration, mounting and coverage not selected/verified |
| Privacy hardware | HOLD | Physical shutter and capture inhibit are requirements, not verified hardware |
| Complete BOM / Non-China screen | HOLD | Placeholder BOM; no full line-level origin and ownership evidence |
| Verification procedures | PARTIAL | Software test plan exists; numeric physical acceptance limits and instrument plans require approval |
| Prototype build authorisation | NOT GRANTED | Requires G0–G3 closure and separate written Founder approval |
| Production release / certification | NOT APPLICABLE | Not in scope; no production or certification claim |

## 6. Risks requiring explicit closure

1. **CAD-to-BOM mismatch:** envelope-only geometry can be mistaken for a buildable assembly. Prevent any fabrication against the envelope STEP.
2. **Unbounded payload and mobility:** no payload, speed or stopping target may be invented by the factory.
3. **Battery/electrical hazards:** no pack or charger procurement before compatible system design and protection review.
4. **Unverified supply-chain origin:** brand or distributor location is not COO evidence.
5. **Privacy control gap:** camera shutter requirement is not equivalent to a built, tested hardware interlock.
6. **Safety evidence gap:** passing software tests do not establish physical emergency-stop, motor inhibit, edge prevention or safe recovery.
7. **Commercial scope risk:** factory must quote engineering closure separately from prototype fabrication and identify all NRE, tooling, components, testing and payment assumptions.

## 7. Work completed in this turn

- Inspected the current AI HOME repository tree and core factory/engineering documents.
- Executed 21 local checks as recorded above.
- Confirmed the envelope STEP reference is a single solid and explicitly not a physical assembly.
- Reviewed the placeholder master BOM and identified the line-level sourcing evidence gap.
- Created a new working branch without modifying `main`.
- Prepared a consolidated factory RFQ draft for one integrated prototype and this evidence-based audit report.

## 8. Not done / blocked

- No source-code or CAD engineering changes to the product were made.
- No native FreeCAD assembly was created or approved.
- No components were selected or verified for Non-China origin.
- No full repository test suite was run; only the three local groups above were executed.
- No new GitHub Actions workflow was started because the previously reported Actions quota is exhausted.
- No factory was contacted; no RFQ was issued.
- No purchase, deposit, contract award, fabrication, assembly, energisation or movement test was authorised.
- No physical prototype exists or is claimed by this report.

## 9. Next acceptance sequence

1. Resolve primary use case and operating design domain.
2. Reconstruct and audit native CAD assembly; package real components and interfaces.
3. Complete mechanical, stability, mobility, electrical, battery, thermal and privacy designs.
4. Complete exact BOM and line-by-line manufacturer/site/COO/ownership review.
5. Set numeric acceptance limits and release test procedures.
6. Founder reviews and approves G0–G3 evidence.
7. Only then issue the RFQ and allow the selected prime to proceed within the separately approved scope, budget and G4 written build authorisation.

**Final disposition: RFQ DRAFT PREPARED; ENGINEERING BUILD READINESS = HOLD; NO FACTORY RELEASE.**


## 10. Additional engineering closure workpack — 29 December 2026

Added `docs/P89-HOME-ENG-CLOSE-001_FIRST_PROTOTYPE_ENGINEERING_CLOSURE_WORKPACK_V0.1.md` and an input-driven SI-unit drive/stopping screening calculator at `engineering/ai_home_calculations/ai_home_sizing.py`, with five unit tests. The calculator tests passed locally (5/5) and validate arithmetic/input rejection only. The workpack defines native FreeCAD assembly structure, CAD/drawing closure criteria, drive and stopping equations, battery/electrical closure, MPN/origin evidence, physical camera shutter and capture-inhibit architecture, E-stop, stability/mobility procedures, and gate acceptance evidence. It does not select components or close physical gates. FreeCAD runtime and exact vendor geometry were unavailable; no FCStd assembly, production drawings, physical tests, or build authorisation are claimed. All eight build-readiness items remain HOLD.
