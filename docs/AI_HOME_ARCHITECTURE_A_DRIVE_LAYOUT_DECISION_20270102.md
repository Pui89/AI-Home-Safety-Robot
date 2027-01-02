# AI HOME — Architecture A Drive Layout Decision

**Decision date:** 2027-01-02
**Status:** SELECTED FOR ENGINEERING DEVELOPMENT / NOT FROZEN / NOT FOR MANUFACTURE

## Founder-selected architecture

Preserve exactly four wheels:
- Two powered fixed wheels on one axle, with two drive motor/gearbox modules.
- Two passive caster wheels on the opposite axle.
- The current R04 reference layout places the powered axle at the rear (+Y) and passive casters at the front (-Y), with the front sensor pod at negative Y. This is a provisional CAD layout, not a frozen packaging decision.

## Corrected reference geometry

- External envelope target: 270 × 320 × 304 mm (W × D × H), still provisional.
- Four wheel reference envelopes: 80 mm diameter, two powered and two passive.
- Wheelbase: 200 mm (front-to-rear Y axis).
- Track: 240 mm (left-to-right X axis).
- Two motor/gearbox reference envelopes only.
- Two passive-caster mounting reference envelopes only.
- The earlier R04 report labelled 240 mm as wheelbase and 200 mm as track; these labels were reversed and are corrected in this revision.

## Rationale and boundary

Architecture A is expected to reduce motor/driver count, wiring, power draw, mass and control complexity relative to four powered wheels while retaining four-point support. This is a design rationale, not a validated performance conclusion. Differential-drive turning, caster shimmy, obstacle crossing, stability, braking and stopping must be calculated and physically tested.

The R04 CadQuery model contains reference envelopes only. The two drive motor bodies are not connected to wheel hubs or chassis through verified shafts, gearboxes, bearings, brackets or fasteners. The two caster mount envelopes do not represent a complete swivel fork, bearing, axle or wheel retention. Static collision/clearance PASS cannot establish a functional wheel assembly.

The URDF is a simplified kinematic reference. It does not provide motor controllers, transmissions, brakes, actuator limits, verified inertial properties or safety logic.

## Required closure before EVT

1. Exact motor/gearbox MPNs and manufacturer drawings for both powered wheels.
2. Exact passive caster MPNs and manufacturer drawings for both caster assemblies.
3. Verified chassis mounts, shafts, bearings, fasteners, retention and load paths.
4. Wheel load, torque, speed, traction, caster trail/swivel, shimmy, braking and stopping calculations.
5. Mass/CoG, tip stability, threshold and floor-transition analysis.
6. Dynamic swept-volume and tolerance analysis, FEA/load cases and physical safety review.
7. Controlled four-wheel assembly inspection and supervised physical EVT tests.

**Release rule:** keep four wheels in all CAD, BOM and documents. Do not procure, fabricate, energize or move the robot from this reference package.