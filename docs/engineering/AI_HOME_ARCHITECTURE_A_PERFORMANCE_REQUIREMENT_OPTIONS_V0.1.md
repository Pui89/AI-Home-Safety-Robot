# AI HOME — Architecture A Performance Requirement Options

**Document ID:** PUI89-AIH-REQ-OPT-001  
**Revision:** 0.1  
**Date:** 2 January 2027  
**Applies to:** AIH-X1-001 / Rev X1 / Architecture A  
**Status:** PRELIMINARY ENGINEERING OPTIONS — FOUNDER DECISIONS PENDING

## 1. Purpose

The current product baseline defines the 270 × 320 × 304 mm envelope target and approximately 6 kg complete-mass target (10 kg maximum design ceiling), but does not freeze several measurable mobility and runtime requirements.

This document presents preliminary options so that engineering can quantify their effect on Architecture A: two powered fixed wheels plus two passive casters. Architecture B remains the four-powered-wheel backup comparison.

The values below are **engineering discussion ranges only**. They are not approved product requirements, measured performance, regulatory limits or supplier specifications. Do not use them to select or purchase components until the Founder approves the applicable targets and the calculations are updated.

## 2. Preliminary Founder decision table

| Requirement | Option 1 — Conservative | Option 2 — Balanced | Option 3 — Higher capability | Preliminary engineering recommendation |
|---|---|---|---|---|
| Maximum indoor speed | 0.15–0.20 m/s | 0.20–0.30 m/s | 0.30–0.50 m/s | Start calculations around 0.20–0.25 m/s; validate stopping, obstacle response, noise and navigation before freezing. |
| Floor threshold / transition | 5 mm | 10 mm | 15 mm | Use 10 mm as an initial design-study case; keep 15 mm as a stretch case requiring wheel/caster and stability evidence. |
| Continuous floor slope | 0–2° | Up to 3° | Up to 5° | Use 3° as a preliminary design-study case; do not claim capability until traction, braking, tipping and thermal tests pass. |
| Nominal operating runtime | 2 hours | 4 hours | 6 hours | Use 4 hours for the first battery-energy trade study; 6 hours is a stretch case with mass, volume, charge-time and thermal penalties. |
| External payload | 0 kg | 0.5 kg | 1.0 kg | Keep 0 kg as the baseline unless a carrying function is explicitly approved; payload increases mass, wheel load, torque and stopping demand. |
| Floor surface | Hard, level floors | Hard floors + low-pile carpet | Hard floors + low-pile carpet + selected transitions | Design first for tile, vinyl and wood; include low-pile carpet as a controlled test surface. High-pile rugs and loose cables remain explicit obstacle cases, not guaranteed traversal. |
| Turning behaviour | Wide controlled turn | Differential pivot / near-zero-radius turn | Repeated pivot turns across all approved surfaces | Evaluate pivot turning for Architecture A, but confirm caster swivel, tire scrub, current, floor marking and stability before adopting a requirement. |

## 3. Engineering consequences by requirement

### 3.1 Speed

Higher speed increases kinetic energy, stopping distance, collision consequence, sensor/control latency sensitivity, motor power and noise. The stopping requirement must be calculated and then physically measured at the maximum approved speed, maximum approved mass/load, representative floor surfaces and worst credible battery state.

Use the relationship:

`d_total = v × t_latency + v² / (2 × a_min) + d_margin`

where latency, minimum deceleration and margin must be established from the actual control chain, drive/brake design, floor friction and physical tests. Do not invent these inputs.

### 3.2 Threshold crossing

Threshold performance depends on wheel radius, caster diameter and trail, approach angle, chassis ground clearance, wheelbase, centre of gravity, motor torque, traction, contact geometry and the transition profile. A single nominal height is insufficient: define sharp-edge and rounded-transition cases, approach direction, speed and load.

A 15 mm target may require larger wheels/casters and more torque, potentially conflicting with the compact envelope and 6 kg mass target. It remains a stretch case until modelled.

### 3.3 Slope and stopping

Slope capability must be assessed in both uphill traction and downhill stopping/holding directions. The system must not rely on AI perception as the sole stopping mechanism. The independent motor-disable and E-stop architecture, safe-state behaviour, restart interlock and any brake/holding mechanism must be defined before powered testing.

### 3.4 Runtime and battery

Runtime is driven by measured or evidence-supported average power, peak load, battery usable energy, conversion losses, reserve policy, temperature, ageing and duty cycle. The 4-hour option is a planning input only. A 6-hour option may increase battery mass and volume and could conflict with the complete-mass target. No battery chemistry, capacity, cell count or BMS is selected by this document.

### 3.5 Payload

The product has no approved payload requirement in the current baseline. If no carrying function is approved, do not add a payload shelf or design allowance that consumes mass and volume. If payload is required, specify its location, maximum mass, centre of gravity, restraint and whether the robot must still meet speed, threshold, slope and stopping requirements at that load.

### 3.6 Surfaces and turning

Architecture A uses two powered fixed wheels and two passive casters. Turning behaviour therefore depends on caster swivel response, trail, wheel scrub, surface friction, wheel compliance and the distribution of load between the powered wheels and casters. Validate tile, vinyl, wood and low-pile carpet separately. Do not infer performance from static CAD or a kinematic sketch.

## 4. Required calculations after Founder targets are approved

1. Per-wheel static and dynamic load distribution from the approved mass/CoG and geometry.
2. Required wheel torque and speed for level travel, acceleration, slope and threshold cases.
3. Available traction and slip margin on each approved floor surface.
4. Differential-turn current, scrub torque and motor thermal duty.
5. Caster swivel envelope, trail, snag risk and dynamic clearance.
6. Braking / motor-disable / E-stop response and stopping-distance budget.
7. Tipping margin and support-polygon assessment during threshold crossing, turning and slope operation.
8. Battery energy and runtime estimate using verified component power data and a defined duty cycle.
9. Complete mass and centre-of-gravity budget against the 6 kg target and 10 kg ceiling.
10. Tolerance, serviceability and harness-clearance review.

All results must identify input sources, units, assumptions, uncertainty and verification method. Calculations and simulations do not replace physical EVT tests.

## 5. Founder decisions still pending

- Maximum operating speed.
- Threshold height and profile to be supported.
- Maximum continuous slope and any short-duration grade.
- Required nominal runtime and reserve policy.
- Whether Prototype 1 has any external payload function.
- Approved floor surfaces and excluded surfaces.
- Required turning behaviour and acceptable floor marking.
- Measurable stopping-distance / safe-stop acceptance criteria.

Until these are approved, use option ranges for sensitivity analysis only. The engineering team must not silently select one value or claim the product meets it.

## 6. Release boundary

This options document does not approve component selection, CAD freeze, procurement, fabrication, energization, movement testing or EVT. Architecture A remains SELECTED FOR DEVELOPMENT / ENGINEERING HOLD. Architecture B remains BACKUP COMPARISON ONLY.
