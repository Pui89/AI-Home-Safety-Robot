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


## Mandatory per-camera privacy CAD rule

Every camera in the AI HOME assembly must have its own dedicated opaque manual lens cover. A shared shutter is not an acceptable substitute. Each camera also requires a hardware capture/power inhibit that cannot be overridden by software. Add a dedicated shutter component for each Camera ID to the controlled assembly and maintain the Camera ID → lens → shutter → inhibit-channel → verification mapping. Include manual access, full aperture coverage, stops/detents, mechanical state indication, mounting, service clearance and collision checks. Exact geometry remains TBD until camera models and positions are controlled. No CAD implementation or physical test is claimed by this requirement alone.
