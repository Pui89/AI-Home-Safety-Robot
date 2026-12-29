# AI HOME Rev X1 — Hazard, Risk, Privacy & Cybersecurity Baseline V1.0

**Document ID:** P89-AIH-SAF-001  
**Owner:** GPT/PUI89 Safety & Security Engineering  
**Status:** CONTROLLED PRELIMINARY ANALYSIS — IMPLEMENTATION/RESIDUAL RISK OPEN  
**Date:** 29 December 2026

## 1. Scope and method
Preliminary design hazard analysis for one indoor mobile robot prototype. This is not a certification assessment or proof of safety. Severity/likelihood cannot be scored credibly without detailed design, exposure assumptions and validation; therefore this register uses qualitative priority (P0/P1) and explicitly leaves residual risk open.

## 2. Hazard register
| ID | Hazard / foreseeable cause | Potential harm | Required design controls (GPT-owned) | Verification evidence required | State |
|---|---|---|---|---|---|
| H-01 | Unexpected motion during boot, fault or software crash | Collision, impact, pinching | Default motion inhibit; independent watchdog; bounded command timeout; fault latch; deliberate reset | Fault injection, stop response, state-transition test | OPEN P0 |
| H-02 | Failure to stop / brake or driver stuck-on | Impact, crush | Independent energy/motion isolation strategy; safe braking analysis; protected driver; emergency stop | Single-fault analysis and physical stop test | OPEN P0 |
| H-03 | Tip-over, wheel entrapment, threshold impact | Impact, damage | Low-CG layout; support-polygon analysis; speed/slope limits; obstacle/edge strategy | CoG/load calculation and stability/mobility tests | OPEN P0 |
| H-04 | Finger/pet/child access to wheel, gear or pinch zone | Entrapment/injury | Guarding, clearances, torque/speed limits, safe service mode | Probe/accessibility review and physical test | OPEN P0 |
| H-05 | Battery short, overcharge, abuse or thermal runaway | Fire, burn, toxic exposure | Qualified pack/BMS/charger; fuse coordination; isolation; thermal monitoring; charge interlock; containment | Component evidence, fault analysis and controlled tests | OPEN P0 |
| H-06 | Wiring fault, connector overheating or exposed live parts | Shock, fire, burn | Insulation, strain relief, keyed connectors, branch protection, enclosure and inspection | Schematic review, continuity/insulation/current/thermal tests | OPEN P0 |
| H-07 | Sensor false negative/positive or degraded calibration | Unsafe action, missed event | Confidence/validity checks; conservative fallback; no AI-only safety claim; sensor health monitoring | Scenario tests, calibration and fault injection | OPEN P0 |
| H-08 | Radio/network loss, latency or interference | Loss of command/telemetry | Local safe control; timeout; no network dependency for stop; clear offline mode | Link-loss/interference tests | OPEN P1 |
| H-09 | Camera capture while privacy disabled | Privacy violation | Opaque physical shutter; independent capture-power/data inhibit; visible state; default-off policy | Direct electrical and optical capture-inhibit test | OPEN P0 if camera fitted |
| H-10 | Personal data leakage or excessive retention | Privacy harm | Data minimisation; local storage; access control; retention/deletion policy; no face ID | Data-flow audit and storage inspection | OPEN P1 |
| H-11 | Malicious/unauthorised control or update | Unexpected motion, data compromise | Authenticated control; signed updates; rollback; least privilege; secure boot where supported | Threat-based penetration and update tests | OPEN P0 |
| H-12 | Unsafe service/charging/recovery | Shock, motion, fire | Isolate power; service state; charge interlock; documented recovery and qualified handling | Service and charging procedure validation | OPEN P0 |
| H-13 | Unapproved component/source substitution | Unknown safety/provenance | Exact MPN/site/lot lock; incoming inspection; ECN; no substitution | BOM-to-as-built audit | OPEN P0 |
| H-14 | AI hallucination or model failure | Wrong status/action | AI advisory only; deterministic guardrails; confidence thresholds; user confirmation for consequential actions | Model/system fault tests and logs | OPEN P1 |

