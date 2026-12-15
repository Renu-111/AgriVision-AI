# Project Completion Report: Identification of Different Insect Species Stored in Grain Using AI

**Workspace**: `C:\Users\Renuka\Desktop\agri`  
**Date**: 2026-12-10  
**Status**: **Core Pipeline, YOLO Detection Integration & Documentation Complete** *(with held-out test annotation and `SAPB` 8-class expansion noted as remaining work)*

---

## 1. Dataset Overview & Integrity

- **Source Dataset**: `181` raw files in [Original Images/Health card/](file:///c:/Users/Renuka/Desktop/agri/Original%20Images/Health%20card/) (`134` phone `.jpg`, `46` microscopic `.tif`/`.jpg`, `1` `.CR3` raw), covering `8` stored-grain insect classes:
  - `0`: *Callosobruchus* sp. (`PB`)
  - `1`: *Carpophilus dimidiatus* (`SAPB` — groundnut)
  - `2`: *Carpophilus dimidiatus* (`SB` — flour)
  - `3`: *Lasioderma serricorne* (`CB`)
  - `4`: *Oryzaephilus surinamensis* (`STB`)
  - `5`: *Rhyzopertha dominica* (`LGB`)
  - `6`: *Sitophilus* sp. (`SZ`)
  - `7`: *Tribolium* sp. (`RFB`)
- **Deduplication & Specimen-Group Separation**:
  - `5` exact binary duplicate images (`- Copy.jpg`, `(1).jpg`) and `1` `.CR3` raw file were excluded via [manual_verification_required.csv](file:///c:/Users/Renuka/Desktop/agri/Output/reports/manual_verification_required.csv) (verified in [duplicate_and_empty_file_review.md](file:///c:/Users/Renuka/Desktop/agri/Output/reports/duplicate_and_empty_file_review.md)).
  - Group-stratified splits in [splits_manifest.csv](file:///c:/Users/Renuka/Desktop/agri/annotations/splits_manifest.csv) maintain **`0` `specimen_group_id` leakage** across `train` (`110`), `val` (`28`), and `test` (`27`).
- **Clean 7-Class YOLO Subsets** (`SAPB` excluded due to `4` train / `0` val boxes):
  - **Experiment 1** ([dataset_yolo_7class_pilot/](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo_7class_pilot/)): `97` `train` (`419` boxes) | `23` `val` (`70` boxes).
  - **Experiment 2** ([dataset_yolo_7class_exp2/](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo_7class_exp2/)): `97` `train` (`419` boxes) | `19` clean `val` (`47` boxes, with updated `SB` labels).

---

## 2. Model Methodology & Experiment Comparison

- **Classification Models (8-Class, Preserved Intact)**:
  - `Custom CNN`, `MobileNetV2` (ImageNet), and `ResNet50` (ImageNet-V2) in `Models/classification/`.
- **Object Detection (YOLOv8n Transfer Learning, 7-Class)**:
  - **Experiment 1** ([Runs/detect/yolo_7class_pilot/](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_pilot/)): Trained `30` epochs from `yolov8n.pt` (`best.pt` at Epoch `28`). Achieved **`mAP@0.50 = 0.7991`**, **`mAP@0.50:0.95 = 0.6259`**, `Precision = 0.7879`, `Recall = 0.8195` on the `23`-image validation set.
  - **Experiment 2** ([Runs/detect/yolo_7class_exp2/](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_exp2/)): Fine-tuned from Exp 1 `best.pt` on the `19`-image clean validation set (`9` epochs, early-stopped, `best.pt` at Epoch `1`).
  - **Apples-to-Apples Comparison on `19` Clean Val Images** ([final_model_comparison.md](file:///c:/Users/Renuka/Desktop/agri/Output/reports/final_model_comparison.md)):
    - **Experiment 1 `best.pt`**: `P=0.9163`, `R=0.7314`, **`mAP@0.50=0.7536`**, **`mAP@0.50:0.95=0.6144`**.
    - **Experiment 2 `best.pt`**: `P=0.8578`, `R=0.7260`, `mAP@0.50=0.7163`, `mAP@0.50:0.95=0.5468`.
  - **Selected Checkpoint**: **`Runs/detect/yolo_7class_pilot/weights/best.pt`** (outperforms Exp 2 across all 4 aggregate metrics and preserves `PB` localization).

---

## 3. Held-Out Test Evaluation Results

- **Pre-Evaluation Audit & Correction**:
  - Audited in [final_test_annotation_audit.md](file:///c:/Users/Renuka/Desktop/agri/Output/reports/final_test_annotation_audit.md); the mislabeled file `IMG20261014122502.txt` was corrected to class `0` (`PB`).
- **4-Class Complete-Subset Evaluation** ([final_yolo_test_results.md](file:///c:/Users/Renuka/Desktop/agri/Output/reports/final_yolo_test_results.md), [Runs/detect/yolo_final_test_eval/](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_final_test_eval/)):
  - Evaluated `Runs/detect/yolo_7class_pilot/weights/best.pt` on the **`12` completely annotated held-out test images (`27` ground-truth boxes)** covering `4` classes (`PB`, `SB`, `STB`, `RFB`), excluding the `13` partially annotated cluster images and `2` `SAPB` images.
  - **Overall (4-Class Complete Subset)**: **Precision `0.9759`**, **Recall `0.9931`**, **mAP@0.50 `0.9950`**, **mAP@0.50:0.95 `0.7966`**.
  - **Per-Class**: `PB` (`mAP50=0.9950`, `mAP50-95=0.8793`), `SB` (`mAP50=0.9950`, `mAP50-95=0.7769`), `STB` (`mAP50=0.9950`, `mAP50-95=0.6100`), `RFB` (`mAP50=0.9950`, `mAP50-95=0.9203`).
  - **Scope Note**: `CB`, `LGB`, and `SZ` had only partially annotated dense-cluster test images and were **not** evaluated in this 4-class complete subset.

---

## 4. Streamlit Application Integration (`app/`)

- Updated [app/model_loader.py](file:///c:/Users/Renuka/Desktop/agri/app/model_loader.py) and [app/main.py](file:///c:/Users/Renuka/Desktop/agri/app/main.py):
  - **Preserved Existing Features**: `Single Model Inference` (`ResNet50`, `MobileNetV2`, `Custom CNN`) and `Three-Model Comparison Benchmark` remain fully functional.
  - **Added**: `YOLOv8n Insect Detection (7-Class)` mode with confidence threshold slider (`0.10–0.90`, default `0.25`), `agnostic_nms` toggle (default `True`), bounding-box visualization, per-detection species/confidence table, and species count summary.
- **Verification**: Passed `py_compile` on both files, verified all 3 classifiers on `IMG20261014120530.jpg`, and verified YOLOv8n detection on `IMG20261014120530.jpg` (`4` `STB`), `IMG20261014122659.jpg` (`5` `SB`), and `IMG20261014122058.jpg` (`4` `SZ`).
- **Launch Command**:
  ```powershell
  streamlit run app\main.py
  ```

---

## 5. Limitations & Remaining Work

1. **4-Class Complete-Subset Test Scope**: Only `12` completely annotated test images (`PB`, `SB`, `STB`, `RFB`) were evaluated (`mAP@0.50 = 0.9950`); `CB`, `LGB`, and `SZ` had only partially annotated dense-cluster test images, so full 7-class held-out test benchmarking requires completing those cluster annotations or adding clean test images for `CB`, `LGB`, and `SZ`.
2. **`SAPB` Excluded (`7`-Class Detector)**: `Carpophilus dimidiatus (SAPB)` had only `4` training boxes and `0` validation boxes; collecting clean `SAPB` images (or merging `SAPB` + `SB`) is needed for full `8`-class detection.
3. **Microscopic Domain Gap (`SB` & `RFB`)**: `SB` and `RFB` had `0` microscopic `.tif` slides in `train` while `val` contained microscopic `.tif` plates (`SB_micro_plate_01`, `RFB_micro_plate_01`), limiting microscopic classification for those two species.
4. **Small Sample Size & Research Prototype Scope**: Results are experimental and require entomologist verification for any agricultural or regulatory use.
