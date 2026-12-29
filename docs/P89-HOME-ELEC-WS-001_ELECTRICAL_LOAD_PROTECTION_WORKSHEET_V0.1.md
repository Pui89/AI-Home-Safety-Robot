# AI HOME — Electrical Load and Protection Sizing Worksheet

**Document ID:** P89-HOME-ELEC-WS-001  
**Revision:** 0.1 — blank input-controlled worksheet  
**Status:** HOLD — no battery or protection MPN selected

## 1. Load schedule

Populate one row for every exact electrical load using manufacturer datasheets and later bench measurements. Do not enter guessed currents as approved values.

| Branch / load | Manufacturer + exact MPN | V min/nom/max | Continuous A | Peak A + duration | Duty factor | Startup/stall A | Datasheet | Measured profile |
|---|---|---:|---:|---:|---:|---:|---|---|
| Left drive motor + driver | TBD | TBD | TBD | TBD | TBD | TBD | HOLD | HOLD |
| Right drive motor + driver | TBD | TBD | TBD | TBD | TBD | TBD | HOLD | HOLD |
| Main compute | TBD | TBD | TBD | TBD | TBD | TBD | HOLD | HOLD |
| Safety controller | TBD | TBD | TBD | TBD | TBD | TBD | HOLD | HOLD |
| LiDAR | TBD | TBD | TBD | TBD | TBD | TBD | HOLD | HOLD |
| Camera/depth module (if fitted) | TBD | TBD | TBD | TBD | TBD | TBD | HOLD | HOLD |
| Radar / ToF / ultrasonic | TBD | TBD | TBD | TBD | TBD | TBD | HOLD | HOLD |
| Encoders / IMU / cliff / bumper | TBD | TBD | TBD | TBD | TBD | TBD | HOLD | HOLD |
| Cooling / fans | TBD | TBD | TBD | TBD | TBD | TBD | HOLD | HOLD |
| Indicators / auxiliaries | TBD | TBD | TBD | TBD | TBD | TBD | HOLD | HOLD |

## 2. Calculations required

For each rail:
- Continuous current = sum of coincident continuous branch current at minimum rail voltage.
- Peak current = credible simultaneous transient load, including motor acceleration and compute/sensor startup.
- Energy (Wh) = sum of measured load power × measured duty fraction × time in hours.
- First-pass capacity (Ah) = energy (Wh) / [nominal pack voltage × usable depth-of-discharge × conversion efficiency], then add explicit ageing, temperature and reserve allowances.
- Voltage drop = branch current × round-trip conductor resistance; verify at minimum pack voltage and peak load.
- Conductor ampacity and insulation must be checked for ambient temperature, bundling, enclosure and protection device.
- Fuse selection must coordinate normal inrush, conductor ampacity, DC voltage, interrupt rating, pack prospective fault current and downstream device limits. Never size a fuse from normal current alone.
- BMS must support cell chemistry, series count, continuous/peak current, temperature sensors, balancing, over/under-voltage, overcurrent, short circuit and charge/discharge limits.
- Charger must be approved for the exact cell chemistry/series configuration and pack manufacturer's charge profile.

## 3. Required protection architecture

Battery → source-adjacent pack fuse → service disconnect → protected distribution branches. Separate motor power from logic/sensor rails using appropriate conversion and branch protection. Safety controller and E-stop motor inhibit must not depend on the main AI compute or network. Charging connector/interlock must prevent drive operation while connected. Camera capture inhibit is a separate hardware path.

Exact topology, isolation, grounding, creepage/clearance, connector and protective-device ratings require a qualified electrical design review after the battery and loads are selected.

## 4. Evidence required before energisation

- approved system schematic and wire schedule
- exact battery cell/pack, BMS, charger, fuse, disconnect, DC/DC, connectors and cable MPNs
- manufacturer datasheets and permitted operating envelope
- pack-level protection thresholds and fault-current capability
- manufacturer and actual manufacturing site, COO, ownership/control, critical sub-tier evidence
- thermal analysis and instrumented thermal test plan
- polarity, insulation, continuity, protective-earth/bonding where applicable, short-circuit and fault-injection review
- charge interlock and E-stop hardware test
- signed design review and controlled revision

**No pack voltage, chemistry, capacity, fuse or charger is approved by this worksheet. Do not energise an assembled prototype until this gate is signed.**
