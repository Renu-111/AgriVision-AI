# YOLO Pilot Dataset Preparation Report

**Project**: Identification of Different Insect Species Stored in Grain Using Artificial Intelligence  
**Experiment**: Experiment 4 — Stored Grain Insect Object Detection Using YOLO (Preliminary Pilot Pipeline)  
**Report Date**: 2026-11-20 10:26:02  
**Dataset Directory**: `dataset_yolo_pilot/`  
**Audit Reference**: `Output/reports/yolo_annotation_audit.md`  

---

## 1. Executive Summary

| Metric | Count | Description / Verification |
| :--- | :---: | :--- |
| **Total Images Copied** | `23` | Exactly matches the 23 verified annotations from the audit |
| **Total Bounding Boxes** | `23` | 100% verified single-insect annotations (1 box per image) |
| **Training Split Images** | `19` | 82.6% of pilot dataset (8 specimen groups, 5 classes) |
| **Validation Split Images** | `4` | 17.4% of pilot dataset (4 specimen groups, 1 class) |
| **Specimen Groups (Train)** | `8` | Strictly isolated in train (Zero overlap with val) |
| **Specimen Groups (Val)** | `4` | Strictly isolated in val (Zero overlap with train) |
| **Unannotated Images Copied** | `0` | Strictly excluded (0 images copied from unannotated set) |
| **Original Files Modified** | `0` | Original dataset, manifests, and splits remain 100% untouched |

> [!IMPORTANT]
> **PRELIMINARY PIPELINE EXPERIMENT ONLY**:
> This pilot dataset is prepared strictly for preliminary verification of the YOLO training pipeline, loss convergence, image resizing, and configuration validation. It contains only 23 single-insect micrographs across 5 classes and **is NOT sufficient for final model evaluation or deployment**.

---

## 2. Directory Structure

```
dataset_yolo_pilot/
├── classes.txt               # 8 classes in exact original order
├── data.yaml                 # YOLOv8 dataset configuration
├── images/
│   ├── train/                # 19 verified training micrographs
│   └── val/                  # 4 verified validation micrographs
└── labels/
    ├── train/                # 19 matching YOLO txt files + classes.txt
    └── val/                  # 4 matching YOLO txt files + classes.txt
```

---

## 3. Class Distribution Across Splits

| Class ID | Exact Class Name | Train Images | Train Boxes | Val Images | Val Boxes | Total Pilot Images | Status in Pilot |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `0` | **Callosobruchus sp (pulse beetle_PB)** | `6` | `6` | `4` | `4` | `10` | Included in Pilot |
| `1` | **carpophilius dimidiatus (sap beetle_SAPB)** | `3` | `3` | `0` | `0` | `3` | Included in Pilot |
| `2` | **carpophilius dimidiatus (sap beetle_SB)** | `0` | `0` | `0` | `0` | `0` | **No Annotations Available** |
| `3` | **Lasioderma serricorne (cigarette beetle_CB)** | `3` | `3` | `0` | `0` | `3` | Included in Pilot |
| `4` | **Oryzaephilus surinamensis (saw tooth beetle_STB)** | `4` | `4` | `0` | `0` | `4` | Included in Pilot |
| `5` | **Rhyzopertha dominica (lesser grain borer_LGB)** | `3` | `3` | `0` | `0` | `3` | Included in Pilot |
| `6` | **Sitophilus sp (maize weevil_SZ)** | `0` | `0` | `0` | `0` | `0` | **No Annotations Available** |
| `7` | **Tribolium sp (rust red flour beetle_RFB)** | `0` | `0` | `0` | `0` | `0` | **No Annotations Available** |
| **Total** | *All 8 Classes* | `19` | `19` | `4` | `4` | `23` | **5 of 8 Classes Present** |

---

## 4. Specimen-Group Distribution & Leakage Verification

To prevent data leakage, images belonging to the same specimen group (`specimen_group_id`) are never split across train and validation.

