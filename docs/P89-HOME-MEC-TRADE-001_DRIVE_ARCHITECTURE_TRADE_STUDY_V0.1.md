# AI HOME — Drive Architecture Trade Study and Preliminary Sizing Note

**Document ID:** P89-HOME-MEC-TRADE-001  
**Revision:** 0.1 — preliminary, no architecture selected  
**Date:** 29 December 2026  
**Status:** ENGINEERING STUDY — HOLD

## 1. Design basis used

This study uses the proposal in P89-HOME-DB-001 only as a provisional scenario:
- mass calculation point 6.0 kg (not measured; payload allowance not approved)
- four-wheel indoor platform
- dry hard floor
- maximum speed 0.30 m/s
- acceleration 0.20 m/s²
- continuous grade 5%
- rolling resistance coefficient 0.02 as an illustrative sensitivity input only, not a measured floor value
- wheel radius 50 mm as an illustrative geometry input only, not a selected wheel
- drivetrain efficiency 0.80 and design factor 1.50 as screening assumptions only

No component, wheel size, topology or performance is selected by these assumptions.

## 2. Layout options

### Option A — two driven wheels + two passive support wheels
Potential advantages: fewer motors/drivers, simpler independent differential steering, lower electrical load and fewer drive components.
Risks: support-wheel caster dynamics, scrub/caster flutter, reduced traction on uneven transitions, dependence on caster geometry and loaded wheel reactions; motor/drive fault may produce asymmetric motion unless hardware safe-state is well designed.
Packaging: two drive modules, two caster/support modules; wheelbase/track and caster trail need a real stability and manoeuvrability study.

### Option B — four driven wheels
Potential advantages: more drive-force distribution, no passive caster trail, potential redundancy if independently controlled and appropriately fault-managed.
Risks: four motors/drivers increase mass, cost, wiring, current and thermal load; wheel-speed coordination and turning scrub can increase floor force and current; independent wheel torque can destabilise the robot if control/fault handling is not safety reviewed.
Packaging: four drive modules and associated motor drivers/encoders; more demanding thermal and electrical design.

### Decision matrix

| Criterion | Option A: 2 drive + 2 support | Option B: 4 drive |
|---|---|---|
| Motor/driver count | Lower | Higher |
| Electrical/thermal burden | Lower expected | Higher expected |
| Turning control | Differential drive; caster dynamics | Requires coordinated wheel control |
| Turning scrub | Caster and tyre scrub possible | Four-wheel scrub can be significant |
| Fault behaviour | Must prevent asymmetric drive | Must handle single/multiple drive faults |
| Packaging | Caster trail and swivel clearance | Motor/gearbox volume at all corners |
| Mass/cost | Potentially lower | Potentially higher |
| Traction | Depends on driven axle load | More driven contact points, but load distribution matters |
| Current disposition | Candidate only | Candidate only |

No option is approved. GPT recommendation for the first prototype is to investigate Option A first as the lower-complexity baseline, while keeping Option B as a comparator. This is a recommendation for a trade study, not a frozen architecture. It must be checked against turning radius, caster geometry, support polygon, wheel loading, fault-stop behaviour and packaging.

## 3. Illustrative first-order screening calculation

Using the illustrative assumptions in Section 1:

- Grade force = 6 × 9.80665 × 0.05 = 2.942 N
- Rolling resistance = 0.02 × 6 × 9.80665 = 1.177 N
- Acceleration force = 6 × 0.20 = 1.200 N
- Total first-order tractive force = 5.319 N
- Total wheel torque at 50 mm radius = 0.266 N·m
- Wheel speed at 0.30 m/s and 50 mm radius = 57.3 rpm
- Mechanical power at 0.30 m/s = 1.596 W
- With 1.50 factor and 0.80 efficiency, estimated aggregate motor input = 2.99 W
- If two driven wheels share torque equally, indicative output torque per driven wheel = 0.249 N·m

These low figures are idealised steady-state screening outputs and must not be mistaken for a motor rating. They omit turning scrub, caster losses, obstacle impact, start-up/stall current, wheel unloading, motor thermal duty, gearbox losses across speed, battery sag, controller transients, traction saturation and braking architecture. A motor cannot be selected from this number alone.

## 4. Required component evidence before motor shortlist

For each motor/gearbox/wheel candidate:
- exact legal manufacturer, MPN, revision and official datasheet
- continuous and peak torque versus speed, rated voltage, current, stall current and thermal duty
- gearbox ratio, efficiency map, backlash, allowable radial/axial shaft load, life and lubrication
- wheel diameter, tread material, hardness, load rating, hub/bore, friction evidence and manufacturing origin
- encoder resolution and fault diagnostics
- brake or power-loss behaviour; whether a separate brake is needed
- vendor STEP and dimensioned mounting drawing
- component mass and centre of mass
- actual manufacturing site, COO, sub-tier and beneficial ownership/control evidence

## 5. Next decision gate

Before selecting topology, create two parametric packaging layouts with actual candidate component envelopes, compute support polygon and wheel reactions, test turning swept envelope, service access, cable routing and mass/CoG. Then review fault behaviour and stopping architecture. No vendor part is approved until the origin/ownership register and manufacturer datasheet are complete.
