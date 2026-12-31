# AI HOME — R05 CAD Source Control and 28-Part Completeness Audit

**Document ID:** P89-HOME-CAD-AUDIT-001  
**Revision:** 1.0  
**Date:** 26 December 2026  
**Status:** AUDIT FRAMEWORK IMPLEMENTED / SOURCE GEOMETRY NOT AVAILABLE IN REPOSITORY TREE / MANUFACTURING RELEASE HOLD

## 1. Decision

The statement “R05 contains 28 parts” is treated strictly as a reported CAD-model count. It is not evidence of 28 unique part numbers, assembly instance quantities, a complete system BOM, or manufacturing readiness.

A recursive inventory of the current `main` tree of `Pui89/AI-Home-Safety-Robot` found no native CAD or neutral geometry files with extensions such as `.FCStd`, `.STEP`, `.STP`, `.IGES`, `.IGS`, `.STL`, `.3MF`, or `.SCAD`. The repository contains engineering documents and references to an R05 report, but the R05 source assembly and its 28 STEP exports are not present in the inspected default-branch tree. This is a repository-availability finding, not proof that the files do not exist elsewhere.

**Result: NOT VERIFIED.** The 28-part count cannot currently be independently enumerated, opened, recomputed, checked for interference, or reconciled to a BOM from this repository snapshot.

## 2. Required distinctions

The audit must separately count and reconcile:

1. Native editable CAD documents and linked external references.
2. Unique part definitions / part numbers.
3. Assembly instances and quantities.
4. Subassemblies and their parent-child relationships.
5. Purchased components and supplier-defined manufacturer part numbers.
6. Required but unmodelled items (wiring, connectors, fasteners, electronics, sensors, power, guards, labels, etc.).
7. Manufacturing process inputs, fixtures, tooling and inspection equipment.
8. Software, firmware, configuration and test assets (not physical BOM items, but controlled product deliverables).

Never infer a physical part from a rendering, a drawing label, a document paragraph or a visually separate solid without checking its design intent and assembly context.

## 3. Master CAD authority

- **Primary mechanical CAD:** FreeCAD, official stable release 26.3 as of 26 December 2026.
- **Native master:** `.FCStd` with fully linked source dependencies and controlled revision.
- **Neutral solid exchange:** STEP AP242 preferred where the receiving workflow supports it; preserve native source as the design authority.
- **Drawings:** controlled 2D PDF plus editable DXF where appropriate; include units, datums, dimensions, tolerances, material, finish, revision and approval state.
- **Mesh formats:** STL/3MF only for mesh/printing workflows; never substitute them for native parametric source or STEP solids.
- **Electronics CAD:** KiCad for schematics and PCB; keep electrical BOM and harness documentation linked to the system BOM.
- **Scripted geometry:** OpenSCAD/CadQuery may support reproducible parametric subcomponents, but do not create a second uncontrolled master assembly.
- **Visualization:** Blender is for presentation/rendering, not dimensional manufacturing authority.
- **Simulation:** FreeCAD FEM with supported Gmsh/CalculiX workflows may support structural analysis; results require mesh convergence, reviewed loads/constraints/materials and engineering interpretation.

FreeCAD official download and release notes:
- https://www.freecad.org/download/
- https://www.freecad.org/releases/26-3/

## 4. Controlled CAD rules

- Units: millimetres, degrees, kilograms; state units explicitly in every export.
- Establish global origin, base plane, centreline, wheel/contact plane and named interface datums.
- Record the provisional owner target in the parameter sheet: width 270 mm, depth 320 mm, height 304 mm. This target is not locked, validated or approved as a CAD envelope; retain Design Freeze HOLD until packaging and verification evidence is accepted.
- Complete robot mass target: 4–6 kg including battery and installed hardware; 10 kg is the maximum design ceiling, not the target.
- Payload: TBD pending calculations and controlled tests.
- Fully constrain critical sketches; use named parameters/expressions for controlled dimensions.
- Use stable, unique part IDs and revision identifiers; no duplicate IDs.
- Define material, process, tolerance, finish, critical-to-quality characteristics and inspection method for every released manufactured part.
- Record material density and source evidence before using CAD mass properties. Unknown material/density means mass is not verified.
- Run recompute, geometry validity, interference/clearance, assembly constraints, mass/CoG/inertia, accessibility/serviceability and drawing-to-model checks.
- Export STEP and drawings from the same controlled revision; calculate SHA-256 for each released artifact.
- Preserve change history and a review record. Never overwrite a released revision without change control.

## 5. CAD-to-BOM audit schema

Each row in `AI_HOME_R05_CAD_BOM_AUDIT_TEMPLATE.csv` represents a candidate audit record, not a claim that a component exists. Use one row per unique part definition and a separate instance/quantity register for assembly occurrences. Add rows only from source evidence.

