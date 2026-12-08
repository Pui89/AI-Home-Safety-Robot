# Wave 36 — AI HOME P03/P04 real-media acquisition gate

**Status: HOLD / consented first-party condo capture required.**

- **M36-003 Realsee3D:** 10,000 indoor scenes are described, but only 1,000 are real and 9,000 synthetic. Public access is via Data Usage Agreement for academic/research; commercial use requires separate licensing. Not approved.
- P03 needs consented condo lobby/corridor/doorway RGB-depth-thermal scenes, obstacle/free-space/door-state labels and calibration.
- P04 needs real sensor-fault/occlusion/lighting/thermal recordings, device logs, latency/power/temperature and verified fault labels.
- Separate real and synthetic partitions; synthetic scenes never count as real-world validation.
- No face recognition, identity inference or enforcement. Apply privacy masking and building/camera-session group splits.
- No downloads, training, deployment or Action runs.

Source: https://dataset.realsee.ai/
