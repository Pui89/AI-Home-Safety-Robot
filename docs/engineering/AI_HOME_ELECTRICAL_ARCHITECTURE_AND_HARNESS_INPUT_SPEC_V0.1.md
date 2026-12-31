# AI HOME — Preliminary Electrical Architecture & Harness Input Specification

**Document ID:** PUI89-AIH-ELEC-ARCH-001  
**Revision:** 0.1  
**Status:** INTERNAL ENGINEERING PREPARATION / REQUIREMENTS ONLY / NOT A SCHEMATIC  
**Product:** AI HOME / AIH-X1-001  
**Authority:** PUI89 product design authority  
**Phase boundary:** Zero-cost, no external contact, no procurement, no assembly, no charging, no energising, no powered motion and no EVT.

## 1. Purpose and limits

This document establishes a fail-safe electrical architecture framework and the exact input data needed before a schematic, PCB or harness can be responsibly designed. It does not select a battery voltage, motor, compute board, connector, wire gauge, fuse, DC/DC converter or charger. No electrical values are to be guessed to make a schematic appear complete.

P1 remains camera-independent and has three product functions: local home/appliance-state estimation; hazard indication and sensor-health/fault detection; local dashboard/alerts with offline operation and manual override. No direct mains switching and no model-to-actuator control path are allowed. Certified life-safety devices remain independent and primary.

## 2. Functional power-domain architecture

The following is a conceptual separation only. Actual rails, protection devices, conductors and ratings remain TBD until exact component data and a controlled load budget exist.

```text
Approved battery pack + BMS (exact chemistry/voltage/current TBD)
             |
       Main protection
  (fuse / disconnect / polarity / fault protection — ratings TBD)
             |
      Protected DC distribution
       /          |           \
      /           |            \
Motor branch   Compute branch  Sensor / I-O branch
 fuse TBD      fuse TBD        fuse TBD
      |           |            |
Motor driver   DC/DC rail(s)   DC/DC / regulated sensor rail(s)
      |           |            |
Motors         Compute         Sensors / local indicators
      |
Independent hardware motor-energy / enable inhibit
through physical latching E-stop safety chain
```

The E-stop must act independently of AI inference, the operating system, network connectivity and cloud services. Its final circuit topology (power interruption versus safety-rated drive inhibit, and any contactor/relay) requires review against the selected motor driver and hazard analysis. No motor movement is authorised before that design and its physical stop behaviour are independently verified.

Compute and sensor branches should remain independently protected from motor switching noise and faults. Any requirement to keep local sensing active after a mobility E-stop must be resolved in the hazard analysis and power-domain design; do not assume a topology before the system safety review.

## 3. Electrical requirements

| ID | Requirement | Design evidence required | Current status |
|---|---|---|---|
| ELEC-001 | All user-accessible product circuits remain within an approved SELV/low-voltage architecture. | System voltage definition, insulation/spacing review, enclosure and accessible-part assessment. | REQUIREMENT ONLY |
| ELEC-002 | No direct mains switching, breaker control, lock control, gas-valve control or certified-alarm control. | Schematic and software-interface inspection. | REQUIREMENT ONLY |
| ELEC-003 | Battery chemistry, cell/pack MPN, voltage range, continuous/peak current and BMS protections are exact and traceable. | Manufacturer datasheets, cell/pack provenance, BMS fault analysis. | HOLD |
| ELEC-004 | Main and branch protection are coordinated with actual maximum continuous/peak current, wire ampacity, connector ratings and fault current. | Load budget, fuse curves/ratings, wire and connector datasheets, fault analysis. | HOLD |
| ELEC-005 | Motor energy/enable is inhibited by an independent physical E-stop safety chain. | Hardware schematic, selected driver safety interface, hazard review and measured stop test after separate approval. | NOT IMPLEMENTED |
| ELEC-006 | Compute, sensor and motor power domains have justified separation, grounding and EMC controls. | Power-tree schematic, return-current/ground plan, EMC analysis and test plan. | HOLD |
| ELEC-007 | Every connector and wire has exact MPN, current/voltage/temperature rating, gauge, insulation, pinout, retention and origin evidence. | Controlled harness BOM, manufacturer drawings/datasheets and interface inspection. | HOLD |
| ELEC-008 | Charger is explicitly compatible with the exact pack chemistry, series configuration, BMS and temperature limits. | Matched charger datasheet, charge profile, interlocks and battery safety review. | HOLD |
| ELEC-009 | Sensor supply and signal interfaces cannot silently convert disconnected, stale, invalid or out-of-range data into NORMAL/SAFE. | Interface control document, fault-injection tests and software/hardware integration evidence. | REQUIREMENT ONLY |
| ELEC-010 | Camera is not required for P1; any future camera has an opaque manual physical shutter and independent hardware capture inhibit. | Circuit, mechanical design, physical inspection and fault-injection evidence. | REQUIREMENT ONLY |
| ELEC-011 | No software/model output directly drives an actuator or bypasses deterministic safety controls. | Architecture review, interface tests and threat analysis. | REQUIREMENT ONLY |
| ELEC-012 | Charging, energisation and powered tests occur only after separate written Founder approval and prerequisite safety gates. | Signed phase-change authorization and approved controlled test procedure. | NOT AUTHORIZED |

