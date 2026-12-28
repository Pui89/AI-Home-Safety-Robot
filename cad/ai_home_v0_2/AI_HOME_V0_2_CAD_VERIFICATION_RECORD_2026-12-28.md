# AI HOME v0.2 — CAD and Package Verification Record

**Date:** 2026-12-28  
**Source branch:** `founder-workstream/ai-home-concept-cad-20261228`  
**Status:** LIMITED GEOMETRY CHECK PASS / NOT A DESIGN VERIFICATION OR RELEASE

## 1. Tool and method
- OpenSCAD CLI: 2021.01.
- STL mesh inspection: Python + trimesh.
- The local test used a geometry-equivalent working copy of the checked-in SCAD source and the same v0.2 dimensions/placement parameters. The test environment could not retrieve a byte-for-byte Git checkout because outbound network access was unavailable; exact-commit CI rerun remains open.
- OpenSCAD command-line STL export completed successfully for the component-envelope geometry.

## 2. Results
| Check | Result |
|---|---|
| OpenSCAD command-line export | PASS |
| STL loads in mesh inspection | PASS |
| Watertight mesh | PASS |
| Disconnected mesh islands | 7 |
| Exported geometry bounds | 260 × 315 × 307 mm |
| Declared outer reference envelope | 260 × 315 × 334 mm |
| All exported geometry inside outer envelope | PASS |
| BOM category rows | 22 |
| BOM unique line IDs | 22 |
| Unverified BOM status | All HOLD |
| Native FreeCAD / STEP AP242 | NOT RUN / NOT RELEASED |
| 2D manufacturing drawing / GD&T | NOT RELEASED |
| CAD interference/tolerance analysis | NOT RUN |
| Mass properties / CoG / stability | NOT RUN |

The STL bounds are the exported physical placeholder geometry, not the reference envelope. The 334 mm outer-envelope reference is a background preview object and is intentionally not included in exported solids. Seven disconnected mesh islands are geometric islands, not a physical part count; multiple placeholder solids merge where the concept shows mounting/bumper contact.

## 3. Known limitations
- No exact purchased component geometry or MPN is represented.
- Wheel, battery, compute, sensor, RF and bumper dimensions are provisional packaging assumptions.
- Mesh validity does not establish mechanical feasibility, component fit, clearance, tolerances, material strength, mass, stability, thermal performance, RF performance, safety or manufacturability.
- A headless preview image could not be generated because the environment has no X server/OpenGL display. CLI mesh export succeeded.
- The checked-in validation script performs file/parameter/BOM consistency checks only; it is not a substitute for the mesh-kernel run or engineering review.

## 4. Disposition
**Continue concept development only.** Before design freeze: reconcile camera-free sensor choices with product requirements; select exact components with ZCOR-6 evidence; update geometry from official datasheets; produce native FreeCAD master and STEP AP242; produce dimensioned 2D drawings with datums/tolerances/material/process; complete structural, wheel-load, torque, braking, stability, battery, thermal and RF calculations; then independent safety and verification review.

**No manufacturing, procurement, supplier approval or safety certification is authorized by this record.**
