# PUI89 AI HOME — Privacy-First mmWave + PIR Presence Architecture

**Document ID:** PUI89-AIHOME-MMwave-PIR-ARCH-2026-12-22  
**Status:** SPECIFIED / IMPLEMENTATION BASELINE — NOT HARDWARE-IMPLEMENTED OR VALIDATED  
**Scope:** Indoor human-presence evidence using mmWave radar, PIR and optional corroborating sensors.  
**Parent standards:** PUI89 360° Engineering; AI HOME Sensor Integration Specification; Home/Away Privacy Modes & Multi-Sensor Home Awareness.

## 1. Decision and intent

Adopt a vendor-neutral, privacy-first presence-sensing architecture for AI HOME. Treat 24 GHz mmWave as a candidate sensing modality, not an approved component. Combine radar and PIR evidence to improve room-level presence awareness and reduce single-sensor failure modes.

The advertised 24 GHz Tuya Wi-Fi/Zigbee product is **RESEARCH ONLY / NOT APPROVED**. Its exact manufacturer, radio module, firmware, hardware origin and control, datasheet, Zigbee fingerprint, cloud behaviour, security update policy and legal radio compliance have not been established. The advertisement's claims do not establish Zigbee2MQTT compatibility or suitability for PUI89.

No purchase, supplier contact, installation, account creation or paid service is authorised by this document.

## 2. Functional boundary

The subsystem reports a bounded estimate of presence in a configured zone. It does not identify a person, determine intent, prove occupancy, detect every person in all room geometries, or provide a certified security or emergency function.

Permitted outputs:
- `PRESENT_EVIDENCE`
- `NO_PRESENCE_EVIDENCE`
- `UNCERTAIN`
- `SENSOR_DEGRADED`
- `SENSOR_OFFLINE`

Do not expose a binary "nobody is home" claim from one room sensor. Whole-home occupancy requires a separately validated coverage model and resident-authorised mode control.

## 3. Sensor roles

| Modality | Primary evidence | Important limitations |
|---|---|---|
| 24 GHz mmWave radar | Reflections/motion features; some modules may detect subtle movement or stationary presence | Performance depends on antenna, firmware, range, mounting, room geometry and interference; not all modules provide equivalent stationary-presence capability |
| PIR | Changes in passive infrared pattern associated with movement | May miss a stationary person; affected by field of view, thermal contrast, placement and environmental conditions |
| Door/contact sensor (optional) | Door/window state transition | Indicates an opening event, not that a person entered or remains present |
| Camera (optional, AWAY only) | Visual evidence in explicitly authorised areas | Must remain physically shuttered and inference-disabled in HOME/PRIVACY mode |
| Environmental sensors | Context and independent condition measurements | Not direct proof of human presence |

PIR and mmWave are complementary, not interchangeable. Do not assume that a consumer product advertised as "24G mmWave + PIR" exposes two independent channels; verify its exact hardware and data interface.

## 4. Reference architecture

```text
mmWave radar ─┐
              ├─> Local adapters ─> Timestamp + schema validation ─┐
PIR sensor ───┘                                                     │
                                                                    v
Door/contact (optional) ───────────────────────────────> Evidence fusion
                                                                    │
Sensor health / calibration / freshness ───────────────────────────┤
                                                                    v
                                                        Privacy + safety policy
                                                                    │
                                          ┌─────────────────────────┴──────────┐
                                          v                                    v
                                  Local event/state store              Resident alert/UI
                                          │
                                          v
                                  Home Assistant (optional)
                                          ^
                                          │ authenticated local MQTT
                                  Zigbee2MQTT (if Zigbee device
                                  fingerprint is verified)
```

Design rules:
- Local-first operation. Cloud connectivity is not required for core presence estimation.
- Use separate adapters for each transport. Do not couple fusion logic to Tuya, a vendor app or one broker.
- Prefer a documented local protocol. For Zigbee, use a locally supported coordinator and verify the exact manufacturer/model fingerprint, endpoints, clusters, exposed entities and firmware revision against the Zigbee2MQTT device support record.
- For Wi-Fi devices, verify whether local control is genuinely available. Reject cloud-only operation for core presence sensing.
- MQTT must use authenticated local access, least-privilege credentials, network segmentation where practical and no public broker exposure.
- Loss of Home Assistant, MQTT or internet must not silently convert stale data into "vacant". Define and test local fallback behaviour.

