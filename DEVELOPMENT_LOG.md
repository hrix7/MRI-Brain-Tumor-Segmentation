# Development log

## December 8, 2026
Implemented the original CPU-only synthetic starter and evidence gates. Tests and deterministic artifact verification must pass before initial commit/push. No public biomedical data acquired, no clinical validity or real-data performance claimed.

## December 11 — Physical spacing integrity
Voxel mL is derived from the declared XYZ spacing in millimetres rather than a separate hardcoded default. All reported physical volumes use that same value. Boolean/nonnumeric/nonpositive/nonfinite spacings or explicit voxel volumes and unrepresentable physical volumes fail explicitly. Independent anisotropic 2×3×4 mm and scaled-report tests preserve Dice/IoU and validation threshold. Default 1×1×2 mm phantoms and valid results unchanged. This is synthetic geometry metadata, not an MRI/NIfTI adapter or evidence of clinical validity. Next: reviewed release/annotation/orientation metadata before real images.
