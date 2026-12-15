# Second YOLO Experiment Dataset Review & Preparation Analysis

**Project**: Identification of Different Insect Species Stored in Grain Using AI  
**Pilot Dataset Reviewed**: [dataset_yolo_7class_pilot/](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo_7class_pilot/) (`97` train, `23` val)  
**Source Metadata**: [splits_manifest.csv](file:///c:/Users/Renuka/Desktop/agri/annotations/splits_manifest.csv) | [dataset_manifest.csv](file:///c:/Users/Renuka/Desktop/agri/annotations/dataset_manifest.csv) | [manual_verification_required.csv](file:///c:/Users/Renuka/Desktop/agri/Output/reports/manual_verification_required.csv)  
**Date**: 2026-12-06  
**Safeguards**: Read-only analysis. No files modified, moved, deleted, or renamed; no annotations edited; no models retrained; `test` split untouched.

---

## 1. Current 7-Class Pilot Dataset: Phone vs. Microscopic Counts

| Pilot ID | Class Name | `train` Phone (`imgs` / `boxes`) | `train` Micro (`imgs` / `boxes`) | `val` Phone (`imgs` / `boxes`) | `val` Micro (`imgs` / `boxes`) | Modality Gap? |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| `0` | `Callosobruchus sp (pulse beetle_PB)` | `32` / `131` | `10` / `10` | `6` / `21` | `1` / `1` | Balanced |
| `1` | `carpophilius dimidiatus (sap beetle_SB)` | `11` / `47` | **`0` / `0`** | `2` / `7` | **`3` / `3`** | **CRITICAL (`val` micro only)** |
| `2` | `Lasioderma serricorne (cigarette beetle_CB)` | `5` / `39` | `3` / `3` | `1` / `4` | `0` / `0` | `val` phone only |
| `3` | `Oryzaephilus surinamensis (saw tooth beetle_STB)` | `6` / `24` | `4` / `4` | `2` / `8` | `0` / `0` | `val` phone only |
| `4` | `Rhyzopertha dominica (lesser grain borer_LGB)` | `6` / `60` | `3` / `3` | `1` / `8` | `0` / `0` | `val` phone only |
| `5` | `Sitophilus sp (maize weevil_SZ)` | `11` / `48` | `0` / `0` | `2` / `5` | `0` / `0` | Phone only (`0` micro anywhere) |
| `6` | `Tribolium sp (rust red flour beetle_RFB)` | `6` / `50` | **`0` / `0`** | `1` / `9` | **`4` / `4`** | **CRITICAL (`val` micro only)** |
| **Total** | **7 Classes** | **`77` / `399`** | **`20` / `20`** | **`15` / `62`** | **`8` / `8`** | — |

### Classes With Microscopic Images in Validation (`val`) but NONE in Training (`train`)
1. **Class `1` (`SB`)**: `3` microscopic `.tif` images in `val` (`Carpophilus dimidiatus(SB) DORSAL.tif`, `S.tif`, `V.tif`), **`0`** in `train`.
2. **Class `6` (`RFB`)**: `4` microscopic `.tif` images in `val` (`Tribolium sp(RFB) D (2).tif`, `D.tif`, `S .tif`, `V.tif`), **`0`** in `train`.

---

## 2. Complete Microscopic Image Inventory (7 Included Classes)

All `42` non-`SAPB` microscopic images in [dataset_manifest.csv](file:///c:/Users/Renuka/Desktop/agri/annotations/dataset_manifest.csv) (`0` unlisted files in `Original Images/`):

| Class | `specimen_group_id` | Split | In 7-Class Pilot? | Excluded / Unused Files & Reason |
| :---: | :--- | :---: | :---: | :--- |
| `0: PB` | `PB_micro_plate_01` (`7` `.tif`) | `train` | `3` yes, `4` no | `4` excluded anatomical close-ups (`D ABDOMEN.tif`, `D HEAD.tif`, `_abdomen.tif`, `_head_ventral.tif` — partial body segments only) |
| `0: PB` | `PB_specimen_01..13` (`13` `.jpg`) | `7` `train`, `1` `val`, `5` `test` | `7` `train`, `1` `val` | `5` in `test` (held out); `IMG_7023.CR3` unsupported raw format |
| `1: SB` | `SB_micro_plate_01` (`4` `.tif`) | **`val`** | `3` yes, `1` no | `Carpophilus dimidiatus(SB) S HEAD.tif` (partial head close-up; same `val` specimen group) |
| `2: CB` | `CB_micro_plate_01` (`5` `.tif`) | `train` | `3` yes, `2` no | `2` excluded anatomical close-ups (`ABDOMEN SIDE.tif`, `HEAD SIDE.tif`) |
| `3: STB` | `STB_micro_plate_01` (`6` `.tif`) | `train` | `4` yes, `2` no | `2` excluded anatomical close-ups (`S ABDOMEN.tif`, `S HEAD.tif`) |
| `4: LGB` | `LGB_micro_plate_01` (`4` `.tif`) | `train` | `3` yes, `1` no | `1` excluded anatomical close-up (`S HEAD.tif`) |
| `5: SZ` | — (`0` files) | — | — | No microscopic images exist for `SZ` |
| `6: RFB` | `RFB_micro_plate_01` (`4` `.tif`) | **`val`** | `4` yes, `0` no | None |

---

## 3. Validation Images With Unannotated Visible Insects & Incomplete Annotations

### 3.1 `6` Validation Images Flagged in Prediction Review (`dataset_yolo_7class_pilot/val/`)
In [yolo_7class_pilot_prediction_review.md](file:///c:/Users/Renuka/Desktop/agri/Output/reports/yolo_7class_pilot_prediction_review.md), the model detected clearly visible, unboxed insects (`conf 0.28–0.93`) in `6` validation phone images:
- `IMG20261014120118.jpg` (`0: PB`): `5` GT boxes (`2` unboxed `PB` detected at `conf=0.928`)
- `IMG20261014123915.jpg` (`0: PB`): `3` GT boxes (`4+` unboxed `PB` detected at `conf=0.27–0.83`)
- `IMG20261014122659.jpg` (`1: SB`): `4` GT boxes (`1` unboxed `SB` detected at `conf=0.899`)
- `IMG20261014122738.jpg` (`1: SB`): `3` GT boxes (`2` unboxed `SB` detected at `conf=0.80–0.89`)
- `IMG20261014123532.jpg` (`6: RFB`): `9` GT boxes (`2` unboxed `RFB` detected at `conf=0.81–0.87`)
- `IMG20261014115031.jpg` (`4: LGB`): `8` GT boxes (`3` unboxed `LGB` detected at `conf=0.28–0.59`)

### 3.2 Previously Excluded Incomplete/Unannotated Images (`7`-Class Scope)
- **`val` (`3` images)**: `IMG20261014122136.jpg` (`5: SZ`, missing label, dense cluster), `IMG20261014123758.jpg` (`0: PB`, `2` boxes on ~20-beetle cluster), `IMG20261014124121.jpg` (`0: PB`, `1` box on ~20-beetle cluster).
- **`train` (`2` images)**: `IMG20261014115840.jpg` (`0: PB`, missing label, `PB_specimen_01`), `IMG20261014124210.jpg` (`0: PB`, missing label, dense cluster).

---

## 4. Specimen-Group Leakage & Candidate Additional Training Images

1. **Specimen-Group Separation**:
   - All `4` `SB` microscopic `.tif` images belong to `SB_micro_plate_01` (`val`).
   - All `4` `RFB` microscopic `.tif` images belong to `RFB_micro_plate_01` (`val`).
   - **Moving any of these into `train` would leak the exact same physical insect across `train` and `val`**, violating specimen-group separation.
2. **Other Original Dataset Images Checked**:
   - `5` redundant duplicate phone files in [manual_verification_required.csv](file:///c:/Users/Renuka/Desktop/agri/Output/reports/manual_verification_required.csv) (`- Copy.jpg`, `(1).jpg`): **Cannot add** (binary/near-duplicates of existing images).
   - `1` raw camera file (`IMG_7023.CR3`): **Cannot add** (unsupported raw format).
   - `10` partial-body anatomical close-up `.tif` files (`HEAD`, `ABDOMEN`): **Not recommended** for whole-insect YOLO training.
   - **Conclusion**: **Zero** safe, unused whole-insect `SB` or `RFB` microscopic images exist in `Original Images/` to add to `train`.

---

## 5. Recommendations for the Second YOLO Experiment

1. **Fix `6` Validation Phone Annotations First**: Manually review and box the remaining clearly identifiable insects in `IMG20261014120118.jpg`, `123915.jpg`, `122659.jpg`, `122738.jpg`, `123532.jpg`, and `115031.jpg` so validation precision is measured fairly.
2. **Resolve the `SB` / `RFB` Microscopic Domain Shift Without Data Leakage**:
   - **Recommended Path (Phone-Only Primary Detector)**: Train and validate the second YOLOv8n experiment on **phone-camera images only** (`77` `train` / `15` `val` across all `7` classes, where both `train` and `val` cover all `7` classes without zero-shot modality mismatch), **or** report phone-only validation metrics separately from microscopic validation metrics.
   - **Alternative Path (If Microscopic Detection Is Required)**: Capture new, independent microscopic `.tif` specimens for `SB` and `RFB` (new `specimen_group_id`s) for `train` before including microscopic `val` plates.
3. **Inference Setting**: Use `agnostic_nms=True` during validation/prediction to eliminate dual-class overlapping boxes on the same insect.
4. **Do Not Add**: Do not add `- Copy.jpg` / `(1).jpg` duplicates, `IMG_7023.CR3`, or `HEAD`/`ABDOMEN` partial-body `.tif` close-ups to `train`, and do not move `SB_micro_plate_01` or `RFB_micro_plate_01` into `train`.