## 5. Canonical observation contract

Every adapter must emit a normalized observation with:
- `sensor_id`, `zone_id`, `modality`, `manufacturer`, `model`, `hardware_revision`, `firmware_revision` (unknown values remain UNKNOWN);
- `observed_at` and `received_at` as timezone-aware timestamps;
- `presence_signal` as true/false/unknown only when the device actually exposes that semantic;
- `motion_signal` separately from presence;
- optional vendor-neutral features such as target count or distance only when documented and validated;
- `source_type` = simulated or physical;
- `connection_state`, `freshness_state`, `quality_flags`, `calibration_status` and provenance.

Never invent unavailable radar features, target coordinates, vital signs or confidence scores. Preserve raw device payloads only when necessary, privacy-approved and access-controlled. Do not store raw radar data by default.

## 6. Fusion and state logic

Implement a deterministic, explainable baseline before considering a learned model:

1. Validate schema, timestamp, sensor identity, freshness and connection health.
2. Mark each modality independently as valid, stale, invalid or offline.
3. Generate a zone-level evidence state from valid observations only.
4. Use configurable, documented hold and clear delays to avoid rapid state oscillation. Values must be calibrated in simulation/bench testing; do not invent universal timing constants.
5. If valid mmWave indicates presence while PIR is quiet, retain a possible-presence state only if that exact radar model has demonstrated stationary-presence capability under the intended mounting and room conditions.
6. If PIR reports motion but radar reports no presence, report transient motion evidence and remain uncertain until the configured evidence window resolves.
7. If sensors conflict, go to UNCERTAIN; do not force a confident vacant/present answer.
8. If all relevant sensors are stale/offline, report SENSOR_DEGRADED or SENSOR_OFFLINE, never NO_PRESENCE_EVIDENCE.
9. Log the evidence, rule version, timing window and reason for every state transition.

The system must distinguish "no presence evidence observed" from "confirmed empty". An empty-room assertion requires a validated coverage and detection-probability study and is not part of this initial baseline.

## 7. Privacy and operating modes

| Mode | mmWave/PIR | Camera | Data handling |
|---|---|---|---|
| HOME / PRIVACY | Only resident-enabled non-imaging sensors | Hardware shutter closed; capture and visual inference disabled | Local presence state; minimal retention |
| AWAY / MONITOR | Resident-enabled sensors | May operate only under explicit resident-authorised policy and permitted zones | Local-first; alerts only to approved destinations |
| FULL PAUSE / OFF | Disabled except separately certified independent devices | Disabled and shuttered | Clearly show monitoring paused |

Critical privacy rules:
- Presence sensing must never silently switch HOME to AWAY or open a camera shutter.
- A radar or PIR event must not override the physical privacy shutter or activate visual inference.
- No facial recognition, identity matching, emotion inference or resident profiling.
- No raw indoor video or audio upload by default. Audio is outside this workstream.
- Provide resident controls to pause sensing, inspect status, configure retention and delete records.
- Presence signals are sensitive household activity data. Minimise granularity, retention and access.

## 8. Hardware admission and origin/security gate

Before any physical module is considered for bench approval, record and verify:
- exact manufacturer, legal entity, model, PCB revision and radio/SoC part numbers;
- country of origin and evidence for the module, PCB assembly, radar IC, radio, firmware and controlling entity;
- official datasheet, operating frequency, transmit power, antenna pattern, range, field of view, mounting constraints and environmental limits;
- applicable Thailand NBTC/radio requirements and any destination-market approvals;
- firmware provenance, update mechanism, vulnerability disclosure/support, secure boot/signing where applicable and network behaviour;
- local/offline operation, data destinations, telemetry, authentication and encryption;
- Zigbee2MQTT exact device support or documented local Wi-Fi API, including firmware-specific behaviour;
- power, thermal, EMC/coexistence, electrical interface and enclosure compatibility;
- exact commercial terms and software/firmware licence conditions.

PUI89 hardware-origin/control exclusions apply. Any China-origin or China-controlled hardware, radar/radio module, compute, firmware platform or infrastructure is excluded. If origin/control cannot be evidenced, status remains HOLD. Worldwide data-source rules do not relax hardware exclusions.

Do not infer origin from a Shopify storefront, shipping destination, brand name, FCC/NBTC listing alone or product photographs. A generic advertisement is insufficient provenance.

