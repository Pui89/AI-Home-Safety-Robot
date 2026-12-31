# AI HOME Prototype 1 — Per-Camera Privacy Hardware Interface Control

**Document ID:** PUI89-AIH-PRIV-IF-001  
**Revision:** 1.0 — 31 December 2026  
**Status:** INTERFACE REQUIREMENTS — CAMERA COUNT / MPN / CIRCUIT / CAD NOT RELEASED

## 1. Binding invariant

For every installed image-capable camera, including depth or auxiliary cameras capable of producing image data, maintain a unique one-to-one mapping:

Camera ID ↔ dedicated opaque manual Shutter ID ↔ independent hardware Capture-Inhibit ID ↔ BOM/MPN ↔ CAD ↔ individual test.

The shutter is opened only by deliberate local manual action. It is never motorized or remotely opened. Software can deny capture but cannot override the hardware inhibit.

## 2. Per-camera interface contract

| ID | Interface | Direction | Required semantics | Default/fault |
|---|---|---|---|---|
| PRIV-n-01 | Physical shutter position | Mechanical | Owner-operated locally; OPEN/CLOSED observable | CLOSED / UNKNOWN |
| PRIV-n-02 | Shutter interlock | Mechanical to electrical | Directly linked to actual shutter position | Inhibit asserted |
| PRIV-n-03 | Capture-inhibit channel | Hardware to camera | Independent dedicated channel for camera n | Capture disabled |
| PRIV-n-04 | Camera health/presence | Camera to controller | Presence, reset, fault and data-valid | Invalid / disconnected |
| PRIV-n-05 | Owner permission | Local policy | Software may deny only; cannot override inhibit | Deny |
| PRIV-n-06 | Frame-data path | Camera to processing | No frame acquisition or propagation while inhibited | No frames |

No camera count, camera MPN, switch MPN, rail voltage, pinout, contact rating, circuit polarity or mounting dimension is assumed.

## 3. State precedence

1. Hardware inhibit asserted or unknown → capture disabled.
2. Shutter CLOSED, UNKNOWN, FAULT, jammed or disagreement → inhibit asserted.
3. Startup, reset, brownout, watchdog or reconnect → capture disabled until physical state is independently confirmed.
4. Shutter OPEN alone does not authorize capture.
5. Owner permission false/unknown → capture disabled.
6. Remote, voice, AI, automation, app or network commands cannot open the shutter or bypass the inhibit.
7. Software may always request DENY; software must not generate hardware permit.
8. One camera's state cannot authorize or mask another camera.

## 4. Hardware constraints

- Each shutter mechanically operates its own interlock.
- Loss of power, broken wire, disconnected switch, invalid state or controller reset must yield capture disabled. Exact NO/NC topology and ratings require the selected camera/switch datasheets and reviewed circuit analysis; do not assume polarity.
- Physical opaque shutter and electrical inhibit are independent barriers.
- Place the inhibit upstream of frame production where supported by the selected camera; otherwise isolate its power rail. Verify against the exact camera architecture.
- Provide a measurable test point/state per channel without exposing image data.
- A shared system-wide power switch is additional protection, not a substitute for a per-camera channel.

## 5. Data-path constraints

- Policy output may only be DENY or REQUEST_CAPTURE_SUBJECT_TO_HARDWARE_PERMIT.
- No frame from an inhibited camera may enter DMA buffers, application memory, inference, recording, storage, network queues or remote viewing.
- Logs record state transitions and faults without storing images or biometric identifiers.
- Face recognition is prohibited.

## 6. Per-camera verification

| Test | Evidence | Acceptance |
|---|---|---|
| Opaque shutter closed | Optical inspection/light-path test | No usable optical path |
| Manual-only operation | Attempt remote/app/AI/voice/automation opening | No remote opening possible |
| Independent inhibit | Schematic review and direct electrical measurement | Capture disabled even if software requests capture |
| Wire/switch fault | Open/short/disconnect injection and bus capture | Fail-closed; no frames |
| Startup/reboot/brownout | Timestamped power-cycle records | No transient capture |
| Frame-path isolation | Camera interface, buffers, DMA, inference, storage and network inspection | No frame enters/leaves inhibited path |
| Channel independence | Operate/fault channels separately | One camera fault cannot authorize/mask another |
| Durability | Cycle, force, wear and inspection records | Approved criteria met |

Every record identifies Camera ID, Shutter ID, Inhibit ID, exact MPN, hardware/firmware revision, method, instruments/calibration, raw evidence hash, reviewer and date. Privacy PASS requires 100% of installed cameras to pass.

## 7. Missing evidence

Camera count/inventory, exact camera MPN/datasheets, shutter material/dimensions/travel/force, interlock MPN and ratings, circuit topology/polarity, camera rail/pinout, native per-camera CAD/harness/schematic, and physical occlusion/inhibit/frame-path tests all remain HOLD or NOT RUN. Do not use generic camera geometry or catalogue images. Product outer envelope is not a camera mounting datum.

**Decision:** Abstract interface contract only. No camera, BOM, CAD, circuit or physical verification closure. All camera instances remain HOLD.
