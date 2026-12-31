# PUI89 AI HOME — Global Design Baseline

**Status:** Engineering concept / EVT design iteration. **Not a manufacturing release.**  
**Single external envelope:** **270 W × 320 D × 304 H mm**. The authoritative numeric source is `cad/AI_HOME_MASTER_ENVELOPE.json` (`AIH-ENV-270-320-304`); this generator reads and checks against that file.

## Design intent
Compact home, office and facility patrol/assistance robot for development on hard floors, smooth floors, low-pile carpet and modest indoor transitions. Wet, oily, icy, loose, deep-soft, outdoor and stair environments are not approved operating environments without separate hazard analysis and physical validation.

## Current CAD geometry
- Exact outer envelope: 270 × 320 × 304 mm.
- Four 80 mm diameter wheel reference envelopes; wheel centres X=±120, Y=±100 mm; wheelbase 240 mm, track 200 mm.
- Static chassis underside Z=58 mm; nominal ground clearance 58 mm in this simplified CAD model.
- Central chassis plate 180 × 110 × 8 mm; lower tray 160 × 100 mm.
- Battery reference envelope 130 × 75 × 45 mm; compute reference envelope 100 × 80 × 30 mm.
- Motor envelopes repositioned inboard and above the wheel envelope. Exact motors, gearboxes, shafts, bearings, mounts and load paths remain TBD.
- Body shell narrowed to 244 mm; front sensor pod lowered and moved to clear the bumper.

## Mobility architecture to develop
1. Four independently controlled geared wheel drives (4WD differential/skid-steer concept), with encoder feedback and current monitoring per drive.
2. Replaceable, non-marking high-grip elastomer tires; tread, compound, hardness, wear and floor compatibility require supplier and test evidence.
3. Add independent compliant wheel suspension (short-travel swing-arm or equivalent with replaceable elastomer spring/damper). **Suspension is not modelled in this revision.** Fixed-wheel CAD cannot establish wheel contact on uneven floors.
4. Add IMU-based tilt/impact detection, wheel-slip detection, controlled acceleration/deceleration, precision mode and safe stop on traction loss.
5. Keep battery and heavy modules low and central; calculate real centre of gravity only after exact component masses and positions are selected.
6. Protect wheel wells and moving joints from hair, fibres, dust and liquid splash; use removable guards and serviceable covers. No ingress-protection rating is claimed.

## Recovery and durability requirements
- Replaceable wheel/tire, motor/gearbox, bumper, sensor pod and battery modules; keyed connectors and documented isolation procedure.
- Mechanical recovery/tow points attached to the structural chassis, not the decorative shell; tow-load design and proof test still required.
- Bumper energy absorption, impact/drop resistance, tip stability, thermal management, battery protection and emergency-stop reachability require analysis and physical tests.
- Service access must not require removal of structural members; cable routing, strain relief, bend radius and pinch-point guards must be included in the next CAD iteration.

## Pairwise CAD verification
The static B-rep audit evaluates all **190 unique pairs** among 20 exported STEP solids. The local run found **zero volumetric intersections**, **zero non-contact clearances below 3.0 mm**, and a minimum non-contact surface distance of **3.22 mm**. Four zero-gap pairs are declared mating/seating interfaces (chassis/tray, tray/battery envelope, shell/top cover, top cover/E-stop). Fasteners, seals and tolerance stacks are not modelled.

## Release gates still open
- Model and audit suspension, motor mounts, wheel bearings/shafts, fasteners, harnesses, guards and service access.
- Perform swept-volume collision checks for wheel rotation, suspension travel, bumper deflection and module removal.
- Select exact non-China-origin components and verify manufacturer, part number, material, COO, lifecycle and datasheets.
- Calculate mass, centre of gravity, wheel loads, torque, speed, braking distance, gradeability, obstacle capability and thermal limits.
- Run FEA, tolerance analysis, battery safety and hazard/risk analysis; perform physical EVT on representative surfaces.
- Verify destination-market regulatory requirements before commercial launch claims.

**Decision:** CAD envelope and static pairwise geometry gates PASS for this concept iteration. Mobility performance, durability, safety, environmental robustness and manufacturing readiness remain **NOT VERIFIED / HOLD**.
