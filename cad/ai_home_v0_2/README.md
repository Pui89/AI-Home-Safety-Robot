# AI HOME CAD input-closure track v0.2

**Purpose:** Convert the current envelope-only CAD into a traceable part-level design without inventing internal dimensions or component specifications.

## Controlled geometry
- Provisional owner target: W 270 × D 320 × H 304 mm; not validated, not frozen and not approved for manufacture.
- Historical R05 reference: W 260 × D 315 × H 334 mm; reference-only, not for manufacture.
- Rev X1 target-envelope smoke test: `../ai_home_rev_x1_reference/`; one envelope solid only, no physical components. See GEO-DCN-001.
- Global coordinates: X = width, Y = depth, Z = height; origin at plan centre on floor datum.
- Complete robot mass target: 4–6 kg; maximum complete mass ceiling: 10 kg; payload remains TBD.
- Four-wheel indoor mobility; exact drive/support topology remains TBD.
- No face identification. Manual camera shutter and independent hardware capture inhibit are required by the current safety specification.

## v0.2 implementation
- `CAD_INPUT_CLOSURE_REGISTER.csv` enumerates the minimum evidence required before each subsystem can become parametric part geometry.
- `validate_cad_release_inputs.py` audits the live master BOM and assembly-instance register. It blocks release when rows remain placeholders, values are TBD, quantities are not verified, or sourcing traceability is incomplete.
- The validator is a gate/checking tool, not a CAD generator and not evidence that any component has been selected.

## Build sequence
1. Close approved product requirements and ODD.
2. Approve wheel/drive topology and component candidates with exact non-China origin evidence.
3. Freeze interfaces and datums from official datasheets and calculations.
4. Create unique part definitions and installed instances in FreeCAD.
5. Reconcile complete BOM and assembly register.
6. Run fit/interference/tolerance, mass/CoG, stability, thermal and safety analyses.
7. Release drawings and assembly instructions only after evidence review.

## Current result
**STOP / HOLD.** The repository currently contains an external reference envelope, not physical component geometry. The input register is intentionally HOLD. No complete assembly, validated BOM, released manufacturing drawings, prototype or production readiness is claimed.

## Controlled product baseline and open CAD discrepancy

Nominal target: **270 × 320 × 304 mm (W × D × H)**; complete mass target **4–6 kg**, maximum design ceiling **10 kg**, payload TBD. These are not measured results. Rev X2 exported STL is **270 × 320 × 262 mm**, 42 mm below nominal height; resolve and re-export before design freeze. No physical-component assembly, validated BOM or manufacturing release is established.

Area planning target: **150 m² per robot per accessible floor**. Each robot is assigned to one floor only; one floor may require multiple robots. This is unvalidated planning arithmetic; physical 50/100/150 m² trials are NOT RUN. See [controlled baseline](../../docs/AI_HOME_CONTROLLED_PRODUCT_DIMENSIONS_AND_AREA_CAPACITY_BASELINE_V1.0.md) and [pre-EVT gate review](../../docs/AI_HOME_PRE_EVT_INTEGRATED_ENGINEERING_GATE_REVIEW_2026-12-29.md).


## Release artifact inventory

Run:

```bash
python cad/ai_home_v0_2/audit_cad_release_artifacts.py
```

Exit code 2 and status `HOLD` mean one or more required factory-release artifact categories are absent. Even when all files are present, the tool reports only `PRESENT_REQUIRES_TECHNICAL_VALIDATION`; it does not approve CAD, electrical design, suppliers, manufacturing or EVT.


## Founder mobility decision — 2 January 2027

Architecture A is selected as the primary engineering-development candidate: **two powered fixed wheels + two passive casters**. Architecture B (four powered wheels) is retained as backup comparison only. Preserve exactly four wheel-position IDs: WHL-FL, WHL-FR, WHL-RL and WHL-RR. This is not a production design freeze. Powered axle orientation, wheel/caster coordinates, component dimensions, interfaces, load calculations and dynamic clearance remain HOLD. The legacy R04 four-motor reference is not the selected Architecture A layout.

See [Founder Drive Architecture Decision](../../docs/engineering/AI_HOME_FOUNDER_DRIVE_ARCHITECTURE_DECISION_20270102.md). Do not purchase, fabricate, energize or perform motion tests on this decision alone.
