# AI HOME Rev X1 — AI, Firmware & Software Integration Plan V1.0

**Document ID:** P89-AIH-SW-001  
**Owner:** GPT/PUI89 Software & Systems Engineering  
**Status:** INTEGRATION BASELINE — HARDWARE INTERFACES AND RELEASE BUILD HOLD  
**Date:** 29 December 2026

## 1. Purpose and boundary
This document defines the integration contract for the one-prototype AI HOME Rev X1. It does not claim a hardware-specific firmware build or validated AI model. Exact compute/controller selection, sensor interfaces, motor driver, radio, boot chain and model/runtime remain TBD. GPT/PUI89 authors software architecture and integration; factory only physically builds and returns factual records.

## 2. Software partition
**Layer A — deterministic safety/control:** boot checks, watchdog, command timeout, motion permission, fault latch, E-stop/inhibit status, actuator limits and safe-state transitions. This layer must be independent of cloud and AI availability. Whether implemented on a separate controller or isolated execution domain is an open architecture decision.

**Layer B — device abstraction:** versioned drivers and interfaces for sensors, motor feedback, power telemetry, HMI and communications. No driver is approved until exact MPN, protocol, timing, electrical levels and licence are verified.

**Layer C — perception and AI:** sensor preprocessing, event inference and confidence/uncertainty outputs. AI may provide advisory observations or requests; it cannot directly override deterministic safety controls or claim safety-rated detection.

**Layer D — application and user interaction:** task orchestration, state display, user commands, privacy controls, event review and service diagnostics.

**Layer E — platform/security:** boot/update/recovery, identity and access control, logging, configuration, dependency management and local data lifecycle.

## 3. Integration contracts
Every interface shall specify:
- unique interface and message/schema version;
- publisher, consumer and trust boundary;
- units, coordinate frame and timestamp source;
- validity, freshness timeout and error semantics;
- allowed range/rate and resource budget;
- authentication/integrity requirement where applicable;
- safe response to missing, malformed, stale or out-of-range data;
- test vectors and compatibility policy.

No physical pin, baud rate, bus voltage, network port, topic name or timing value is assigned until hardware and middleware are selected.

## 4. Motion command contract
Application/AI produces a bounded motion request only. The safety supervisor independently validates state, watchdog, sensor/feedback health, user intent, fault latch, privacy-independent safety conditions and command freshness before granting motion permission. Driver commands are constrained by a separately controlled limit table. Loss of heartbeat, stale request, invalid feedback or critical fault shall revoke permission and enter the defined safe state. Numerical limits and stop dynamics remain HOLD pending drive/brake design.

## 5. AI/model governance
- No face identification, face embeddings, identity matching or face-based tracking.
- Candidate model must have documented publisher, exact version/hash, licence, training/data provenance where available, architecture/runtime requirements, resource measurements and Non-China dependency evidence.
- No model weights are accepted solely because a package is popular or open source.
- Inference output must include class/event, confidence, timestamp, validity and model/configuration identity.
- Confidence thresholds and event acceptance criteria must be derived from the use case and validated dataset; none are invented here.
- Model failure, timeout, low confidence or missing input must degrade to an explicitly defined non-AI fallback.
- No model output is a substitute for a deterministic hardware safety interlock.

## 6. Privacy and data handling
Face identification is prohibited. Camera inclusion is undecided; if selected, opaque physical shutter and independent capture inhibit are mandatory. Audio capture is not assumed. Before user trials, define data inventory, purpose, processing location, access roles, retention, deletion, export and network egress. Default architecture is local-first and no cloud telemetry is approved.

## 7. Firmware lifecycle
Required controlled artefacts: source commit; reproducible build instructions; toolchain versions; dependency lockfile; SBOM; binary hash; signing key custody design; version manifest; configuration schema; update package; rollback/recovery procedure; release notes; known defects; test report. Production debug interfaces must be disabled or access-controlled. Updates must be authenticated; interrupted or invalid updates must not result in uncontrolled motion.

## 8. Software verification
Required tests include unit tests, static analysis, dependency/licence audit, schema compatibility, deterministic state-machine tests, watchdog/timeout/fault injection, malformed/stale input, offline boot, privacy inhibit, no-face-ID audit, update interruption/recovery, resource/thermal profiling on selected hardware and integration tests on the exact hardware revision.

Existing repository tests are evidence only for their recorded code and environment. They do not prove hardware integration, AI performance, real-time timing, safety or security.

## 9. Release checklist
A software release candidate requires frozen hardware interface register; exact compute/controller and sensor MPNs; reproducible build; pinned dependencies and SBOM; model/licence/origin approval; defined safety boundary; passing software test suite; resource and thermal measurements; signed artefact and recovery path; and Founder approval. Until then: integration baseline only, not production firmware.

## 10. Open decisions
Compute architecture; MCU/SoC; OS and middleware; real-time partition; motor protocol; sensor protocols; radio and antenna; model selection; update signing; storage encryption; user authentication; local interface; telemetry and retention. All are HOLD/TBD.
