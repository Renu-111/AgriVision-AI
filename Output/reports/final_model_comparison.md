# Final YOLO Model Comparison Report (Experiment 1 vs. Experiment 2)

**Project**: Identification of Different Insect Species Stored in Grain Using AI  
**Compared Checkpoints**:
- **Experiment 1**: [Runs/detect/yolo_7class_pilot/weights/best.pt](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_pilot/weights/best.pt) (`30` epochs from `yolov8n.pt`, best at Epoch `28`)
- **Experiment 2**: [Runs/detect/yolo_7class_exp2/weights/best.pt](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_exp2/weights/best.pt) (`9` epochs / early-stopped from Exp 1 `best.pt`, best at Epoch `1`)
**Date**: 2026-12-10

---

## 1. Side-by-Side Comparison on Original Respective Validation Sets

| Metric | Experiment 1 (`23` val imgs, `70` boxes, `7` classes) | Experiment 2 (`19` clean val imgs, `47` boxes, `6` classes*) |
| :--- | :---: | :---: |
| **Precision (`P`)** | `0.7879` | **`0.8578`** |
| **Recall (`R`)** | **`0.8195`** | `0.7260` |
| **mAP@0.50** | **`0.7991`** | `0.7163` |
| **mAP@0.50:0.95** | **`0.6259`** | `0.5468` |

*\*Note: Experiment 2's clean `val` set had `0` `LGB` (`4`) instances and `0` phone `RFB` (`6`) instances, making raw cross-set totals non-identical.*

---

## 2. Apples-to-Apples Comparison on the Exact Same 19-Image Clean Validation Set

To compare both checkpoints fairly without dataset-shift bias, Experiment 1 (`yolo_7class_pilot/weights/best.pt`) was also evaluated on `dataset_yolo_7class_exp2/data.yaml` (`19` images, `47` boxes):

### 2.1 Overall Metrics (`19` Clean Validation Images, `47` Instances)

| Metric | Experiment 1 (`yolo_7class_pilot/best.pt`) | Experiment 2 (`yolo_7class_exp2/best.pt`) | Winner |
| :--- | :---: | :---: | :---: |
| **Precision (`P`)** | **`0.9163`** | `0.8578` | **Experiment 1 (`+0.0585`)** |
| **Recall (`R`)** | **`0.7314`** | `0.7260` | **Experiment 1 (`+0.0054`)** |
| **mAP@0.50** | **`0.7536`** | `0.7163` | **Experiment 1 (`+0.0373`)** |
| **mAP@0.50:0.95** | **`0.6144`** | `0.5468` | **Experiment 1 (`+0.0676`)** |

### 2.2 Per-Class Metrics on the 19-Image Clean Validation Set

| Pilot ID | Class Name | Exp 1 `P` / `R` | Exp 1 `mAP50` / `50-95` | Exp 2 `P` / `R` | Exp 2 `mAP50` / `50-95` |
| :---: | :--- | :---: | :---: | :---: | :---: |
| `0` | `Callosobruchus sp (PB)` | **`0.7895`** / `0.9286` | **`0.9667`** / **`0.7912`** | `0.5555` / **`0.9824`** | `0.6797` / `0.5616` |
| `1` | `carpophilius dimidiatus (SB)` | **`0.8991`** / `0.7431` | `0.7088` / **`0.5787`** | `0.8943` / **`0.7500`** | **`0.7299`** / `0.5498` |
| `2` | `Lasioderma serricorne (CB)` | **`0.8398`** / `0.7500` | `0.8561` / `0.7589` | `0.8391` / `0.7500` | **`0.9117`** / **`0.7783`** |
| `3` | `Oryzaephilus surinamensis (STB)` | **`0.9692`** / `1.0000` | **`0.9950`** / **`0.7354`** | `0.8582` / `1.0000` | `0.9817` / `0.6816` |
| `4` | `Rhyzopertha dominica (LGB)` | *N/A (`0` val)* | *N/A* *(Exp 1 23-img: `0.6143`)* | *N/A (`0` val)* | *N/A* |
| `5` | `Sitophilus sp (SZ)` | `1.0000` / **`0.9664`** | `0.9950` / **`0.8223`** | `1.0000` / `0.8733` | `0.9950` / `0.7093` |
| `6` | `Tribolium sp (RFB)` | `1.0000` / `0.0000` | `0.0000` / `0.0000` *(Exp 1 23-img: `0.6537`)* | `1.0000` / `0.0000` | `0.0000` / `0.0000` |

---

## 3. Training Curve Analysis & Checkpoint Recommendation

- **Training Curves**:
  - **Experiment 1** ([results.png](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_pilot/results.png)): Smoothly converged over `30` epochs (`box_loss`, `cls_loss`, `dfl_loss` all declined in parallel on `train` and `val`), peaking at Epoch `28`.
  - **Experiment 2** ([results.png](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_exp2/results.png)): Fine-tuning from Exp 1's `best.pt` on the exact same `97` training images triggered early stopping at Epoch `9`, with Epoch `1` remaining the best checkpoint—confirming that further fine-tuning without new training data slightly degraded `PB` precision (`0.7895 → 0.5555`) and overall localization (`mAP50-95: 0.6144 → 0.5468`).

### **Selected Final Checkpoint**: `Runs/detect/yolo_7class_pilot/weights/best.pt` (Experiment 1)

**Selection Rationale** (not based on precision alone):
1. Superior across **all four** aggregate metrics (`P: 0.9163`, `R: 0.7314`, `mAP50: 0.7536`, `mAP50-95: 0.6144`) on the identical `19`-image clean validation set.
2. Higher bounding-box localization accuracy (`mAP50-95` higher by `+0.0676`).
3. Preserves strong `PB` performance (`mAP50 = 0.9667` vs `0.6797`) and avoids Experiment 2's `PB` false-positive drift on microscopic slides.
