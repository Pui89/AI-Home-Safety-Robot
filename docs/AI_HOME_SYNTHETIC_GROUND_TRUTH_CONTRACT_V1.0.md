# AI HOME Synthetic Ground-Truth Contract V1.0

**Status:** SOFTWARE CONTRACT IMPLEMENTED / TEST EXECUTION NOT VERIFIED

Requires deterministic simulator identity/version/seed, world and sensor configuration hashes, payload SHA-256, coordinate frame, sensor/modality, asset provenance and licence approval. Rejects human annotation, pseudo-labels and manual corrections. Validates unique object instance IDs, normalized bounding boxes, visibility/occlusion fractions and 3D centers. The validator checks metadata and payload hash only; it does not generate images, prove simulator correctness, certify asset rights, or establish simulator-to-reality fidelity. Fifteen test methods are authored but not executed. No dataset or image payload was generated in this change.