Required fields include:
- CAD document, object/label, persistent object ID and revision;
- unique part ID, parent assembly, instance path and quantity;
- function/category and make/buy classification;
- material, density, process, tolerance, finish and mass source;
- bounding dimensions, interface/datum references and drawing number;
- BOM line ID, manufacturer, exact MPN, manufacturing site and origin evidence;
- rights/licence where software, firmware, model or data is involved;
- validation state, gap, disposition, reviewer and evidence hash.

## 6. System completeness coverage (categories, not invented parts)

| Category | Coverage required | Current state |
|---|---|---|
| Structure / enclosure | Chassis, panels, mounts, guards, access and service features | OPEN — source audit blocked |
| Mobility | Wheels, drive, supports, transmissions, bearings, braking/stop interfaces | OPEN — architecture not frozen |
| Fasteners / retention | Screws, nuts, inserts, clips, adhesives, strain relief | OPEN — not enumerated |
| Power / battery | Cells/pack, BMS, charger, disconnect, protection, distribution, regulators | OPEN — no approved selections |
| Electrical / control | MCU, compute, PCB, drivers, connectors, wiring, harness | OPEN — no released schematics/BOM |
| Perception / sensors | Each justified modality, mount, cable, calibration artifact | OPEN — candidate catalogue only |
| Safety | E-stop, motor inhibit, watchdog, guards, independent interlocks | OPEN — design/test evidence required |
| Thermal | Heat sources, ventilation, thermal interfaces, sensors | OPEN — calculations required |
| HMI / privacy | Buttons, indicators, audio, physical camera shutter/inhibit | OPEN — detailed interfaces required |
| Software / firmware | Drivers, ROS 2 packages, configs, model/runtime versions, update/recovery | OPEN — software deliverables register required |
| Manufacturing | Materials, processes, fixtures, tooling, work instructions, inspection | OPEN — no release package |
| Verification | Calibration, test fixtures, instruments, procedures, acceptance records | OPEN — test equipment and procedures not released |
| Packaging / service | Labels, packaging, manuals, spares, repair and end-of-life | OPEN — not defined |

## 7. Required intake package before audit execution

The source owner must place the following under a controlled repository path (or provide equivalent accessible source artifacts):

- Native R05 assembly file and every linked native part file.
- All 28 STEP exports and any source drawings.
- R05 export/report manifest, original revision/date and export settings.
- Existing BOM and part/instance list, if any.
- Material assignments and density evidence.
- Coordinate-system and interface/datum definitions.
- Known changes, suppressed/hidden objects and external references.
- SHA-256 manifest for all source files.

After intake, run [the STEP geometry inventory tool](../tools/ai_home_step_geometry_inventory.py) over the STEP export set. The tool records SHA-256, import status, solid count, validity, volume, bounding dimensions and centre coordinates. A synthetic test STEP generated in the ChatGPT execution environment with CadQuery 2.8.0 imported successfully and returned one valid solid, 6,000 mm³ volume and a 10 × 20 × 30 mm bounding box. This validates only the inventory script on a synthetic test object; it does not validate R05. Then open and recompute the native assembly in the pinned FreeCAD release, enumerate bodies/links/instances, compare each STEP solid against its native source, check geometry validity and interferences, calculate mass properties only with evidenced materials, and reconcile all physical/system categories to a controlled BOM.

## 8. Release gate

The R05 design remains **REFERENCE ONLY / NOT FOR MANUFACTURE** until:
- source files are complete and revision-controlled;
- geometry and assembly audit passes;
- the full physical BOM and unmodelled-required-items register are reconciled;
- drawings, tolerances, materials and processes are defined;
- power, mobility, sensor and safety interfaces are reviewed;
- supplier/manufacturer/origin/ownership evidence passes PUI89 policy;
- test and inspection plans have measurable acceptance criteria;
- independent engineering review approves the prototype release package.

A missing source file, unknown material, unknown quantity, conflicting interface or unverified origin is OPEN/HOLD, not an assumed pass.


---

**Geometry control — GEO-DCN-001:** Owner target W 270 × D 320 × H 304 mm is provisional and not validated/frozen. Historical R05 W 260 × D 315 × H 334 mm is reference-only and not for manufacture. Native CAD reconciliation, packaging/clearance, mass/CG review and Founder Design Freeze remain HOLD. See `docs/AI_HOME_GEOMETRY_BASELINE_DECISION_GEO-DCN-001.md`.


## Geometry baseline reconciliation — GEO-DCN-001

The owner-defined target is W 270 × D 320 × H 304 mm (provisional, not validated or frozen). Historical R05 measures W 260 × D 315 × H 334 mm, i.e. 10 mm narrower, 5 mm shallower and 30 mm taller. R05 remains reference-only and must not be manufactured. Native CAD source, assembly tree, STEP reconciliation, fit/clearance, mass properties and Founder Design Freeze remain HOLD. See [GEO-DCN-001](AI_HOME_GEOMETRY_BASELINE_DECISION_GEO-DCN-001.md).
