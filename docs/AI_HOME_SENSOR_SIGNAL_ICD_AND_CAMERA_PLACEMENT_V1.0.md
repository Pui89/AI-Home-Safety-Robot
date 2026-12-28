# AI HOME — Sensor/Signal ICD & Camera Placement Control Baseline

**Document ID:** AIH-ICD-BASE-001  
**Revision:** 1.0  
**Date:** 2026-12-28  
**Status:** IMPLEMENTED TEMPLATE / DEVICE SELECTION HOLD  
**Branch:** feat/master-completeness-control-20261228

## 1. Purpose

This baseline converts the sensor and signal integration requirements into controlled, machine-readable registers. It deliberately does not invent manufacturers, part numbers, pinouts, voltages, currents, data rates, optical field-of-view, coordinates, or country-of-origin evidence.

The machine-readable records are:
- `config/ai_home_sensor_signal_icd_v1.json`
- `config/ai_home_camera_sensor_placement_v1.json`

## 2. Device coverage

The ICD includes candidate records for five-camera concept (four directional RGB views and one front depth view), optional ranging/radar/PIR modalities, IMU, wheel encoders, four cliff sensors, four bumper zones, two motor-drive channels, battery, BMS, dock/charger, edge compute, Wi-Fi radio and an independent E-stop function.

**Candidate means architecture placeholder only.** It does not mean selected, sourced, compatible, installed or tested. Every unverified field remains null and every device is HOLD.

## 3. Mandatory ICD fields

Each device record requires manufacturer/model/revision, firmware, electrical supply and current, interface, connector and pinout, data/sample rates, clock domain, coordinate frame, calibration, mounting transform, FOV where relevant, environment/IP rating, failure detection, safe state, datasheet, software rights, country of origin, manufacturing site, upstream origin evidence and ownership/control evidence.

A part cannot be approved using a reseller listing or brand headquarters as origin proof. Evidence must identify the actual manufacturing site and material/upstream chain to the level required by PUI89's sourcing policy. Unknown origin, ownership or control = HOLD.

## 4. Camera placement and coverage

The five-camera arrangement is a candidate topology, not a released design. The placement register uses a right-handed robot frame (X forward, Y left, Z up), but all physical positions, pitches, lens FOV values and occlusion geometry remain unset pending exact component selection and complete CAD.

Coverage analysis must include:
1. camera intrinsics/distortion and calibrated extrinsics;
2. robot shell, bumper, wheels, chassis, harness, payload and sensor-housing occlusion;
3. floor-plane coverage and blind zones at defined target heights;
4. overlap/seams and near-field dead zones;
5. coverage heatmaps and explicit uncovered polygons;
6. simulator-to-bench/physical sweep correlation.

**No 360° coverage claim is permitted** until CAD ray tracing and physical coverage sweeps are both complete.

## 5. Signal and electrical integration rules

- No voltage/current/pinout/interface is assigned before the exact device datasheet and revision are approved.
- Separate compute, sensors, motors, safety and charging power domains in the electrical architecture.
- Every bus requires device addressing, bandwidth, update rate, QoS/timeout, clock semantics, grounding/shielding, EMC considerations and fault handling.
- Preserve source timestamps, receive timestamps, clock domain, calibration ID, health, quality, uncertainty and provenance.
- Sensor disconnect, stale data, timestamp skew, invalid range, saturation, stuck value, short/open circuit and bus failure must be detectable.
- Critical safety functions must have independent hardware paths; AI inference cannot be the sole cliff, E-stop, motor-disable or battery-protection mechanism.

## 6. Immediate verification sequence

| Gate | Test | Evidence | Status |
|---|---|---|---|
| ICD-0 | JSON schema and completeness validator | machine-readable validation report | READY FOR SOFTWARE TEST |
| ICD-1 | Vendor datasheet and exact revision review | controlled source record | HOLD |
| ICD-2 | Electrical compatibility | rail/current/inrush/connector calculations | HOLD |
| ICD-3 | Bus and timing | measured throughput, latency, skew and loss | HOLD |
| ICD-4 | Calibration | calibration file, residuals and uncertainty | HOLD |
| CAD-1 | Component placement | native assembly and transforms | HOLD |
| CAD-2 | FOV/occlusion | ray traces and blind-zone map | HOLD |
| PHYS-1 | Physical coverage sweep | raw target sweep data and report | HOLD |

## 7. Release decision

This baseline is a controlled engineering scaffold only. It does not release procurement, fabrication, device selection, safety approval, factory production or EU conformity. The current sensor architecture, exact BOM, camera coverage, signal performance and non-China origin remain unverified.
