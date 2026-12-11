# Ordered development backlog

1. Verify BraTS 2020 candidate terms/version/checksums and subject/slide/eye/study mapping; implement local adapter with independent integrity fixtures.
2. Add realistic nuisance/shift scenarios and independent baseline comparisons without tuning on test labels.
3. Add appropriate uncertainty and failure analysis after sample/group semantics are established.
4. Consider larger models only after reproducible real-data baseline and compute review.

Completed December 8: original modality-specific synthetic baseline, grouped splits, leak/hash checks, measured deterministic reports, tests, read-only daily workflow. Do not repeat starter creation as new work.

## December 11 — Physical spacing integrity
Voxel mL is derived from the declared XYZ spacing in millimetres rather than a separate hardcoded default. All reported physical volumes use that same value. Boolean/nonnumeric/nonpositive/nonfinite spacings or explicit voxel volumes and unrepresentable physical volumes fail explicitly. Independent anisotropic 2×3×4 mm and scaled-report tests preserve Dice/IoU and validation threshold. Default 1×1×2 mm phantoms and valid results unchanged. This is synthetic geometry metadata, not an MRI/NIfTI adapter or evidence of clinical validity. Next: reviewed release/annotation/orientation metadata before real images.
