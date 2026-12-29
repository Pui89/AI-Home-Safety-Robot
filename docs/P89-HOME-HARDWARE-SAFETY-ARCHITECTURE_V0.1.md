# AI HOME — Hardware Safety Architecture Proposal V0.1

**Status:** Concept architecture only. Not a circuit release, safety certification, or permission to energise. Exact component MPNs remain TBD.

## 1. Drive-power safe-state architecture

```text
Battery pack (+)
  -> source-adjacent DC fuse (rating TBD from pack fault-current + conductor coordination)
  -> service disconnect
  -> drive-power contactor K1 (DC-rated, interrupt rating TBD)
  -> left/right motor drivers
  -> motors

E-STOP channel A (NC positive-opening) --\
E-STOP channel B (NC positive-opening) ----> dual-channel safety relay/controller
Safety relay monitored reset ----------------> manual reset input
Safety relay outputs -------------------------> K1 coil + independent driver inhibit
K1 mirror/auxiliary feedback ----------------> EDM feedback input

Main AI computer / ROS / network: request-only; cannot bypass E-stop or re-energise K1.
```

### Required design properties
- Mechanically latching E-stop, reachable without app/UI.
- Two independently monitored channels where selected safety device architecture supports them; wiring short/open faults must be detected.
- E-stop drops drive power contactor and asserts independent motor-driver inhibit. Exact stop response must account for coast/braking and robot kinetic energy.
- Manual monitored reset only after E-stop is released and faults cleared; reset must not cause motion. Separate deliberate motion-enable action required.
- Contactor feedback/EDM detects welded or failed contactor; define safe recovery.
- Logic/sensor power may remain alive for diagnostics only if electrical risk analysis confirms safe isolation.
- Charger connection interlock must prevent propulsion.
- Protective stop and watchdog must not depend on Linux, ROS, Wi-Fi, cloud or the main application.

Removing motor power does not guarantee immediate stop. If coast distance violates the approved stop envelope, the design needs an engineered braking method compatible with power-loss behavior. Do not select dynamic braking resistors or mechanical brakes until motor/driver and battery topology are fixed.

## 2. Camera privacy architecture (conditional on camera fitment)

```text
Manual opaque shutter with positive mechanical detent
  -> mechanically linked position switch
  -> hardwired privacy interlock
       -> camera supply switch / load switch (default OFF)
       -> data-path isolation or disconnect (default blocked)
       -> independent hardware capture-enable gate
  -> status indicator driven from measured hardware state

Main AI application: may request enable only when physical shutter is open and all interlocks healthy.
```

- Shutter closed must physically occlude full optical aperture; do not rely on a software icon or LED.
- Fault/open-wire/brownout/uncertain shutter state defaults to camera power off and data path blocked.
- Gate both power and data; USB peripherals may be parasitically powered or remain connected through data lines. Verify actual interface topology.
- Indicator reports measured switch/rail state, not merely software command.
- Test shutter optical leakage and electrical/data-path isolation separately.
- No face identification.
- If EVT has no camera, record signed omission and audit full BOM/interfaces for any alternate image-capture path.

## 3. Preliminary failure-mode review

| Failure | Hazard | Required mitigation / evidence | Status |
|---|---|---|---|
| E-stop contact/wire open | E-stop unavailable or spurious | Dual-channel monitoring, open-circuit fault injection, diagnostics | Design review HOLD |
| Channel short/cross fault | E-stop bypass | Cross-fault detection and wiring separation | Design review HOLD |
| K1 contacts welded | Drive power remains available | Mirror contact feedback/EDM, independent driver inhibit, fault lockout | HOLD |
| Motor driver ignores disable | Uncommanded motion | Independent power interruption, measured output and fault injection | HOLD |
| Battery brownout | Reset/restart or uncontrolled drive | UVLO, watchdog, no auto restart, power-loss test | HOLD |
| AI app/ROS crash | Stale motion continues | Independent watchdog and hardware safe state | HOLD |
| LiDAR stale/blocked | Collision/edge hazard | Sensor health monitoring plus independent bumper/cliff protection | HOLD |
| Shutter switch stuck | Privacy function false state | Fail-closed circuit, dual physical/electrical verification, fault injection | HOLD |
| Camera data pins back-power | Capture path persists while rail off | Data-line isolation test and full interface audit | HOLD |
| Contactor interruption arc | Fire / loss of isolation | DC-rated contactor, fuse coordination, enclosure and thermal validation | HOLD |

## 4. Required circuit deliverables before build
- Approved electrical schematic with net names, wire gauge, connector pinout and creepage/clearance.
- Exact MPN/datasheet for E-stop, safety relay/controller, contactor, driver inhibit, fuse, service disconnect and feedback contacts.
- DC voltage/current/interrupt ratings validated against battery prospective fault current.
- Single-fault analysis and FMEA/FTA by qualified electrical/safety engineer.
- Verification of reset/restart behavior, contactor weld, channel open/short, driver fault, brownout, charger interlock and data-path isolation.
- Manufacturer COO, factory, ownership and sub-tier declarations for every part.

No component may be energized based on this concept document alone.
