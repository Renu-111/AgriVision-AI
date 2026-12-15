# Preliminary 7-Class YOLOv8n Prediction & Error Review

**Reviewed Run**: [Runs/detect/yolo_7class_pilot/](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_pilot/) (`weights/best.pt`, Epoch `28`)  
**Validation Set**: `23` clean images (`70` ground-truth boxes across `7` classes; `SAPB` excluded, `test` set untouched)  
**Prediction Samples**: [val_predictions/](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_pilot/val_predictions/) | [val_batch0_pred.jpg](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_pilot/val_batch0_pred.jpg) | [val_batch1_pred.jpg](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_pilot/val_batch1_pred.jpg)  
**Plots**: [confusion_matrix_normalized.png](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_pilot/confusion_matrix_normalized.png) | [results.png](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_pilot/results.png)  
**Status**: Preliminary diagnostic review (not final scientific validation; no retraining or file edits performed)

---

## 1. Executive Summary

- **Localization Strength**: At `conf=0.25`, **`70 / 70` (`100%`)** of ground-truth insects in `val` were localized with `IoU >= 0.50` (`0` missed ground-truth boxes at `conf=0.25`), and microscopic slides achieved `IoU = 0.93–0.98`.
- **Two Primary Error Sources**:
  1. **Modality Domain Gap on Microscopic `.tif` Slides (`SB` & `RFB`)**: All `3` `SB` microscopic slides and all `4` `RFB` microscopic slides in `val` were localized accurately (`IoU 0.93–0.98`) but **100% misclassified** because `train` contained `0` microscopic `.tif` slides for `SB` and `RFB`.
  2. **Unannotated Insects in Validation Phone Images**: Several high-confidence "false positives" (e.g., `conf 0.80–0.93` on `IMG20261014120118.jpg`, `IMG20261014123915.jpg`, `IMG20261014122659.jpg`, `IMG20261014122738.jpg`, `IMG20261014123532.jpg`, `IMG20261014115031.jpg`) are actually **real insects left unboxed in the ground truth**, artificially lowering precision (`0.7879`).
- **Overfitting Check**: Training and validation losses (`box_loss`, `cls_loss`, `dfl_loss`) decreased together smoothly across all `30` epochs without divergence—indicating **no classic epoch-level overfitting**, though `SB` and `RFB` exhibit **modality overfitting** to phone-only backgrounds.

---

## 2. Concrete Examples from Validation Predictions

### A. Correct Detections
- **`IMG20261014120209.jpg` (`0: PB`)**: `8 / 8` ground-truth boxes detected cleanly (`0` false positives).
- **`IMG20261014120530.jpg` & `IMG20261014120615.jpg` (`3: STB`)**: `4 / 4` each detected cleanly (`0` false positives; `mAP@0.50 = 0.9950`).
- **`IMG20261014122058.jpg` (`5: SZ`)**: `4 / 4` weevils detected cleanly (`0` false positives; `mAP@0.50 = 0.9950`).
- **`IMG_0012.jpg` (`0: PB`, microscopic)**: `1 / 1` detected (`conf = 1.0`, `IoU >= 0.95`), benefiting from `10` microscopic `PB` training images.

### B. Missed Insects (Ground-Truth Recall vs. Confidence)
- At `conf = 0.25`, **`0` ground-truth boxes were missed** (`IoU >= 0.50` matched all `70` GT boxes).
- However, at higher confidence thresholds (captured in PR/mAP curves), **low-confidence true detections** (`conf 0.26–0.45`) drop out—e.g., `Tribolium sp(RFB) D (2).tif` (`conf=0.263`), `IMG20261014121325.jpg` GT#3 (`conf=0.283`), and `Carpophilus dimidiatus(SB) S.tif` (`conf=0.346`).

### C. Incorrect Class Predictions
- **Microscopic `SB` (`1`) — 3 / 3 misclassified**:
  - `Carpophilus dimidiatus(SB) DORSAL.tif` → predicted `0: PB` (`conf=0.801`, `IoU=0.962`)
  - `Carpophilus dimidiatus(SB) S.tif` → predicted `3: STB` (`conf=0.346`, `IoU=0.957`)
  - `Carpophilus dimidiatus(SB) V.tif` → predicted `4: LGB` (`conf=0.930`, `IoU=0.981`)
- **Microscopic `RFB` (`6`) — 4 / 4 misclassified**:
  - `Tribolium sp(RFB) D (2).tif` → predicted `0: PB` (`conf=0.263`, `IoU=0.953`)
  - `Tribolium sp(RFB) D.tif` → predicted `4: LGB` (`conf=0.380`, `IoU=0.952`, plus `2: CB` duplicate box)
  - `Tribolium sp(RFB) S .tif` → predicted `4: LGB` (`conf=0.833`, `IoU=0.932`, plus `3: STB` duplicate box)
  - `Tribolium sp(RFB) V.tif` → predicted `4: LGB` (`conf=0.962`, `IoU=0.950`)
- **Phone Misclassifications**:
  - `IMG20261014121325.jpg` (`2: CB`): GT#3 predicted `0: PB` (`conf=0.283`, `IoU=0.891`).
  - `IMG20261014115031.jpg` (`4: LGB`): GT#7 predicted `1: SB` (`conf=0.417`, `IoU=0.752`).
  - `IMG20261014124026.jpg` (`0: PB`): Predicted both `0: PB` and `5: SZ` (`conf=0.446`, `IoU=0.913`) on the same beetle.

