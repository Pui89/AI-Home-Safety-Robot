# AI HOME — Physical Privacy Shutter Requirement (V1)

**Status:** Proposed product requirement; mechanical design, firmware integration and verification are NOT YET IMPLEMENTED / NOT YET VERIFIED.

## Requirement

Provide a user-operated mechanical privacy shutter for every camera lens capable of capturing images. The owner/user must be able to close the physical cover directly by hand.

## Required behavior

1. **OPEN:** the owner/user physically opens the cover at the device; camera capture may operate subject to the product's normal controls.
2. **CLOSED:** the physical cover blocks the optical path. The corresponding camera stream must be unavailable to perception, recording, transmission and remote viewing.
3. **Owner-only physical opening:** AI, automation, voice commands, apps, remote operators and network services must never open the cover. Opening requires direct physical action at the device.
4. **Every camera has its own cover:** every image-capturing camera must have its own dedicated opaque physical lens cover/privacy shutter. A shared cover or shared shutter mechanism is not a substitute for a dedicated cover on each camera.
5. **Obvious state:** OPEN/CLOSED must be visually distinguishable without relying only on an app.
6. **Fail-safe state:** if a shutter-position sensor is included, uncertain position or sensor failure must not be interpreted as OPEN. Image processing remains disabled until OPEN is physically confirmed.
7. **No software override:** software cannot override the physical cover or reactivate image capture while CLOSED.

## Verification required before product validation

- Confirm full optical occlusion for every covered lens.
- Confirm the camera stream is unavailable while CLOSED.
- Confirm no recording, image processing, transmission or remote viewing occurs while CLOSED.
- Test restart, power loss, network loss and software update behavior.
- Test state indication and reasonable mechanical durability.
- Retain test procedures, results, device/firmware versions and evidence.

## Scope boundary

This requirement applies to camera image capture. Non-imaging sensors (such as radar, ultrasonic or non-camera ranging sensors) must be documented separately; do not claim that a camera shutter disables them. Any sensor that can capture an image must be included in the privacy design review.

## Product principle

**If the owner has not physically opened the lens, the AI must not open it or capture images through it.**

This document defines a requirement only. It does not claim that a shutter has been designed, built, integrated or tested.


## Binding clarification — dedicated cover for every camera (2026-12-31)

Replace any interpretation that permits one shared cover for multiple cameras: **each camera lens must have its own dedicated opaque physical cover/privacy shutter.** Each cover is manually operated at the robot by the owner/authorised user. AI, software, app, voice, automation, network and remote access cannot open it. Every camera also has an independently verifiable hardware capture/power inhibit that remains effective while its cover is closed; software cannot override it. If the cover or inhibit state is UNKNOWN/faulted, that camera remains disabled. The CAD assembly must include one dedicated shutter component/assembly per camera and a traceable Camera ID-to-shutter-to-inhibit mapping. Geometry and component dimensions remain TBD until exact camera models and placements are approved. Individual camera-by-camera verification is mandatory before design freeze or manufacturing release. Status remains requirement specified; CAD implementation and physical tests NOT YET VERIFIED.
