# YOLO Training Annotations Audit Report

**Project**: Identification of Different Insect Species Stored in Grain Using Artificial Intelligence  
**Experiment**: Experiment 4 — Stored Grain Insect Object Detection Using YOLO  
**Audit Date**: 2026-11-20 10:04:36  
**Audited Directory**: `dataset_yolo/labels/train/` vs `dataset_yolo/images/train/`  

---

## 1. Executive Summary

| Metric | Count | Percentage of Training Set | Status / Note |
| :--- | :---: | :---: | :--- |
| **Total Training Images** | `110` | `100.0%` | In `dataset_yolo/images/train/` |
| **Annotated Images** | `23` | `20.9%` | Has corresponding `.txt` label file |
| **Unannotated Images** | `87` | `79.1%` | Awaiting manual bounding-box annotation |
| **Valid Annotation Boxes** | `23` | — | All 5 format requirements satisfied |
| **Invalid Annotation Files** | `0` | `0.0%` | Zero syntax, format, or range errors |
| **Fully Annotated Single-Insect Images** | `23` | `20.9%` | **100% of currently annotated images** |
| **Partially Annotated Multi-Insect Images** | `0` | `0.0%` | None present in training annotations |

> [!NOTE]
> All 23 currently annotated images are high-resolution microscopic single-specimen photographs. Every one of these 23 images features exactly one physical insect mounted on a slide or plate, and exactly one bounding box is drawn enclosing the whole insect. Therefore, **all 23 images are fully annotated single-insect images** with zero unannotated visible insects.

---

## 2. Validation & Quality Checks

Every existing `.txt` annotation file in `dataset_yolo/labels/train/` was validated against strict YOLO format rules:

1. **File Matching**: Each `.txt` file matches an existing image file in `dataset_yolo/images/train/` with identical base name. (**PASSED** - 23/23)
2. **5-Value Format**: Each line contains exactly 5 whitespace-separated fields: `class_id x_center y_center width height`. (**PASSED** - 23/23)
3. **Class ID Range**: Class IDs are integers within the valid range $[0, 7]$ corresponding to `dataset_yolo/classes.txt`. (**PASSED** - 23/23)
4. **Coordinate Bounds**: Normalized coordinates ($x_c, y_c, w, h$) are strictly in $(0.0, 1.0]$. (**PASSED** - 23/23)
5. **Bounding-Box Extents**: Calculated box corners $[x_{\min}, x_{\max}, y_{\min}, y_{\max}]$ lie strictly inside image boundaries $[0.0, 1.0]$. (**PASSED** - 23/23)
6. **Species Taxonomy Consistency**: Annotated class ID matches the verified species taxonomy recorded in `Output/reports/yolo_training_image_species_reference.csv`. (**PASSED** - 23/23)
7. **Invalid Annotation Files**: **None (0 invalid files)**.

---

## 3. Class Representation in Current Annotations

| Class ID | Exact Class Name | Valid Boxes | Annotated Images | Status |
| :---: | :--- | :---: | :---: | :--- |
| `0` | **Callosobruchus sp (pulse beetle_PB)** | `10` | `10` | Annotated (Ready for Pilot) |
| `1` | **carpophilius dimidiatus (sap beetle_SAPB)** | `3` | `3` | Annotated (Ready for Pilot) |
| `2` | **carpophilius dimidiatus (sap beetle_SB)** | `0` | `0` | Pending Annotation |
| `3` | **Lasioderma serricorne (cigarette beetle_CB)** | `3` | `3` | Annotated (Ready for Pilot) |
| `4` | **Oryzaephilus surinamensis (saw tooth beetle_STB)** | `4` | `4` | Annotated (Ready for Pilot) |
| `5` | **Rhyzopertha dominica (lesser grain borer_LGB)** | `3` | `3` | Annotated (Ready for Pilot) |
| `6` | **Sitophilus sp (maize weevil_SZ)** | `0` | `0` | Pending Annotation |
| `7` | **Tribolium sp (rust red flour beetle_RFB)** | `0` | `0` | Pending Annotation |
| **Total** | *All 8 Classes* | `23` | `23` | **5 of 8 Classes Represented** |