## 4. Load-budget input register — intentionally unpopulated

No voltage, current, power or runtime value is approved until exact loads and duty cycles are known.

| Load ID | Exact component / MPN | Input voltage min/nom/max | Continuous current | Peak current + duration | Duty cycle | Startup/inrush | Datasheet/evidence | Status |
|---|---|---|---|---|---|---|---|---|
| LOAD-MOTOR-L | TBD | TBD | TBD | TBD | TBD | TBD | TBD | HOLD |
| LOAD-MOTOR-R | TBD | TBD | TBD | TBD | TBD | TBD | TBD | HOLD |
| LOAD-COMPUTE | TBD | TBD | TBD | TBD | TBD | TBD | TBD | HOLD |
| LOAD-SENSOR | TBD | TBD | TBD | TBD | TBD | TBD | TBD | HOLD |
| LOAD-COMMS | TBD | TBD | TBD | TBD | TBD | TBD | TBD | HOLD |
| LOAD-INDICATOR | TBD | TBD | TBD | TBD | TBD | TBD | TBD | HOLD |
| LOAD-DC-DC-LOSS | TBD | TBD | TBD | TBD | TBD | TBD | TBD | HOLD |

The battery energy/runtime budget must include usable energy, discharge limits, temperature, ageing, conversion losses, motor stall/transient cases, reserve policy, patrol duty cycle and charging downtime. The load budget must be calculated from exact manufacturer data and later measured. No 24 V, 25.6 V or other bus is selected by this document.

## 5. Harness and PCB design inputs

Before KiCad schematic/PCB design, create and review:
1. Power tree with every branch, fuse/protection device, wire and connector.
2. Complete connector table: manufacturer, exact MPN, pin numbering, mating part, keying, current, voltage, temperature, ingress and retention.
3. Wire table: exact manufacturer/part, conductor material, gauge, insulation, temperature, flex life, length and termination.
4. Pin-to-pin netlist and signal-level definitions; separate power, motor switching, low-level sensor and communication routing.
5. Grounding/return strategy, shielding, chassis bonding decision and EMC risk analysis.
6. PCB stack-up, copper weights, creepage/clearance, thermal dissipation, mounting and enclosure constraints after actual loads and environment are known.
7. Fuse coordination and fault-current/short-circuit analysis.
8. Design-rule checks (ERC/DRC), independent schematic/PCB review and revision-controlled manufacturing outputs.
9. Harness assembly, strain relief, bend radius, abrasion protection, service loops and inspection checkpoints.
10. Full MPN/COO/actual manufacturing site/ownership/sub-tier evidence for every electrical part.

## 6. Non-China evidence rule

Brand headquarters, distributor address or website language is not proof of COO. Each battery cell, BMS, charger, motor, motor driver, compute module, sensor, PCB assembly, connector, cable and critical sub-tier requires exact manufacturer and MPN, actual manufacturing site, actual COO, ownership/control and upstream provenance. Any unknown or unverified origin/control remains HOLD; China-origin or China-controlled dependencies are excluded.

## 7. Required next actions

- Freeze the P1 function and mobility architecture inputs without inventing exact hardware.
- Complete public primary-source research for exact candidate MPNs and manufacturer datasheets.
- Establish a defensible continuous/peak power and runtime requirement from the operating domain.
- Only then draft controlled schematics, connector schedule, harness drawing, PCB and protection calculations.
- Run ERC/DRC and independent design review.
- Preserve no-energisation/no-physical-test boundary until explicit Founder phase change.

**Current G09 disposition:** PARTIAL_REQUIREMENTS_ONLY. Architecture requirements and input templates exist; no controlled schematic, PCB, harness, load budget or electrical safety verification exists. This document does not close G09.