| Split | Specimen Group ID | Class ID | Species / Class Name | Image Count | Image Filenames |
| :--- | :--- | :---: | :--- | :---: | :--- |
| **TRAIN** | `CB_micro_plate_01` | `3` | Lasioderma serricorne (cigarette beetle_CB) | `3` | `Lasioderma serricorne(CB) SIDE.tif`<br>`Lasioderma serricorne(CB) VENTRAL.tif`<br>`Lasioderma serricorne(CB).tif` |
| **TRAIN** | `LGB_micro_plate_01` | `5` | Rhyzopertha dominica (lesser grain borer_LGB) | `3` | `Rhyzopertha dominica(LGB) D.tif`<br>`Rhyzopertha dominica(LGB) S.tif`<br>`Rhyzopertha dominica(LGB) V.tif` |
| **TRAIN** | `PB_micro_plate_01` | `0` | Callosobruchus sp (pulse beetle_PB) | `3` | `Callosobruchus sp(PB) D.tif`<br>`Callosobruchus sp(PB) S.tif`<br>`Callosobruchus sp(PB)_ventral.tif` |
| **TRAIN** | `PB_specimen_01` | `0` | Callosobruchus sp (pulse beetle_PB) | `1` | `IMG_0001.jpg` |
| **TRAIN** | `PB_specimen_02` | `0` | Callosobruchus sp (pulse beetle_PB) | `1` | `IMG_0002.jpg` |
| **TRAIN** | `PB_specimen_05` | `0` | Callosobruchus sp (pulse beetle_PB) | `1` | `IMG_0005.jpg` |
| **TRAIN** | `SAPB_micro_plate_01` | `1` | carpophilius dimidiatus (sap beetle_SAPB) | `3` | `Carpophilus dimidiatus(SAP B) D.tif`<br>`Carpophilus dimidiatus(SAP B) S.tif`<br>`Carpophilus dimidiatus(SAP B) V.tif` |
| **TRAIN** | `STB_micro_plate_01` | `4` | Oryzaephilus surinamensis (saw tooth beetle_STB) | `4` | `Oryzaephilus surinamensis(STB) D (2).tif`<br>`Oryzaephilus surinamensis(STB) D.tif`<br>`Oryzaephilus surinamensis(STB) S.tif`<br>`Oryzaephilus surinamensis(STB) V.tif` |
| **VAL** | `PB_specimen_07` | `0` | Callosobruchus sp (pulse beetle_PB) | `1` | `IMG_0007.jpg` |
| **VAL** | `PB_specimen_09` | `0` | Callosobruchus sp (pulse beetle_PB) | `1` | `IMG_0009.jpg` |
| **VAL** | `PB_specimen_10` | `0` | Callosobruchus sp (pulse beetle_PB) | `1` | `IMG_0010.jpg` |
| **VAL** | `PB_specimen_11` | `0` | Callosobruchus sp (pulse beetle_PB) | `1` | `IMG_0011.jpg` |

> [!NOTE]
> **Zero Specimen Group Overlap**: The intersection between train specimen groups and validation specimen groups is $\emptyset$ (empty set). Zero data leakage exists between splits.

---

## 5. Complete Itemized Manifest of Pilot Dataset

