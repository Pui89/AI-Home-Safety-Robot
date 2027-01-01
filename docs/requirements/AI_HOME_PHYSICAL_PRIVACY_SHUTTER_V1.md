# AI HOME — Physical Privacy Shutter Requirement (V1)

**Status:** Proposed product requirement; mechanical design, firmware integration and verification are NOT YET IMPLEMENTED / NOT YET VERIFIED.

## Requirement

Provide one user-operated, opaque mechanical privacy shutter for every camera lens capable of capturing images. Each camera must have its own dedicated shutter; a shared shutter is prohibited. The owner/user must be able to close the physical cover directly by hand.

## Required behavior

1. **OPEN:** the owner/user physically opens the cover at the device; camera capture may operate subject to the product's normal controls.
2. **CLOSED:** the physical cover blocks the optical path. The corresponding camera stream must be unavailable to perception, recording, transmission and remote viewing.
3. **Owner-only physical opening:** AI, automation, voice commands, apps, remote operators and network services must never open the cover. Opening requires direct physical action at the device.
4. **Every lens protected:** each image-capturing lens must have an effective physical cover, either individually or through a mechanism proven to block all relevant lenses.
5. **Obvious state:** OPEN/CLOSED must be visually distinguishable without relying only on an app.
6. **Fail-safe state:** if a shutter-position sensor is included, uncertain position or sensor failure must not be interpreted as OPEN. Image processing remains disabled until OPEN is physically confirmed.
7. **No software override:** software cannot override the physical cover or reactivate image capture while CLOSED.
8. **Per-camera hardware capture inhibit:** each camera must have its own independent hardware path that disables camera power or capture enable while its shutter is CLOSED, UNKNOWN or FAULT. Software-only disabling is insufficient.
9. **Fail-closed data path:** while inhibited, no image frame may enter visual AI/perception, recording, storage, transmission or remote viewing.
10. **One-to-one traceability:** every installed camera ID maps to exactly one dedicated shutter ID and one capture-inhibit ID; every camera must have an individual verification record.

## Verification required before product validation

- Inventory every image-capturing camera and confirm a one-to-one mapping to its dedicated physical shutter and independent hardware capture-inhibit path.
- Confirm full optical occlusion for every covered lens.
- Confirm the camera stream is unavailable while CLOSED.
- Confirm no recording, image processing, transmission or remote viewing occurs while CLOSED, UNKNOWN or FAULT.
- Confirm the hardware inhibit cannot be overridden by application software, AI, voice, app, automation or remote command.
- Confirm no image frames are captured or propagated for each inhibited camera; retain per-camera raw evidence and hashes.
- Test restart, power loss, network loss and software update behavior.
- Test state indication and reasonable mechanical durability.
- Retain test procedures, results, device/firmware versions and evidence.

## Scope boundary

This requirement applies to camera image capture. Non-imaging sensors (such as radar, ultrasonic or non-camera ranging sensors) must be documented separately; do not claim that a camera shutter disables them. Any sensor that can capture an image must be included in the privacy design review.

## Product principle

**If the owner has not physically opened the lens, the AI must not open it or capture images through it.**

This document defines a requirement only. It does not claim that a shutter has been designed, built, integrated or tested.




## Canonical software privacy interlock (supplemental; not hardware verification)

The repository's canonical software contract is `src/pui89_home/camera_privacy_interlock.py`, tested in `tests/test_safety_privacy_state_models.py`. It evaluates one camera at a time, rejects remote-open commands, requires the declared shutter state OPEN, hardware inhibit inactive, healthy state input, completed startup and explicit owner permission, and validates unique one-to-one camera/shutter/inhibit identifiers.

This is a software-only state evaluator. Its positive result explicitly says physical shutter and hardware inhibit require independent verification. It does not read physical switches, authenticate the mapping, control camera power, inspect image buffers, or prove that a frame cannot enter any data path. Physical occlusion, independent hardware inhibit, no-frame propagation, restart/power-loss and per-camera evidence remain NOT IMPLEMENTED / NOT VERIFIED until tested on the actual device.
