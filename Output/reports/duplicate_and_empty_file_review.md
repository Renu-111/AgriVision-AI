# Duplicate and Empty File Review Report

**Project Root**: `C:\Users\Renuka\Desktop\agri`  
**Review Date**: 2026-12-10  
**Safeguards**: Read-only scan. Nothing was deleted or modified (`classes.txt`, `data.yaml`, CSVs, manifests, reports, valid annotations, original dataset, and trained models were all preserved).

---

## 1. Zero-Byte `.txt` Annotation Files in YOLO `labels/` Folders

Only **2** zero-byte `.txt` files were found across all YOLO label directories (`dataset_yolo/labels/`, `dataset_yolo_pilot/labels/`, `dataset_yolo_7class_pilot/labels/`):

| # | Exact File Path | Size | Reason Identified |
| :---: | :--- | :---: | :--- |
| 1 | [dataset_yolo/labels/train/IMG20261014124452.txt](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo/labels/train/IMG20261014124452.txt) | `0` bytes | Empty `.txt` label file for `SAPB` image intentionally left unannotated (excluded in [yolo_excluded_images.csv](file:///c:/Users/Renuka/Desktop/agri/Output/reports/yolo_excluded_images.csv)) |
| 2 | [dataset_yolo/labels/train/IMG20261014124505.txt](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo/labels/train/IMG20261014124505.txt) | `0` bytes | Empty `.txt` label file for `SAPB` image intentionally left unannotated (excluded in [yolo_excluded_images.csv](file:///c:/Users/Renuka/Desktop/agri/Output/reports/yolo_excluded_images.csv)) |

---

## 2. Confirmed True Binary Duplicate Images (Identical SHA-256)

SHA-256 comparison across `Original Images/` confirmed **5** exact binary duplicate images (all already excluded from `dataset_yolo/` and logged in [manual_verification_required.csv](file:///c:/Users/Renuka/Desktop/agri/Output/reports/manual_verification_required.csv)):

| # | Duplicate File Path | Identical Original File Path | Size (Bytes) | SHA-256 Prefix | Reason Identified |
| :---: | :--- | :--- | :---: | :---: | :--- |
| 1 | `Original Images/Health card/Callosobruchus sp _PB/IMG20261014120045 (1).jpg` | `Original Images/Health card/Callosobruchus sp _PB/IMG20261014120045.jpg` | `14,559,424` | `13032c9b564b92d5` | `(1)` filename pattern + identical SHA-256 hash |
| 2 | `Original Images/Health card/Oryzaephilus surinamensis _STB/IMG20261014120449 - Copy.jpg` | `Original Images/Health card/Oryzaephilus surinamensis _STB/IMG20261014120449.jpg` | `10,793,312` | `06470c316e344461` | `- Copy` filename pattern + identical SHA-256 hash |
| 3 | `Original Images/Health card/Oryzaephilus surinamensis _STB/IMG20261014120530 - Copy.jpg` | `Original Images/Health card/Oryzaephilus surinamensis _STB/IMG20261014120530.jpg` | `10,720,773` | `5072d0bd8adcabb8` | `- Copy` filename pattern + identical SHA-256 hash |
| 4 | `Original Images/Health card/Oryzaephilus surinamensis _STB/IMG20261014120657 - Copy.jpg` | `Original Images/Health card/Oryzaephilus surinamensis _STB/IMG20261014120657.jpg` | `13,519,957` | `ecaa8c5b63a00c44` | `- Copy` filename pattern + identical SHA-256 hash |
| 5 | `Original Images/Health card/Sitophilus sp _SZ/IMG20261014121658 - Copy.jpg` | `Original Images/Health card/Sitophilus sp _SZ/IMG20261014121658.jpg` | `9,179,585` | `3dde8a8f3016e704` | `- Copy` filename pattern + identical SHA-256 hash |

---

## 3. Suspected Filename-Pattern Matches That Are NOT Duplicates (Keep!)

These files match duplicate-like naming patterns (`(2)` or `_01`), **but SHA-256 hashing proves they are distinct images with unique content**:

| File Path | Size (Bytes) | SHA-256 Prefix | Verification Result |
| :--- | :---: | :---: | :--- |
| `Original Images/Health card/All species_Microscopic/Oryzaephilus surinamensis(STB) D (2).tif` *(+ YOLO copies)* | `13,868,500` | `288ea4c0574b7e56` | **Distinct image** (different hash from `D.tif`) — **Valid, keep** |
| `Original Images/Health card/All species_Microscopic/Tribolium sp(RFB) D (2).tif` *(+ YOLO copies)* | `13,190,732` | `e5cbc605f5aaf7d6` | **Distinct image** (different hash from `D.tif`) — **Valid, keep** |
| `Original Images/Health card/Carpophilus dimidiatus _SAP B/IMG20261014124722_01.jpg` *(+ `dataset_yolo/images/test/`)* | `12,785,984` | `cc8b91c4d25f6abf` | **Distinct burst-shot image** (different hash from `124722.jpg`) — **Valid, keep** |
| `Original Images/Health card/Carpophilus dimidiatus _SAP B/IMG20261014124723_01.jpg` *(+ `dataset_yolo/images/val/`)* | `9,590,088` | `65197b6f45a62a8d` | **Distinct burst-shot image** (different hash from `124723.jpg`) — **Valid, keep** |

---

## 4. Duplicate Annotation `.txt` Files

- **Identical-Content Annotation Files Within Any YOLO Label Split**: **0 found.**
- **Naming-Pattern Annotation Files (`(2)`)**:
  - `dataset_yolo/labels/train/Oryzaephilus surinamensis(STB) D (2).txt` (`38` bytes)
  - `dataset_yolo/labels/val/Tribolium sp(RFB) D (2).txt` (`38` bytes)
  - `dataset_yolo_pilot/labels/train/Oryzaephilus surinamensis(STB) D (2).txt` (`38` bytes)
  - `dataset_yolo_7class_pilot/labels/train/Oryzaephilus surinamensis(STB) D (2).txt` (`39` bytes)
  - `dataset_yolo_7class_pilot/labels/val/Tribolium sp(RFB) D (2).txt` (`39` bytes)
  - **Status**: **Valid annotations** paired with the distinct `(2).tif` microscopic images above (**do not delete**).