| Split | Image Filename | Label Filename | Class ID | Species Name | $x_c$ | $y_c$ | Width | Height | Box Area % | Grain | Specimen Group |
| :--- | :--- | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **TRAIN** | `Callosobruchus sp(PB) D.tif` | `Callosobruchus sp(PB) D.txt` | `0` | Callosobruchus sp (pulse beetle_PB) | 0.5693 | 0.4188 | 0.6847 | 0.5529 | 37.9% | horse grain | `PB_micro_plate_01` |
| **TRAIN** | `Callosobruchus sp(PB) S.tif` | `Callosobruchus sp(PB) S.txt` | `0` | Callosobruchus sp (pulse beetle_PB) | 0.5248 | 0.4387 | 0.8826 | 0.8394 | 74.1% | horse grain | `PB_micro_plate_01` |
| **TRAIN** | `Callosobruchus sp(PB)_ventral.tif` | `Callosobruchus sp(PB)_ventral.txt` | `0` | Callosobruchus sp (pulse beetle_PB) | 0.4852 | 0.4185 | 0.9596 | 0.8010 | 76.9% | horse grain | `PB_micro_plate_01` |
| **TRAIN** | `IMG_0001.jpg` | `IMG_0001.txt` | `0` | Callosobruchus sp (pulse beetle_PB) | 0.5167 | 0.5111 | 0.6156 | 0.6722 | 41.4% | horse grain | `PB_specimen_01` |
| **TRAIN** | `IMG_0002.jpg` | `IMG_0002.txt` | `0` | Callosobruchus sp (pulse beetle_PB) | 0.5062 | 0.5069 | 0.6135 | 0.6843 | 42.0% | horse grain | `PB_specimen_02` |
| **TRAIN** | `IMG_0005.jpg` | `IMG_0005.txt` | `0` | Callosobruchus sp (pulse beetle_PB) | 0.4589 | 0.5009 | 0.4323 | 0.9981 | 43.1% | horse grain | `PB_specimen_05` |
| **TRAIN** | `Carpophilus dimidiatus(SAP B) D.tif` | `Carpophilus dimidiatus(SAP B) D.txt` | `1` | carpophilius dimidiatus (sap beetle_SAPB) | 0.4869 | 0.4073 | 0.9722 | 0.7856 | 76.4% | groundnut | `SAPB_micro_plate_01` |
| **TRAIN** | `Carpophilus dimidiatus(SAP B) S.tif` | `Carpophilus dimidiatus(SAP B) S.txt` | `1` | carpophilius dimidiatus (sap beetle_SAPB) | 0.4847 | 0.4165 | 0.9685 | 0.5528 | 53.5% | groundnut | `SAPB_micro_plate_01` |
| **TRAIN** | `Carpophilus dimidiatus(SAP B) V.tif` | `Carpophilus dimidiatus(SAP B) V.txt` | `1` | carpophilius dimidiatus (sap beetle_SAPB) | 0.4960 | 0.5052 | 0.9912 | 0.8424 | 83.5% | groundnut | `SAPB_micro_plate_01` |
| **TRAIN** | `Lasioderma serricorne(CB) SIDE.tif` | `Lasioderma serricorne(CB) SIDE.txt` | `3` | Lasioderma serricorne (cigarette beetle_CB) | 0.5601 | 0.5565 | 0.8263 | 0.6579 | 54.4% | flour | `CB_micro_plate_01` |
| **TRAIN** | `Lasioderma serricorne(CB) VENTRAL.tif` | `Lasioderma serricorne(CB) VENTRAL.txt` | `3` | Lasioderma serricorne (cigarette beetle_CB) | 0.5493 | 0.4692 | 0.8712 | 0.7158 | 62.4% | flour | `CB_micro_plate_01` |
| **TRAIN** | `Lasioderma serricorne(CB).tif` | `Lasioderma serricorne(CB).txt` | `3` | Lasioderma serricorne (cigarette beetle_CB) | 0.4515 | 0.4799 | 0.8980 | 0.7293 | 65.5% | flour | `CB_micro_plate_01` |
| **TRAIN** | `Oryzaephilus surinamensis(STB) D (2).tif` | `Oryzaephilus surinamensis(STB) D (2).txt` | `4` | Oryzaephilus surinamensis (saw tooth beetle_STB) | 0.5359 | 0.4844 | 0.9113 | 0.3873 | 35.3% | rice | `STB_micro_plate_01` |
| **TRAIN** | `Oryzaephilus surinamensis(STB) D.tif` | `Oryzaephilus surinamensis(STB) D.txt` | `4` | Oryzaephilus surinamensis (saw tooth beetle_STB) | 0.4460 | 0.4873 | 0.8871 | 0.4399 | 39.0% | rice | `STB_micro_plate_01` |
| **TRAIN** | `Oryzaephilus surinamensis(STB) S.tif` | `Oryzaephilus surinamensis(STB) S.txt` | `4` | Oryzaephilus surinamensis (saw tooth beetle_STB) | 0.5046 | 0.4223 | 0.9866 | 0.2892 | 28.5% | rice | `STB_micro_plate_01` |
| **TRAIN** | `Oryzaephilus surinamensis(STB) V.tif` | `Oryzaephilus surinamensis(STB) V.txt` | `4` | Oryzaephilus surinamensis (saw tooth beetle_STB) | 0.4984 | 0.4943 | 0.8358 | 0.4331 | 36.2% | rice | `STB_micro_plate_01` |
| **TRAIN** | `Rhyzopertha dominica(LGB) D.tif` | `Rhyzopertha dominica(LGB) D.txt` | `5` | Rhyzopertha dominica (lesser grain borer_LGB) | 0.4774 | 0.4035 | 0.9373 | 0.5793 | 54.3% | wheat | `LGB_micro_plate_01` |
| **TRAIN** | `Rhyzopertha dominica(LGB) S.tif` | `Rhyzopertha dominica(LGB) S.txt` | `5` | Rhyzopertha dominica (lesser grain borer_LGB) | 0.4663 | 0.5703 | 0.9102 | 0.5248 | 47.8% | wheat | `LGB_micro_plate_01` |
| **TRAIN** | `Rhyzopertha dominica(LGB) V.tif` | `Rhyzopertha dominica(LGB) V.txt` | `5` | Rhyzopertha dominica (lesser grain borer_LGB) | 0.4877 | 0.5205 | 0.9229 | 0.5140 | 47.4% | wheat | `LGB_micro_plate_01` |
| **VAL** | `IMG_0007.jpg` | `IMG_0007.txt` | `0` | Callosobruchus sp (pulse beetle_PB) | 0.4646 | 0.5009 | 0.4302 | 0.9981 | 42.9% | horse grain | `PB_specimen_07` |
| **VAL** | `IMG_0009.jpg` | `IMG_0009.txt` | `0` | Callosobruchus sp (pulse beetle_PB) | 0.4518 | 0.5019 | 0.4286 | 0.9963 | 42.7% | horse grain | `PB_specimen_09` |
| **VAL** | `IMG_0010.jpg` | `IMG_0010.txt` | `0` | Callosobruchus sp (pulse beetle_PB) | 0.4844 | 0.6667 | 0.5958 | 0.6667 | 39.7% | horse grain | `PB_specimen_10` |
| **VAL** | `IMG_0011.jpg` | `IMG_0011.txt` | `0` | Callosobruchus sp (pulse beetle_PB) | 0.4932 | 0.6671 | 0.6052 | 0.6657 | 40.3% | horse grain | `PB_specimen_11` |