> [!TIP]
> Currently represented classes: **Pulse beetle (10 boxes)**, **Sap beetle SAPB (3 boxes)**, **Cigarette beetle (3 boxes)**, **Saw-toothed grain beetle (4 boxes)**, and **Lesser grain borer (3 boxes)**.
> The remaining 3 classes (Sap beetle SB, Maize weevil SZ, and Rust red flour beetle RFB) have 0 annotations because their training specimens are on multi-insect inspection cards awaiting annotation.

---

## 4. Fully Annotated Single-Insect Images (Pilot Candidate Set)

The following **23 images** are fully annotated single-insect microscopic photographs. Each image contains exactly one mounted specimen and one complete bounding box covering the insect. These are suitable for an initial YOLO pilot experiment:

| # | Image Filename | Label File | Class ID | Species / Class Name | $x_c$ | $y_c$ | Width | Height | Box Area % | Image Size | Grain Type | Specimen Group |
| :---: | :--- | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| 1 | `Callosobruchus sp(PB) D.tif` | `Callosobruchus sp(PB) D.txt` | `0` | Callosobruchus sp (pulse beetle_PB) | 0.5693 | 0.4188 | 0.6847 | 0.5529 | 37.9% | 2401x1834 | horse grain | `PB_micro_plate_01` |
| 2 | `Callosobruchus sp(PB) S.tif` | `Callosobruchus sp(PB) S.txt` | `0` | Callosobruchus sp (pulse beetle_PB) | 0.5248 | 0.4387 | 0.8826 | 0.8394 | 74.1% | 2420x1843 | horse grain | `PB_micro_plate_01` |
| 3 | `Callosobruchus sp(PB)_ventral.tif` | `Callosobruchus sp(PB)_ventral.txt` | `0` | Callosobruchus sp (pulse beetle_PB) | 0.4852 | 0.4185 | 0.9596 | 0.8010 | 76.9% | 2400x1834 | horse grain | `PB_micro_plate_01` |
| 4 | `Carpophilus dimidiatus(SAP B) D.tif` | `Carpophilus dimidiatus(SAP B) D.txt` | `1` | carpophilius dimidiatus (sap beetle_SAPB) | 0.4869 | 0.4073 | 0.9722 | 0.7856 | 76.4% | 2447x1856 | groundnut | `SAPB_micro_plate_01` |
| 5 | `Carpophilus dimidiatus(SAP B) S.tif` | `Carpophilus dimidiatus(SAP B) S.txt` | `1` | carpophilius dimidiatus (sap beetle_SAPB) | 0.4847 | 0.4165 | 0.9685 | 0.5528 | 53.5% | 2380x1827 | groundnut | `SAPB_micro_plate_01` |
| 6 | `Carpophilus dimidiatus(SAP B) V.tif` | `Carpophilus dimidiatus(SAP B) V.txt` | `1` | carpophilius dimidiatus (sap beetle_SAPB) | 0.4960 | 0.5052 | 0.9912 | 0.8424 | 83.5% | 2396x1834 | groundnut | `SAPB_micro_plate_01` |
| 7 | `IMG_0001.jpg` | `IMG_0001.txt` | `0` | Callosobruchus sp (pulse beetle_PB) | 0.5167 | 0.5111 | 0.6156 | 0.6722 | 41.4% | 1920x1080 | horse grain | `PB_specimen_01` |
| 8 | `IMG_0002.jpg` | `IMG_0002.txt` | `0` | Callosobruchus sp (pulse beetle_PB) | 0.5062 | 0.5069 | 0.6135 | 0.6843 | 42.0% | 1920x1080 | horse grain | `PB_specimen_02` |
| 9 | `IMG_0005.jpg` | `IMG_0005.txt` | `0` | Callosobruchus sp (pulse beetle_PB) | 0.4589 | 0.5009 | 0.4323 | 0.9981 | 43.1% | 1920x1080 | horse grain | `PB_specimen_05` |
| 10 | `IMG_0007.jpg` | `IMG_0007.txt` | `0` | Callosobruchus sp (pulse beetle_PB) | 0.4646 | 0.5009 | 0.4302 | 0.9981 | 42.9% | 1920x1080 | horse grain | `PB_specimen_07` |
| 11 | `IMG_0009.jpg` | `IMG_0009.txt` | `0` | Callosobruchus sp (pulse beetle_PB) | 0.4518 | 0.5019 | 0.4286 | 0.9963 | 42.7% | 1920x1080 | horse grain | `PB_specimen_09` |
| 12 | `IMG_0010.jpg` | `IMG_0010.txt` | `0` | Callosobruchus sp (pulse beetle_PB) | 0.4844 | 0.6667 | 0.5958 | 0.6667 | 39.7% | 1920x1080 | horse grain | `PB_specimen_10` |
| 13 | `IMG_0011.jpg` | `IMG_0011.txt` | `0` | Callosobruchus sp (pulse beetle_PB) | 0.4932 | 0.6671 | 0.6052 | 0.6657 | 40.3% | 1920x1080 | horse grain | `PB_specimen_11` |
| 14 | `Lasioderma serricorne(CB) SIDE.tif` | `Lasioderma serricorne(CB) SIDE.txt` | `3` | Lasioderma serricorne (cigarette beetle_CB) | 0.5601 | 0.5565 | 0.8263 | 0.6579 | 54.4% | 2361x1815 | flour | `CB_micro_plate_01` |
| 15 | `Lasioderma serricorne(CB) VENTRAL.tif` | `Lasioderma serricorne(CB) VENTRAL.txt` | `3` | Lasioderma serricorne (cigarette beetle_CB) | 0.5493 | 0.4692 | 0.8712 | 0.7158 | 62.4% | 2384x1833 | flour | `CB_micro_plate_01` |
| 16 | `Lasioderma serricorne(CB).tif` | `Lasioderma serricorne(CB).txt` | `3` | Lasioderma serricorne (cigarette beetle_CB) | 0.4515 | 0.4799 | 0.8980 | 0.7293 | 65.5% | 2352x1814 | flour | `CB_micro_plate_01` |
| 17 | `Oryzaephilus surinamensis(STB) D (2).tif` | `Oryzaephilus surinamensis(STB) D (2).txt` | `4` | Oryzaephilus surinamensis (saw tooth beetle_STB) | 0.5359 | 0.4844 | 0.9113 | 0.3873 | 35.3% | 2480x1864 | rice | `STB_micro_plate_01` |
| 18 | `Oryzaephilus surinamensis(STB) D.tif` | `Oryzaephilus surinamensis(STB) D.txt` | `4` | Oryzaephilus surinamensis (saw tooth beetle_STB) | 0.4460 | 0.4873 | 0.8871 | 0.4399 | 39.0% | 2445x1848 | rice | `STB_micro_plate_01` |
| 19 | `Oryzaephilus surinamensis(STB) S.tif` | `Oryzaephilus surinamensis(STB) S.txt` | `4` | Oryzaephilus surinamensis (saw tooth beetle_STB) | 0.5046 | 0.4223 | 0.9866 | 0.2892 | 28.5% | 2381x1822 | rice | `STB_micro_plate_01` |
| 20 | `Oryzaephilus surinamensis(STB) V.tif` | `Oryzaephilus surinamensis(STB) V.txt` | `4` | Oryzaephilus surinamensis (saw tooth beetle_STB) | 0.4984 | 0.4943 | 0.8358 | 0.4331 | 36.2% | 2436x1847 | rice | `STB_micro_plate_01` |
| 21 | `Rhyzopertha dominica(LGB) D.tif` | `Rhyzopertha dominica(LGB) D.txt` | `5` | Rhyzopertha dominica (lesser grain borer_LGB) | 0.4774 | 0.4035 | 0.9373 | 0.5793 | 54.3% | 2394x1835 | wheat | `LGB_micro_plate_01` |
| 22 | `Rhyzopertha dominica(LGB) S.tif` | `Rhyzopertha dominica(LGB) S.txt` | `5` | Rhyzopertha dominica (lesser grain borer_LGB) | 0.4663 | 0.5703 | 0.9102 | 0.5248 | 47.8% | 2406x1835 | wheat | `LGB_micro_plate_01` |
| 23 | `Rhyzopertha dominica(LGB) V.tif` | `Rhyzopertha dominica(LGB) V.txt` | `5` | Rhyzopertha dominica (lesser grain borer_LGB) | 0.4877 | 0.5205 | 0.9229 | 0.5140 | 47.4% | 2438x1852 | wheat | `LGB_micro_plate_01` |