## 9. Verification plan

No test in this section is claimed as completed. Build a reproducible, zero-cost test plan before physical integration.

### Software and synthetic tests
- Valid, missing, malformed, duplicated, delayed, out-of-order and future-dated observations.
- Sensor disconnect/reconnect, battery-low and adapter restart.
- mmWave-only, PIR-only, agreement, disagreement and both-offline cases.
- Stationary-person scenario only for radar models whose capability is documented; represent it as a test scenario, not proof of physical performance.
- Multiple zones, overlapping coverage and cross-zone event isolation.
- HOME/PRIVACY shutter state blocks all camera capture/inference regardless of presence events.
- MQTT broker/network/HA unavailable; ensure stale data never becomes vacant.
- Verify deterministic outputs, event traceability and no false "confirmed empty" state.

### Bench and supervised room tests (future, gated)
- Validate actual sensor mounting, orientation, field of view, blind spots and room coverage.
- Measure detection and false-positive/false-negative rates across stationary and moving subjects, different distances, occlusions, room layouts and environmental conditions.
- Test pets, fans, curtains, moving objects, adjacent rooms and multi-person conditions where relevant.
- Record ground truth through a consented test protocol without retaining unnecessary identifiable footage.
- Repeat trials across device/firmware revisions and after power/network recovery.
- Measure latency, stale timeout, state transition stability, power and thermal behaviour.

Report per-scenario confusion matrices, precision/recall, false alarms per unit time, missed-presence rate, detection latency and uncertainty coverage. Publish no performance claim until sample sizes, protocol, environment and independent review are adequate.

## 10. Acceptance gates

| Gate | Acceptance condition | Status |
|---|---|---|
| G0 Requirements | This vendor-neutral architecture reviewed against AI HOME privacy and safety requirements | SPECIFIED |
| G1 Candidate provenance | Exact hardware origin/control, datasheet, firmware and legal radio status verified | NOT STARTED |
| G2 Local integration | Exact protocol/device support and offline operation demonstrated | NOT STARTED |
| G3 Software tests | Deterministic adapter/fusion/privacy tests pass with recorded evidence | NOT STARTED |
| G4 Bench tests | Electrical, thermal, RF coexistence and sensor health tests pass | NOT STARTED |
| G5 Room validation | Coverage, false alarms, misses and latency measured under supervised protocol | NOT STARTED |
| G6 Product approval | Founder review of evidence, safety, privacy, cost and maintainability | NOT STARTED |

## 11. Implementation sequence

1. Add normalized presence observation schema and deterministic fusion state machine to the software-only demonstrator.
2. Add synthetic test fixtures for all fusion, stale-data and privacy cases; no human annotation or AI pseudo-labels.
3. Add a transport adapter interface; keep Zigbee2MQTT and Wi-Fi adapters disabled until exact devices pass provenance and local-control gates.
4. Add dashboard states for PRESENT_EVIDENCE, NO_PRESENCE_EVIDENCE, UNCERTAIN, SENSOR_DEGRADED and SENSOR_OFFLINE.
5. Only after G1 approval, evaluate one exact sensor candidate on a controlled bench. Do not buy or install under this specification.

## 12. Current evidence statement

**SPECIFIED:** vendor-neutral mmWave + PIR architecture, local integration boundary, normalized observation requirements, privacy rules, deterministic fusion logic, hardware admission gate and verification plan.

**IMPLEMENTED IN SOFTWARE REPOSITORY (initial demonstrator):** normalized Python observation dataclasses; timezone-aware timestamp and freshness checks; connection-state handling; deterministic conservative fusion states; explicit stationary-radar capability gate; JSON-friendly result serialization; 16 synthetic unit-test cases. This is a software implementation only, not a live device integration.

**NOT IMPLEMENTED:** production adapter, live Zigbee2MQTT/MQTT/Home Assistant integration, physical radar/PIR connection, deployed dashboard changes or production service.

**NOT YET EXECUTED:** unit tests in a Python runtime/CI environment. No GitHub Actions workflow was triggered.

**NOT TESTED / NOT VALIDATED:** hardware origin, radio compliance, stationary-presence performance, room coverage, false-alarm rate, sensor fusion accuracy, reliability, safety or product performance.

**Decision on advertised 24 GHz Tuya product:** RESEARCH ONLY / HOLD. No purchase or hardware approval.
