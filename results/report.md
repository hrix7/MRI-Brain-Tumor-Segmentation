# Verified synthetic starter benchmark

Original two-channel 12×12×8 phantoms; validation-selected mean-channel threshold, Dice/IoU and physical-volume error. Not BraTS data or tumor detection.

Original synthetic fixtures only; no clinical performance.

```json
{
  "threshold": 0.5,
  "selection_split": "validation",
  "candidate_thresholds": [
    0.3,
    0.4,
    0.5,
    0.6,
    0.7
  ],
  "validation_mean_dice": [
    0.23196167304826046,
    0.4685323055687605,
    0.7631077324375317,
    0.7219484565278957,
    0.5696356061804567
  ],
  "shape_xyz": [
    12,
    12,
    8
  ],
  "spacing_mm": [
    1.0,
    1.0,
    2.0
  ],
  "voxel_volume_ml": 0.002,
  "test_cases": [
    {
      "id": "volume-4",
      "dice": 0.7111111111111111,
      "iou": 0.5517241379310345,
      "reference_ml": 0.076,
      "predicted_ml": 0.10400000000000001,
      "absolute_volume_error_ml": 0.028
    },
    {
      "id": "volume-9",
      "dice": 0.6461538461538462,
      "iou": 0.4772727272727273,
      "reference_ml": 0.048,
      "predicted_ml": 0.082,
      "absolute_volume_error_ml": 0.034
    },
    {
      "id": "volume-14",
      "dice": 0.7899159663865546,
      "iou": 0.6527777777777778,
      "reference_ml": 0.12,
      "predicted_ml": 0.11800000000000001,
      "absolute_volume_error_ml": 0.002
    }
  ]
}
```

Split audit: {"records": 15, "groups": 15, "split_records": {"train": 9, "validation": 3, "test": 3}, "duplicate_payloads": 0, "group_overlap": 0}
Data SHA256: 4db8bd729716caa4a03a413c9cc06c685ce9f61eb61f5db414fd750766a156bd