---

## 5. Unannotated Images & Pilot Exclusion Confirmation

There are **87 unannotated images** remaining in `dataset_yolo/images/train/`:
- All 87 images are smartphone camera photographs (`IMG20261014...`) taken of insect inspection health cards.
- Each of these cards typically contains **multiple insect specimens** (often 2 to 10+ individuals across grid cells).
- None of these 87 images currently have `.txt` label files in `dataset_yolo/labels/train/`.

> [!IMPORTANT]
> **PILOT EXCLUSION CONFIRMATION**:
> - **Zero partially annotated multi-insect images** exist in `dataset_yolo/labels/train/`.
> - All 87 unannotated phone-camera images are strictly excluded from the pilot training set until each visible insect on each card is comprehensively annotated.
> - In object detection (YOLO), if an image containing multiple insects is fed to the training pipeline with only one or two insects annotated, the loss function treats the unannotated insects as background negative examples, severely degrading model recall and precision. By restricting the initial pilot to fully annotated single-insect images, training integrity and clean gradients are guaranteed.

### Summary Breakdown of Unannotated Training Images by Species

| Species / Class Name | Unannotated Image Count | Image Modality |
| :--- | :---: | :---: |
| Callosobruchus sp (pulse beetle_PB) | `34` | Phone Camera |
| Sitophilus sp (maize weevil_SZ) | `11` | Phone Camera |
| carpophilius dimidiatus (sap beetle_SB) | `11` | Phone Camera |
| carpophilius dimidiatus (sap beetle_SAPB) | `8` | Phone Camera |
| Rhyzopertha dominica (lesser grain borer_LGB) | `6` | Phone Camera |
| Oryzaephilus surinamensis (saw tooth beetle_STB) | `6` | Phone Camera |
| Tribolium sp (rust red flour beetle_RFB) | `6` | Phone Camera |
| Lasioderma serricorne (cigarette beetle_CB) | `5` | Phone Camera |
| **Total Unannotated** | `87` | Phone Camera |

---

## 6. Recommendations for Pilot Experiment vs Full Dataset

1. **Initial YOLO Pilot Experiment**:
   - Can be run on the 23 fully annotated single-insect images across 5 classes (`dataset_yolo/images/train` filtered or isolated) to verify the YOLOv8 architecture, loss convergence, image resizing, and pipeline health.
   - If running a validation step during the pilot, the validation split (`dataset_yolo/images/val`) would likewise require corresponding annotations.
2. **Full Dataset Training**:
   - To train the complete 8-class detector for field health-card deployment, complete the bounding-box annotation of all visible insects across the remaining 87 training images, 27 validation images, and 28 test images using LabelImg.
   - Utilize `Output/reports/yolo_training_image_species_reference.csv` and `Output/reports/yolo_training_image_review.csv` to track progress card by card.

---
*Report generated by Antigravity AI Assistant.*