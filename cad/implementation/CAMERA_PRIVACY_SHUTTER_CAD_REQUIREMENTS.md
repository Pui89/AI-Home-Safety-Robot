# AI HOME — Camera Privacy Shutter CAD Requirements

**Document ID:** PUI89-AIH-CAD-PRIV-001  
**Product:** AI HOME / AIH-X1-001  
**Status:** MANDATORY DESIGN INPUT — NOT IMPLEMENTED / NOT VALIDATED  
**Units:** mm unless the approved camera manufacturer defines otherwise  
**Authority:** PUI89 controlled product requirements

## 1. Non-negotiable requirement

Every image-capturing camera installed in AI HOME must have:
1. One dedicated opaque physical lens shutter that the owner opens/closes manually at the device.
2. One independent hardware capture-inhibit path for that camera. The path must not be overridable by application software.
3. A unique Camera ID, Shutter ID and Capture-Inhibit ID with traceable drawings, BOM lines and test records.

A shared shutter for multiple cameras is prohibited. A software toggle, app permission, image mask, blur, privacy LED or software-only power command is not a substitute for the physical shutter and independent hardware inhibit. No camera may be omitted because it is secondary, depth-only or auxiliary if it can produce image data.

## 2. CAD model structure

For each approved camera MPN, create a separate camera subassembly containing:
- Camera body and manufacturer optical-aperture datum.
- Optical axis, lens aperture and relevant field-of-view (FOV) envelope.
- Dedicated opaque shutter blade/slider and its guide/retention features.
- Manual finger-access surface that can be operated without a tool or application.
- Mechanical OPEN/CLOSED end stops and tactile detents.
- Position marker mechanically linked to the shutter; the marker cannot be software-controlled.
- Mounting points, fasteners, anti-loosening/retention features and service-removal path.
- Mechanical actuation point for the independent capture-inhibit switch or interlock.
- Hardware inhibit switch/interlock envelope and protected cable/connector routing.
- Adjacent enclosure, bezel, seals, guards and service clearances.

The CAD assembly must represent each shutter separately. Do not use one generic shutter body instanced across multiple cameras unless each instance is independently identified, physically operable and independently tested; the physical hardware must remain one shutter per camera.

## 3. Dimensions and design inputs — do not guess

The following values remain TBD until exact camera manufacturer, MPN, datasheet and native model are approved:
- Camera body envelope, mounting pattern and datum.
- Lens centre, aperture diameter and optical axis.
- Full FOV cone/envelope and required occlusion margin.
- Shutter thickness, material, opacity, travel, guide clearance and end-stop position.
- Manual operating force, finger access, tactile detent geometry and wear life.
- Switch/interlock operating point, travel, contact rating and electrical isolation.
- Fasteners, tolerance class, material properties, finish and environmental limits.

Do not derive manufacturing dimensions from website artwork, screenshots, generic camera models or the 270 × 320 × 304 mm outer target. Any provisional geometry must be labelled REFERENCE ONLY and must not be used for procurement or fabrication.

## 4. Hardware capture-inhibit design interface

For each camera, the mechanical shutter position must control an independent hardware inhibit that disables that camera's power rail or capture-enable path. The inhibit must remain effective even if software requests capture, restarts, crashes or receives a remote command. The exact circuit topology and component ratings must be designed from the selected camera datasheet and reviewed by a qualified electrical engineer.

- Shutter CLOSED → hardware inhibit asserted; no capture.
- Shutter UNKNOWN, sensor fault, wiring fault, startup or state disagreement → hardware inhibit asserted; no capture.
- Shutter OPEN → capture remains disabled until separate owner-authorised software permission is present.
- No actuator may move the shutter. No AI, application, voice, network or remote operator may open it.

The hardware inhibit is not proven by software tests alone. It requires schematic review, per-camera power/capture-enable measurement and attempted override tests on real hardware.

## 5. Required drawings and exports

For every camera/shutter subassembly deliver:
- Native editable FreeCAD part and assembly files.
- STEP export with read-back validation.
- 2D PDF and editable DXF drawings as appropriate.
- Camera/shutter/inhibit interface drawing with datums, tolerances, materials, finishes and revision.
- Exploded view, assembly sequence, fastener list and service/removal instructions.
- BOM mapping Camera ID ↔ Shutter ID ↔ Capture-Inhibit ID ↔ MPN ↔ drawing ↔ test record.
- SHA-256 manifest for all controlled source and export files.

## 6. Per-camera verification matrix

| Test ID | Required test | Objective evidence | Acceptance |
|---|---|---|---|
| PRIV-CAM-01 | Shutter physically covers the full optical aperture | Front/oblique inspection and optical test | No usable optical path while CLOSED |
| PRIV-CAM-02 | Manual-only operation | Physical inspection and attempted software/remote actuation | Only deliberate local manual action opens/closes |
| PRIV-CAM-03 | Independent hardware inhibit | Schematic review and power/capture-enable measurement | Inhibit works without application cooperation |
| PRIV-CAM-04 | CLOSED / UNKNOWN / FAULT / STARTUP fail-closed | Fault injection and raw camera output capture | No frames captured or propagated |
| PRIV-CAM-05 | Override rejection | Attempt AI, app, voice, firmware, automation and network requests | All attempts fail while shutter not physically opened |
| PRIV-CAM-06 | Reboot and power-cycle | Repeated startup and reset records | No transient capture before state is verified |
| PRIV-CAM-07 | Data-path isolation | Inspect camera bus, buffers, AI input, recorder, storage and network | No image frames enter or leave inhibited path |
| PRIV-CAM-08 | Mechanical durability and usability | Cycle test, force measurement and inspection | Approved acceptance criteria met without loss of occlusion/interlock |

Each test record must identify Camera ID, Shutter ID, Capture-Inhibit ID, hardware/firmware revision, test method, instruments/software version, calibration status where applicable, raw result URI/hash, reviewer and date. No overall privacy PASS is permitted unless 100% of installed cameras pass all applicable tests.

## 7. Current AI HOME CAD status

The current R04 reference CAD and Rev X1 envelope-only CAD do not contain verified camera MPNs, individual shutter assemblies, capture-inhibit switches, camera harnesses or approved mounting geometry. This document defines a mandatory design input only. Native per-camera CAD, physical integration and all verification remain NOT IMPLEMENTED / NOT RUN / NOT VERIFIED. Release remains HOLD_NOT_FOR_MANUFACTURE.
