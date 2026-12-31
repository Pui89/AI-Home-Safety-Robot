# AI HOME — CAD Implementation Track

**Status:** REFERENCE ENVELOPE GEOMETRY IMPLEMENTED; complete mechanical architecture and manufacturing release NOT YET VERIFIED.

## Controlled envelope
- Provisional owner target: W 270 mm × D 320 mm × H 304 mm; not validated/frozen and not an approved CAD envelope.
- Complete mass target: 4–6 kg including battery and installed hardware.
- Maximum complete mass design ceiling: 10 kg.
- Payload: TBD pending structural, traction, braking and stability calculations.
- Four-wheel indoor mobility. Motor count/layout remain TBD.
- Existing v0.1 envelope reference: 260 × 315 × 334 mm; one valid solid only. This is not a component assembly.

## CAD toolchain
- FreeCAD: master parametric mechanical assembly and drawings.
- KiCad: electrical/PCB design.
- CadQuery: scripted geometry and STEP exchange validation.
- ROS 2 + URDF/Xacro + Gazebo: mobility and collision simulation after real mass/inertia and joint data exist.
- Blender: visualization only.

## Product-specific CAD breakdown
1. Chassis, structural deck and mounting datum system.
2. Four-wheel layout, wheel/tyre interfaces, drive and support modules — exact topology TBD.
3. Motor mounts, geartrain and braking/holding provisions — specifications TBD.
4. Battery enclosure, BMS, fuse, power distribution and charging interface.
5. Compute enclosure, thermal path and service access.
6. Sensor mounts and field of view — no face identification.
7. Wiring harness, connectors, strain relief and cable routing.
8. Bumpers, guards, covers, fasteners and service panels.

## Mandatory CAD/BOM linkage
Every physical instance must map to one unique Part ID, one BOM line and one assembly-register row. Record material/grade, process, tolerances, finish, mass source, exact manufacturer/MPN for bought-out parts, origin, manufacturing site, and evidence. Repeated instances must be counted separately from unique part definitions.

## Release gates
- Preserve the controlled envelope and mass limits; do not invent payload.
- Unknown component, quantity, material, tolerance, origin or supplier = HOLD.
- China-origin hardware, sensors, compute, components and manufacturing inputs are prohibited under PUI89 policy; unknown origin = HOLD.
- Require center-of-gravity, tipping, braking, traction, pinch/crush, thermal, electrical, cybersecurity and emergency-stop reviews.
- STEP geometry pass alone is not a fit, safety or manufacturing validation.
- Export native FreeCAD, STEP AP242 where supported, 2D PDF/DXF, BOM, assembly register, electrical package and SHA-256 manifest from one controlled revision.

## Current implementation boundary
The v0.1 envelope remains reference-only. No selected/purchased/assembled/weighed/validated hardware is established; no released BOM or manufacturing drawings exist. The next CAD increment must use approved component data, not guessed internal dimensions.

## Controlled product baseline and open CAD discrepancy (2026-12-29)

Nominal target: **270 × 320 × 304 mm (W × D × H)**; complete mass target **4–6 kg**, maximum design ceiling **10 kg**, payload TBD. These are not measured prototype results. Rev X2 exported STL measures **270 × 320 × 262 mm**, 42 mm below nominal height. Resolve the discrepancy and reconcile native CAD, assembly instances and BOM before design freeze.

Area planning target: **150 m² per robot per accessible floor**, unvalidated. Each robot is assigned to one floor only; a floor may require multiple robots. Physical 50/100/150 m² trials are NOT RUN. See [controlled baseline](../../docs/AI_HOME_CONTROLLED_PRODUCT_DIMENSIONS_AND_AREA_CAPACITY_BASELINE_V1.0.md).


## Mandatory per-camera privacy hardware — CAD requirement

The controlled CAD assembly must represent a dedicated physical opaque lens cover/privacy shutter for EVERY camera. Model one dedicated cover assembly per Camera ID; do not substitute one shared cover for multiple camera apertures. Each assembly must reserve space for manual finger access, full optical occlusion, travel/end stops or detents, visible mechanical OPEN/CLOSED indication, mounting, service access and collision/clearance checks. Show the associated hardware capture/power inhibit interface in the electrical/mechanical interface register. The shutter is manual-only: no motor, servo, solenoid or powered actuator. Exact dimensions and placement remain TBD until the camera MPN/datasheet and camera layout are approved. See [Camera Privacy Shutter CAD Requirements](CAMERA_PRIVACY_SHUTTER_CAD_REQUIREMENTS.md). This is a design requirement, not evidence that geometry is already modelled or validated.
