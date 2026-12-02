# AI HOME

# Real-World AI Closed-Loop Validation

Status: **Plan only**; no capability is validated by this document.

## Connected system
Real images/video + sensor metadata → rights/provenance → ground truth/annotation → perception → product task → bounded decision/action proposal → verification/safe hold → logs → metrics → validation report.

Record source/licence, asset ID/SHA-256, session/scene, timestamp, sensor/calibration, conditions, annotation/model/config versions, prediction, uncertainty, task result, action/result if physically available, failure code and metrics.

## Coverage
For each perception task, build real image/video coverage across 360° azimuth where the sensor layout supports it; front/rear/left/right/diagonal/top/low views; range bins; static/moving scenes; day/night, low light, backlight, glare, weather; occlusion, clutter, rare failures; multiple sites, objects and sensor units. Record FOV, overlap and blind zones. Video must have timestamps and temporal labels. Split by site/scene/session, never adjacent frames from one video across train/test.

## Metrics
Detection/classification: precision, recall, F1, AP/mAP, false positives/negatives by class/range/condition.
Segmentation: mIoU/class IoU.
Depth/geometry: MAE, RMSE, bias, valid-range rate.
Tracking: HOTA/IDF1 or task-appropriate score, ID switches and fragmentation.
Prediction: error by horizon, event lead time, missed/false alerts.
Uncertainty: calibration, risk-coverage and abstention quality.
System: end-to-end p50/p95 latency, FPS/throughput, memory, CPU/GPU/NPU utilization and power when measured.
Product task: success/completion, time, recovery, false-warning, missed-critical-event, near-miss and safe-stop rates.

## Gates
G0 rights: exact source/licence/version, commercial rights, attribution, provenance and privacy; exclude unclear/incompatible assets.
G1 annotation: written protocol, expert/quality review, disagreement handling.
G2 frozen split: leakage-resistant test set and reproducible baseline.
G3 offline/replay: same frozen test set, per-class and per-condition results, full-video temporal tests.
G4 integration: perception→task→decision→verification/logging; interface tests and safe fallback.
G5 physical: only with approved hardware, controlled staged trials, stop criteria, repeat runs and safety observer.
G6 release: acceptance thresholds set after pilot baseline/risk review; publish metrics, failures, hashes, limitations and reproducible report.

Simulation is supplementary, not real-world proof. Do not mark proposed/implemented/tested/validated without linked evidence. No paid services, purchases, installs, downloads or Actions runs without approval. Main remains untouched; work only in branch/Draft PR.


## Product-specific perception and task evidence

Indoor objects/room context; 360° corridor, doorway and corner obstacle awareness; depth/free space; video tracking; bounded route support. Use real condo lobby/corridor video, low robot-height viewpoints, glass, people, doors, clutter, varied lighting. Measure per-class AP/recall/F1, depth MAE/RMSE, free-space IoU, tracking HOTA/IDF1, coverage/blind zones, route success, near-miss, safe-stop and p95 latency. Privacy: no face identification, enforcement, or remote camera activation.

## Current acceptance status

Not yet validated by this plan. Record rights-verified asset counts, labelled image/video counts, baseline/candidate scores, hardware/software versions, trial counts, failures and evidence links before changing status.