## 3. Safety architecture requirements
1. Motion is disabled by default at power-up, reset, service and charging states.
2. Emergency stop and motion inhibit shall not rely solely on the application process, AI model, wireless network or cloud.
3. Safety supervisor owns motion permission; application provides requests only.
4. Watchdog expiry, stale commands, invalid sensor/feedback state and critical faults transition to fault-latched safe state.
5. Reset shall not automatically resume motion; deliberate user action and successful self-check are required.
6. Battery/charging architecture shall include coordinated protection and thermal/fault controls supported by component evidence.
7. Exposed moving/pinch parts shall be guarded or otherwise controlled by a documented risk assessment.
8. AI confidence/uncertainty shall be surfaced to deterministic logic; no unverified AI event detector is treated as a safety-rated sensor.

## 4. Cybersecurity threat model (initial)
**Assets:** motion authority, firmware, boot chain, configuration, user credentials, sensor streams, event records, update packages, radio links, model files and provenance records.

**Trust boundaries:** external user/network ↔ robot radio interface; application compute ↔ motion controller; update media ↔ boot/update process; sensors ↔ perception stack; factory programming/diagnostic access ↔ production configuration.

**Threat actors/events:** unauthorised local user, compromised home network, malicious update/file, vulnerable dependency, exposed debug port, supply-chain compromise, credential theft, denial of service, replay/spoofed command, accidental misconfiguration.

| Threat ID | Threat | Required controls | Evidence |
|---|---|---|---|
| T-01 | Unauthenticated motion command | Mutual/authenticated control, authorisation and replay protection | Protocol/security tests |
| T-02 | Compromised application sends unsafe commands | Independent motion supervisor, bounded commands, watchdog and hard inhibit | Interface fault injection |
| T-03 | Malicious or downgraded firmware/model | Signed artefacts, version allow-list, anti-rollback where feasible, verified recovery | Update/recovery tests |
| T-04 | Debug/service port abuse | Disable/lock production debug; authenticated service mode; physical access controls | Port and configuration audit |
| T-05 | Dependency/model supply-chain compromise | SBOM, hashes, licence and origin review; pinned versions; vulnerability review | Reproducible dependency audit |
| T-06 | Data exfiltration or privacy misuse | Local-first data path, minimum collection, access control, retention/deletion | Network and storage audit |
| T-07 | Denial of service / network loss | Local safety authority and deterministic safe state | Offline and stress tests |
| T-08 | Secrets exposed in source/logs | No embedded credentials; secret handling and redaction | Static scan and log review |

## 5. Privacy requirements
- Face identification is prohibited.
- Camera fitment remains undecided. If included, an opaque shutter and independent capture inhibit are mandatory design requirements.
- Privacy state must be explicit, observable and fail-safe; software UI alone is insufficient.
- Audio capture is not assumed or approved.
- Data collected, purpose, location, access, retention and deletion must be documented before user trials.
- No unapproved cloud, remote analytics or third-party telemetry dependency.

## 6. Supply-chain and cyber provenance
Apply the strict Non-China policy to hardware, compute, sensors, firmware, models/weights, cloud, platforms, tools, production equipment, materials and sub-tier inputs. Record exact version/hash, licence, publisher, build source, update channel and dependency tree. Unsupported origin or ownership evidence is HOLD.

## 7. Residual risk and open work
No risk is marked closed. Exact risk scoring, safety integrity allocation, E-stop topology, braking, battery containment, enclosure/guard design, security protocol, cryptographic implementation, update mechanism and penetration testing depend on final component and software architecture. Standards applicability and conformity route must be assessed for each intended market by competent specialists before any compliance claim.

## 8. Release
This preliminary analysis defines hazards and required controls; it does not demonstrate implementation or acceptable residual risk. **HOLD — NOT FOR MANUFACTURE / NOT FOR UNSUPERVISED USE.**
