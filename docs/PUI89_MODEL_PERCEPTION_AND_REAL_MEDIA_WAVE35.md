# AI HOME — Multi-Model Perception & Real-Media Integration (Wave 35)

## P03 — Privacy-preserving multimodal hazard-scene perception
Candidate stack: Grounding DINO / RT-DETR / D-FINE detection; SAM 2.1 / SegFormer / Mask2Former segmentation; DINOv2 / Perception Encoder features; MMTracking for temporal scene continuity. RGB/depth/thermal modalities are separate inputs with late-fusion evidence.

## P04 — Edge inference and sensor-quality safeguards
Candidate stack: MobileNetV3 / ConvNeXt-T compact encoders; Anomalib for anomaly cues; XGBoost/logistic-regression quality gates; MC dropout/conformal calibration; blur, obstruction, sensor-dropout and modality-health rules.

## Real media required
Capture permissioned indoor stills and clips from condo common areas only: lobby, corridors, doorways, lifts/common spaces, floor hazards and obstacles. Use RGB/depth/thermal synchronized clips where hardware exists. Privacy-screen and minimize incidental personal data; labels describe hazards and person-presence zones only.

## Use boundary
No face ID, identity recognition/inference, household surveillance, enforcement or remote camera activation. No target-device latency/power claims without real hardware measurements. All model candidates remain HOLD/DISCOVERY_ONLY.