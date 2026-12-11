# MRI Brain Tumor Segmentation

A reproducible starter research pipeline, independently developed for the biomedical engineering portfolio. **Current stage: tested synthetic baseline and data-integrity foundation.** The project title describes the intended research direction, not an implemented clinical detector.

## Run locally

Python 3.11; no downloads, credentials, GPU or third-party packages required.

```sh
python3 -m unittest discover -s tests -v
python3 pipeline.py --verify
# After an intentional tested source change:
python3 pipeline.py
python3 pipeline.py --verify
```

`src/method.py` defines the modality-specific generator, features and evaluation. `src/common.py` audits group-disjoint train/validation/test records, rejects exact duplicate payloads and evaluates fixed baselines. Reports include source/config/data hashes; `--verify` recomputes all bytes and fails on tampering or stale artifacts. `results/preview.json` contains one synthetic test example; the complete fixture set is regenerated in memory and its hash is recorded. Results in `results/` are measured on original synthetic fixtures only. No metrics are manually filled in. See [current report](results/report.md) and [data provenance](docs/DATA_PROVENANCE.md).

Daily GitHub Actions use read-only permissions and pinned actions to test and verify the committed report before rebuilding. They never push code, download patient data or spend on compute. The separately configured daily coding schedule selects substantive source improvements, runs full tests before normal pushes, follows hosted CI and updates the existing portfolio with the exact verified snapshot.

## Next steps

See DEVELOPMENT_BACKLOG.md. Real-data adapters, CNN/Transformer training, uncertainty and clinically meaningful evaluation require a verified release and suitable resources. No clinical use or diagnostic validity.

## December 11 — Physical spacing integrity
Voxel mL is derived from the declared XYZ spacing in millimetres rather than a separate hardcoded default. All reported physical volumes use that same value. Boolean/nonnumeric/nonpositive/nonfinite spacings or explicit voxel volumes and unrepresentable physical volumes fail explicitly. Independent anisotropic 2×3×4 mm and scaled-report tests preserve Dice/IoU and validation threshold. Default 1×1×2 mm phantoms and valid results unchanged. This is synthetic geometry metadata, not an MRI/NIfTI adapter or evidence of clinical validity. Next: reviewed release/annotation/orientation metadata before real images.
