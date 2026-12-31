# AI HOME Prototype 1 — Mechanical Interface and Dynamic Clearance Closure Protocol

**Document ID:** PUI89-AIH-MECH-CLOSE-001  
**Revision:** 1.0 — 31 December 2026  
**Status:** INPUT-CLOSURE METHOD — NO PRODUCTION GEOMETRY RELEASED

## 1. No-guess geometry rule

Do not invent dimensions, mounting datums, fastener counts, wheelbase, track, wheel diameter, motor count/torque, battery bay, camera position, wall thickness, clearance or mass. Missing exact datasheet or approved decision remains HOLD. Reference geometry must never be promoted to manufacturing CAD.

The 270 × 320 × 304 mm envelope and 4–6 kg target (10 kg ceiling) are constraints for future reconciliation, not evidence of internal geometry or component fit.

## 2. Input closure evidence

Each of the 13 CAD inputs requires approved requirement/owner; exact MPN or controlled interface; official dimensioned datasheet/native model and revision; material/mechanical properties; mass/CoG; electrical/thermal/harness/service interfaces; ZCOR-6 COO/site/ownership/sub-tier evidence; datums/tolerances; evidence URI/hash/reviewer/date; and updated part/assembly IDs with regression.

## 3. Interface-control set

| Interface | Required controlled data | Current |
|---|---|---|
| IF-01 WheelContactAndAxis | Wheel MPN, diameter/width, contact patch, axle, runout, bearing, floor clearance, load rating | HOLD |
| IF-02 DriveMotorMounting | Motor/gearbox/brake MPN, shaft, torque/speed, mass, thermal and fastener interface | HOLD |
| IF-03 BatteryPackEnvelope | Exact cell/pack/BMS/connector envelope, mass, service path and thermal zones | HOLD |
| IF-04 ComputeAndControl | Board/MCU dimensions, mounting, connector, power, thermal and service access | HOLD |
| IF-05 SensorMounting | Every sensor MPN, envelope, FOV, axis, calibration and harness | HOLD |
| IF-06 ServiceAccess | Actual assembly sequence, tool access, cable bend radius, removal paths and pinch review | HOLD |

## 4. Dynamic swept-volume method

Static pairwise interference is a preliminary screen only. The full model must include all actual moving wheels, shafts, gearbox, brake, suspension/steering if present; full allowed motion ranges; wheel/shaft runout; bearing play/backlash; manufacturing tolerance; structural deflection under load/impact/braking; harness movement and bend radius; thermal expansion; wear/reassembly; guards, bumpers, shutters and sensor envelopes.

For every moving pair, report swept volume, minimum separation over full configuration, tolerance allowance, residual clearance, method/version and reviewer. Unknown motion range or tolerance means NOT COMPUTABLE / HOLD. Do not substitute a generic clearance.

## 5. CAD master and exports

Require native editable FreeCAD master assembly and parts, stable datums/instances, recompute status, STEP export with independent read-back/part-count/bounds check, dimensioned 2D drawings with tolerances/materials/finishes, exploded view, assembly/service sequence, BOM-to-instance map, dynamic clearance/tolerance report and SHA-256 manifest. STL is derivative only, not master geometry.

## 6. Known envelope discrepancy

A 270 × 320 × 304 mm target and reported Rev X2 export of 270 × 320 × 262 mm differ by 42 mm in height. This remains unresolved. Do not scale, hide offsets or relax the envelope to close it. Identify authoritative source/revision, regenerate from controlled parametric source, read back and reconcile.

**Decision:** CAD input register 13/13 HOLD. No approved native FreeCAD master, production STEP/2D drawings, verified mass/CoG, dynamic swept-volume/tolerance report, FEA or physical fit. This protocol closes method only, not geometry or fabrication readiness.
