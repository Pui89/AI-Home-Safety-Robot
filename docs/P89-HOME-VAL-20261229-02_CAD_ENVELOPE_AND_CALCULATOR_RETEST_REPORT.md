# AI HOME — CAD Envelope and Calculator Retest Report

**Document ID:** P89-HOME-VAL-20261229-02  
**Date:** 29 December 2026  
**Branch:** `gpt/ai-home-first-prototype-factory-pack-20261229`  
**Disposition:** PARTIAL ENGINEERING VERIFICATION — NOT RELEASED FOR MANUFACTURE

## 1. Scope

This report records work actually executed in the available ChatGPT-side Python environment after reviewing the current engineering closure workpack. It does not claim FreeCAD-native assembly, production CAD, component selection, or physical validation.

## 2. Environment inspection

- Python 3.13 runtime available.
- CadQuery 2.8.0 available.
- NumPy and pytest available.
- FreeCAD executable, FreeCAD Python modules (`FreeCAD`, `Part`) and GUI/runtime were not found.
- Therefore native `.FCStd` authoring/open-save validation was not possible.

## 3. Parametric CAD reference created and executed

Source: `cad/reference_envelope/ai_home_envelope.py`  
Regression test: `cad/reference_envelope/test_ai_home_envelope.py`

The generator creates one keep-in envelope solid using the controlled provisional dimensions and coordinate convention:
- X width: 270 mm
- Y depth: 320 mm
- Z height: 304 mm
- Floor datum: Z = 0
- X/Y centreline: 0,0

CadQuery generated a STEP export in the runtime and a geometry report. Geometry checks:
- valid B-rep solid: PASS
- solid count = 1: PASS
- bounding box = 270 × 320 × 304 mm: PASS
- floor datum minimum Z = 0 mm: PASS
- X/Y centring: PASS
- STEP export re-imported through CadQuery; valid one-solid B-rep and 270 × 320 × 304 mm bounds: PASS (17,586-byte STEP file in the execution workspace)

**Critical limitation:** this is a single reference envelope solid only. It contains no chassis, wheels, motors, gearboxes, battery, compute, sensors, shutter, E-stop, fasteners, materials, joints or cable paths. It is not a real component assembly, not a FreeCAD FCStd master, and not a manufacturing drawing. Do not use it for fabrication.

## 4. Calculator hardening and retest

Updated:
- `engineering/ai_home_calculations/ai_home_sizing.py`
- `engineering/ai_home_calculations/test_ai_home_sizing.py`

Changes:
- reject NaN and infinite values in positive and non-negative numeric inputs
- require integer wheel counts and valid driven/total wheel relationship
- retain efficiency validation in (0,1]
- add regression tests for NaN mass, infinite speed and fractional wheel count

Local test command: `python -m unittest -v`

Result: **9 tests PASS** (8 sizing calculator tests + 1 CadQuery envelope geometry test). An additional STEP export/re-import round-trip check also passed; this was a separate geometry check, not an additional unit test. This is software arithmetic/input validation and envelope geometry verification only. It is not motor/gearbox sizing approval, brake validation, stability validation or robot performance evidence.

## 5. GitHub branch write and read-back verification

The following four files were written to the existing engineering branch and fetched back successfully:
- `engineering/ai_home_calculations/ai_home_sizing.py`
- `engineering/ai_home_calculations/test_ai_home_sizing.py`
- `cad/reference_envelope/ai_home_envelope.py`
- `cad/reference_envelope/test_ai_home_envelope.py`

Read-back SHA values:
- sizing calculator: `8d382c51729a7646ebda743cfacf02d4e0a499e4`
- sizing tests: `4b9fe827ba5bea934f453fbf1458bfc0e78543fd`
- envelope generator: `5748bf42d9d086aea0e9bde3d3525bc108f82e15`
- envelope test: `e35136f1d444a8f7fa1380362168efff519c6e8f`

GitHub Actions push runs queried for the four write commits returned no associated workflow runs. Thus the 9/9 result above is from the local ChatGPT-side Python environment, not GitHub Actions.

## 6. Remaining closure gates

| Gate | Disposition | Evidence still required |
|---|---|---|
| Native FreeCAD assembly | HOLD | FreeCAD FCStd assembly, exact component models and editable assembly validation |
| CAD-to-BOM and production drawings | HOLD | Selected parts/materials, drawings, tolerances, inspection criteria and BOM reconciliation |
| Motor/wheel/gearbox/stopping | HOLD | Frozen operating domain, MPN datasheets, reviewed calculations and instrumented stopping tests |
| Battery/BMS/charger/electrical | HOLD | Exact pack and protection MPNs, schematics, fault/thermal/current tests and review |
| Sensor/compute MPN | HOLD | Exact models, manufacturer datasheets, interfaces, fit/power/thermal evidence |
| China-free origin/ownership | HOLD | Manufacturer/site/COO/sub-tier and beneficial ownership evidence per line |
| Physical shutter/capture inhibit | HOLD | Built mechanism, circuit isolation proof and fault-injection evidence |
| E-stop/stability/mobility | HOLD | Hardware test logs, as-built mass/CoG, controlled stability and mobility trials |

## 7. Release decision

**No production release. No procurement, factory RFQ, factory contact, deposit or fabrication authorised.**

The next engineering step is to obtain/verify exact candidate vendor components and FreeCAD-capable native CAD execution, then build the real component assembly and derive drawings/BOM from that controlled model. Unknown supplier/origin/ownership remains HOLD; no substitutes are approved by this report.