### D. Inaccurate / Extra Bounding Boxes & Background False Positives
- **Dual-class overlapping boxes** (due to class-specific NMS `agnostic_nms=False`): Seen on `IMG20261014124026.jpg`, `Tribolium sp(RFB) D.tif`, and `Tribolium sp(RFB) S .tif`.
- **Background debris false positives**: `IMG20261014121929.jpg` (`SZ`, `2` small debris boxes at `conf=0.347, 0.303`) and `IMG20261014122322.jpg` (`PB`, `1` debris box as `LGB` at `conf=0.306`).
- **Unannotated insect "false positives"**: High-confidence detections on real unboxed insects in `IMG20261014120118.jpg` (`2` extra `PB`, `conf=0.928`), `IMG20261014123915.jpg` (`4` extra `PB`, `conf=0.27–0.83`), `IMG20261014122659.jpg` (`1` extra `SB`, `conf=0.899`), `IMG20261014122738.jpg` (`2` extra `SB`, `conf=0.80–0.89`), `IMG20261014123532.jpg` (`2` extra `RFB`, `conf=0.81–0.87`), and `IMG20261014115031.jpg` (`3` extra `LGB`, `conf=0.28–0.59`).

---

## 3. Per-Class Weakness Summary (`0–6`)

| Pilot ID | Class | `mAP@0.50` | Main Weaknesses Observed |
| :---: | :--- | :---: | :--- |
| `0` | `Callosobruchus sp (pulse beetle_PB)` | `0.8844` | Strong recall (`0.9524`); precision (`0.7774`) lowered mainly by unboxed `PB` beetles in `120118`/`123915` and occasional `PB` predictions on dark microscopic `SB`/`RFB` slides. |
| `1` | `carpophilius dimidiatus (sap beetle_SB)` | `0.5395` | **Severe microscopic domain gap**: `0` microscopic `SB` images in `train`, causing `3/3` microscopic `val` slides to be misclassified (`PB`, `STB`, `LGB`). Phone detections (`122659`, `122738`) were accurate. |
| `2` | `Lasioderma serricorne (cigarette beetle_CB)` | `0.9117` | Very small `val` sample (`1` phone image, `4` boxes); `1` box misclassified as `PB` at low confidence (`0.283`). |
| `3` | `Oryzaephilus surinamensis (saw tooth beetle_STB)` | `0.9950` | Strongest phone performance (`P=0.9531, R=1.0`); minor confusion only when `STB` fires falsely on microscopic `SB`/`RFB` or debris (`121929`). `val` has only `2` images (`8` boxes). |
| `4` | `Rhyzopertha dominica (lesser grain borer_LGB)` | `0.6143` | Lowest precision (`0.5342`): model frequently predicts `LGB` on elongated reddish-brown microscopic slides (`RFB` and `SB`), plus unboxed `LGB` beetles in `115031`. `val` has only `1` image (`8` boxes). |
| `5` | `Sitophilus sp (maize weevil_SZ)` | `0.9950` | Strongest overall (`P=0.9876, R=1.0, mAP50-95=0.8223`); minor debris FP on `121929` and duplicate `SZ` label on `124026`. `val` has only `2` images (`5` boxes). |
| `6` | `Tribolium sp (rust red flour beetle_RFB)` | `0.6537` | **Severe microscopic domain gap**: `0` microscopic `RFB` images in `train`, causing `4/4` microscopic `val` slides to be misclassified (mostly as `LGB`), while phone `RFB` (`123532`) was detected accurately (`9/9` + `2` unboxed). |

---

## 4. Overfitting Assessment (`results.png` & `results.csv`)

- **Epoch-Level Overfitting**: **Not observed.** Both training and validation losses declined in parallel over `30` epochs:
  - `box_loss`: `train` `1.43 → 0.90` vs. `val` `1.24 → 0.87–0.90`
  - `cls_loss`: `train` `6.30 → 0.93` vs. `val` `12.60 → 1.10`
  - `dfl_loss`: `train` `1.14 → 0.98` vs. `val` `1.13 → 0.975`
  - Validation `mAP@0.50` peaked cleanly at Epoch `28` (`0.7991` on `best.pt`).
- **Modality Overfitting**: Because `SB` and `RFB` had `0` microscopic `.tif` training examples (all `SB`/`RFB` `.tif` slides were placed in `val` due to single-plate specimen grouping), the model learned phone-only features for `SB` and `RFB` and failed to generalize to their microscopic `.tif` views.

---

## 5. Key Takeaways for Next Iteration

1. **Modality Balance**: Avoid placing `100%` of a species' microscopic `.tif` slides in `val` while `train` has only phone images (or train/evaluate phone and microscopic modalities separately).
2. **Inference Post-Processing**: Enabling `agnostic_nms=True` during inference will prevent dual-class overlapping boxes on the same insect.
3. **Validation Label Completeness**: `6` validation phone images (`120118`, `123915`, `122659`, `122738`, `123532`, `115031`) contain unboxed insects that the model already detects with high confidence—reviewing these will make validation precision much more accurate.