---

## 6. Known Limitations & Scientific Assessment

1. **Missing Classes in Annotations**:
   - Three of the eight target species have **zero annotations** in this pilot dataset:  
     * `Class 2`: *carpophilius dimidiatus (sap beetle_SB)*  
     * `Class 6`: *Sitophilus sp (maize weevil_SZ)*  
     * `Class 7`: *Tribolium sp (rust red flour beetle_RFB)*  
   - These species exist exclusively on multi-insect inspection cards awaiting manual annotation.
2. **Single-Group Representation for Classes 1, 3, 4, 5**:
   - Classes 1 (*SAPB*), 3 (*CB*), 4 (*STB*), and 5 (*LGB*) each have only **one specimen group** in the current 23 annotated images (`SAPB_micro_plate_01`, `CB_micro_plate_01`, `STB_micro_plate_01`, `LGB_micro_plate_01`).
   - Because Requirement 3 strictly forbids dividing a specimen group across train and validation, these four groups must reside entirely within the training split so that the model can be exposed to their features during training.
   - Consequently, the validation split currently tests generalization on held-out physical individuals of Class 0 (*Callosobruchus sp / pulse beetle*).
3. **Scope of Pilot Dataset**:
   - This pilot dataset is intended solely to verify the end-to-end YOLO training pipeline, data loading mechanics, loss calculation, and inference scripts.
   - It is **not suitable for assessing final object detector performance, recall across real-world grain inspection cards, or multi-insect counting** until the remaining 87 training images, 27 validation images, and 28 test images are fully annotated.

---
*Report generated by Antigravity AI Assistant.*