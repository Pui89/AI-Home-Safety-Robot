# AI HOME Prototype 1 — Power, Battery, Charging and Thermal Architecture

**Document ID:** PUI89-AIH-PWR-ARCH-001  
**Revision:** 1.0 — 31 December 2026  
**Status:** FUNCTIONAL ARCHITECTURE — RATINGS / CHEMISTRY / PARTS NOT FROZEN

## 1. Design boundary

This defines functional power domains and safety interfaces only. It does not select chemistry, cell count, series/parallel topology, voltage, current, fuse, connector, BMS, charger or thermal thresholds. Values require exact approved MPN datasheets, load budgets, fault analysis and qualified review. No battery procurement, assembly, charging, energising or abuse test is authorized in the Zero-Cost phase.

## 2. Functional power domains

| Domain | Loads | Required protection / monitoring | Status |
|---|---|---|---|
| PWR-01 Energy source | Qualified pack and internal protection | Traceable cells, BMS, fuse, pack thermal sensing | HOLD |
| PWR-02 Charge path | Dock/input, charger, contacts and BMS charge path | Interlock, polarity, reverse-current, contact-fault and independent cutoff | HOLD |
| PWR-03 Drive | Motor drivers, motors and brake/hold | Independent E-stop/drive inhibit, overcurrent/short, stall and thermal monitoring | HOLD |
| PWR-04 Compute | Main compute, storage and control | Coordinated DC conversion, brownout detection, controlled shutdown and watchdog | HOLD |
| PWR-05 Sensors | Safety/environment/motion/camera sensors | Protected branches; per-camera power/inhibit; brownout and invalid-state reporting | HOLD |
| PWR-06 Auxiliary | Indicators, UI and optional peripherals | Current-limited branch; no safety authority | HOLD |

The final schematic must ensure a fault on a non-safety branch cannot silently defeat the independent safety path.

## 3. Battery and BMS requirements

Document exact cell manufacturer/MPN/revision/chemistry/format, voltage and current limits, capacity, temperature range, lifecycle, cell series/parallel arrangement, pack limits, short-circuit characteristics, thermal propagation, pack mass/envelope, cell-level sensing, balancing, open-wire detection, overcharge/discharge, overcurrent, short-circuit, overtemperature, communications faults, safe-state behaviour, independent protection, fuse coordination, enclosure/venting and serviceability.

For every cell and protection component require exact lot COO, cell fabrication site, pack assembly site, ownership/control and sub-tier provenance. No chemistry or topology is assumed. IEC 62133-2 and IEC 62619 remain alternative applicability candidates pending product/battery classification; they are not interchangeable and neither is a blanket compliance claim.

## 4. Charging and dock interlocks

Charging is denied unless charger, pack/BMS, polarity, dock presence, contact condition, temperature and charge permission agree. Unknown, stale, conflicting or disconnected state denies charge.

Fault cases include reverse polarity, bridged/contaminated contacts, partial insertion, conductive foreign object, charger absent with positive current reported, charger present without BMS/interlock permission, BMS communication loss, stale telemetry, current sign conflict, overcurrent, voltage/cell imbalance, brownout/reboot and unexpected removal under load.

The software telemetry guard is diagnostic simulation only; it is not a BMS, charger controller or hardware protection layer.

## 5. Electrical protection and wiring

- Coordinate source protection, disconnect/isolation, fuse interrupt rating, conductor ampacity, connector rating, PCB copper, switches and downstream branch protection using a reviewed fault-current analysis.
- Evaluate reverse polarity, over/undervoltage, short, overload, motor transients, ESD, surge, EMI and grounding/insulation class.
- Separate high-current drive/charge loops from sensitive sensor/analog paths as supported by EMC analysis.
- Every harness endpoint, pinout, wire gauge, length, insulation rating, bend radius and connector MPN maps to released BOM and CAD.
- No ratings are assigned until exact datasheets and load calculations exist.

## 6. Thermal architecture

Model and later measure battery/BMS, motors/gearbox/brake, motor drivers, compute/storage, DC/DC, switches, charger/dock contacts and enclosure hot spots. Required outputs: loss budget, thermal path, sensor locations, worst-case ambient/load, uncertainty, derating, independent cutoff and recovery. AI software may report temperature but cannot be the sole protective cutoff.

## 7. Power state contract

| State | Meaning | Software action |
|---|---|---|
| POWER_UNKNOWN | Missing/invalid/stale telemetry or unverified limits | HOLD; request safe shutdown via separately validated controls |
| POWER_NORMAL_MONITOR | Measurements within documented limits | Report only; no hardware authority |
| POWER_CHARGE_INTERLOCK_HOLD | Dock/charger/BMS/contact not proven | Deny charge request |
| POWER_FAULT_LATCHED | Cell/current/voltage/thermal/protection fault | Report; no automatic restart |
| POWER_RECOVERY_REVIEW | Fault cleared but inspection/reset incomplete | Require documented recovery |

Every software assessment retains power_enable_authority=false and charge_enable_authority=false. Only qualified independent hardware protections control energy.

## 8. Required calculations and tests

Before release: duty/load budget, peak/continuous current, voltage drop, fuse/conductor coordination, connector heating, battery reserve, DC/DC losses, thermal network, fault-current interruption, charge-time/contact analysis and EMC risk assessment.

Before physical EVT under separate authorization: cell/pack certificates and provenance, BMS fault tests, charge polarity/contact/interlock tests, qualified overcurrent/short validation, instrumented thermal/runtime, brownout/restart, motor stall/thermal, electrical insulation/continuity as applicable and battery safety evidence.

**Decision:** No approved battery/cell/pack/BMS/charger MPN, exact COO/site/sub-tier, released schematic, protection coordination, measured load/runtime, calibrated thermal data or battery tests. All power gates HOLD.
