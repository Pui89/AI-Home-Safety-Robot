# AI HOME — Camera Privacy Shutter CAD Requirements

**Requirement ID:** AIHOME-CAD-PRIV-CAM-001  
**Status:** MANDATORY DESIGN INPUT / CAD IMPLEMENTATION NOT YET VERIFIED  
**Applies to:** Every image-capturing camera installed in PUI89 AI HOME.

## 1. Non-negotiable rule

Every camera must have its own dedicated, opaque, manually operated physical lens cover/privacy shutter. No camera is exempt. A single shared cover or software-only privacy setting does not satisfy this requirement. The owner/authorised user must open or close each cover directly at the robot. No motor, servo, solenoid, powered latch, AI, firmware, app, voice command, automation, network service or remote operator may open it.

## 2. CAD objects required per Camera ID

For each camera record and model:

- Camera module envelope and exact optical aperture, linked to approved manufacturer MPN/datasheet.
- Dedicated opaque shutter/cover body that fully occludes that camera's aperture.
- Manual slider/actuator accessible from the robot exterior, with OPEN/CLOSED end stops or tactile detents.
- Mechanical OPEN/CLOSED indicator physically coupled to the cover (not a software-rendered indicator).
- Guides, retention, fasteners and service/removal access.
- Travel envelope, tolerance stack, adjacent-part clearance and collision checks in both states.
- Interface to the associated hardware capture/power inhibit, with a traceable electrical channel identifier.

Do not invent dimensions, material grades, travel, operating force or wear-life values. Keep these TBD until camera MPNs, camera placement, enclosure wall thickness, manufacturing process and human-factors constraints are verified.

## 3. Hardware Capture Inhibit interface

Each camera's capture/power path must be inhibited by hardware when its own cover is closed. The inhibit must not be bypassable by software. UNKNOWN, contradictory or faulted shutter/inhibit state must fail closed for that camera. Manually opening the cover is necessary but does not grant capture permission; separate explicit owner authorisation is required. The CAD package must identify the mechanical actuation/contact arrangement only after the electrical architecture is reviewed; do not assume a switch or topology without an approved schematic.

## 4. Required traceability register

Maintain one row per camera:

| Camera ID | Camera MPN/datasheet | Lens/aperture | Dedicated shutter part/assembly | Inhibit channel | CAD revision | Individual test evidence | Status |
|---|---|---|---|---|---|---|---|
| TBD | TBD | TBD | TBD | TBD | TBD | NOT RUN | HOLD |

## 5. Verification and release gate

For every camera independently, verify full optical occlusion from direct and oblique viewing angles; physical state indication; manual usability; no powered/remote opening; hardware capture/power inhibition; software override rejection; UNKNOWN/fault fail-closed behaviour; startup, shutdown, power loss and restart behaviour; mechanical wear and retention; and no uncovered secondary/auxiliary optical path. All camera rows must have complete evidence before design freeze. One missing cover or unverified inhibit blocks design freeze and manufacturing release.

## 6. Current evidence boundary

This document is a controlled design input only. It does not claim that any shutter geometry, camera MPN, hardware inhibit circuit, FreeCAD native assembly, prototype or physical test currently exists or has passed. CAD geometry remains HOLD until camera locations and exact component data are available.
