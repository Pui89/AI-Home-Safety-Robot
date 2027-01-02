# AI HOME R04 — Drive Interface Gap Audit and Closure Plan

**Status: HOLD — two powered-wheel drive interfaces and two passive-caster mounting interfaces are not mechanically closed.**  
**Scope: concept geometry only; no product assembly or manufacturing release.**

## Verified geometry defect

The R04 Architecture A reference geometry contains four wheel envelopes, two motor/gearbox envelopes and two passive-caster mounting envelopes. Exact B-rep checks cover the two powered-wheel interfaces; separate caster checks cover the two passive-caster mount envelopes:

| Interface | Measured gap |
|---|---:|
| Motor reference envelope to corresponding wheel reference | 25.831 mm |
| Motor reference envelope to structural chassis | 43.382 mm |

The two motor bodies have no modeled shaft/output, gearbox interface, bearing support, mounting bracket, retention hardware or verified chassis load path. The two caster mount envelopes do not model a swivel bearing, fork, axle, fasteners or verified chassis load path. The 20-solid static pairwise audit can therefore pass collision/clearance checks while the drive mechanism remains mechanically disconnected.

## What the audit enforces

- A dedicated exact-B-rep drive-gap audit checks both powered motor/wheel pairs; a separate caster-interface audit checks both passive-caster mount/wheel pairs.
- The reports record motor-to-wheel and motor-to-chassis distances, caster-mount-to-wheel and caster-mount-to-chassis distances, overlap volumes, and missing shaft/bearing/fork/mount/load-path evidence.
- An open gap produces **HOLD_MECHANICAL_DRIVE_INTERFACE_NOT_MODELED**.
- Geometric contact is explicitly not treated as proof of a functional joint.
- Regression tests cover open gaps, geometric contact, volumetric intersection and invalid measurements.
- The R04 workflow runs the gap audit and regression tests after rebuilding the reference geometry.

## Why the missing geometry is not fabricated

A bracket, shaft or gearbox adapter cannot be dimensioned responsibly until an exact wheel-drive MPN and its manufacturer-controlled output interface are known. Current candidates remain research-only/HOLD. They differ in wheel diameter, voltage, module length, torque, mass and interface details. No candidate has passed exact MPN, CAD, manufacturing-site, COO, ownership/control and sub-tier provenance review.

## Required inputs to close the two powered-wheel drive interfaces

1. Exact selected drive MPN, revision and configuration.
2. Manufacturer-issued dimensioned drawing and native CAD/STEP.
3. Output shaft/gearbox geometry, key/spline/thread, bearing loads and retention limits.
4. Wheel hub interface, tire data and allowed radial/axial loads for both powered wheels; exact caster swivel/fork/bearing/axle interfaces for both passive casters.
5. Motor controller, encoder, brake, current and thermal/duty-cycle data.
6. Non-China manufacturing site, COO, legal ownership/control and relevant sub-tier/material provenance.
7. Approved chassis mounting datum, material, load cases and fastener specification.

After these are independently verified, create the real mounting/interface geometry, run swept-volume and exact-solid checks, calculate wheel loads/torque/braking/stability, update the physical BOM and instance register, then submit for independent design review.

## Gate effect

- R04 reference envelope: PASS (geometry only).
- R04 static pairwise reference geometry: PASS (geometry only).
- R04 two powered-wheel drive interfaces: HOLD.
- R04 two passive-caster swivel/fork/mount interfaces: HOLD.
- Product G01/G02/G03/G04/G05/G06/G07 and all downstream release gates: remain open.
- Physical EVT and Manufacturing Release: NOT AUTHORIZED.

**Do not add invented hardware dimensions or mark the robot assembly-ready.**
