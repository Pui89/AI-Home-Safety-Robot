# AI HOME Event Rules Fast-Track — 2026-12-31

**Status: SOFTWARE CONTRACT / SIMULATION ONLY. NOT A VALIDATED AI MODEL. NOT HARDWARE PASS.**

## Implemented in this increment
- Deterministic multi-cue fall-like motion candidate rule; it does not diagnose a fall.
- Prolonged-inactivity candidate rule that requires confirmed occupancy and a configured duration.
- Door/window contact-state interpretation without intrusion or hazard claims.
- Audio-model evidence gate requiring explicit microphone authorization, model identity, SHA-256 weights identity, a VALIDATED status, and bounded class scores. This is a contract only: no audio capture, model inference, model validation, or notification transport is implemented.

All candidate events require human review. No output authorizes movement, braking, emergency calls, medical conclusions, or other actuation.

## Verification required
Run the repository test suite with:
```bash
python -m unittest discover -s tests -v
python -m compileall -q src tests
```
This change has not been executed by GitHub Actions. A GitHub API write is not a test run. The previously reported 33 Functional Core tests were run locally against a separately staged equivalent, not pulled-and-tested from this branch. Do not represent them as verification of this exact branch snapshot.

## Still HOLD / NOT PASS
| Capability | Software contract status | Evidence still required |
|---|---|---|
| Live camera/microphone | Not connected | Real drivers, permission tests, live data and privacy review |
| Fall/audio models | Fall-like rule prototype only; audio model not available | Validated model, lawful/consented data, independent test set, false-positive/negative and latency results |
| Phone notification | Payload only in Functional Core | Real local transport, delivery receipts, offline/retry/security tests |
| Navigation/motor/E-stop | Not implemented in this increment | Physical E-stop, power isolation, brake, obstacle and stopping-distance tests |
| Docking/battery/BMS | Not implemented in this increment | Exact component provenance, electrical/thermal/charging tests |
| Physical shutter/hardware inhibit | Software gate only | Physical shutter and independent capture-inhibit tests |

## Release boundary
Development software only. No EVT, DVT, PVT, manufacturing release, certification, or production authorization. Hardware-origin and supplier checks remain subject to PUI89 ZCOR-6; unknown provenance is HOLD.
