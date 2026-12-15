# Experiment 4: Stored Grain Insect Object Detection Dataset Audit Report

**Project**: Identification of Different Insect Species Stored in Grain Using AI  
**Research Stage**: Experiment 4 — Object Detection Dataset Audit & Feasibility Analysis  
**Audit Date**: 2026-11-16 17:15:00  
**Target Output**: `Output/reports/object_detection_dataset_audit.md`  
**Status**: Completed — Ready for Research Alignment  

---

## 1. Executive Summary: Existence of Bounding-Box Annotations

* **Audit Search Performed**:
  A comprehensive recursive search across all directories in the project root (`C:\Users\Renuka\Desktop\agri`), including `Original Images/`, `annotations/`, `Excel/`, and `Output/`, was conducted for object detection files:
  * **YOLO Format (`.txt`)**: **Zero files found** ($0$).
  * **Pascal VOC XML (`.xml`)**: **Zero files found** ($0$).
  * **COCO JSON (`.json`)**: **Zero files found** ($0$).
  * **Coordinate Columns in Manifests/Excel**: Inspected all sheets in `Insect_Dataset_Working_Template.xlsx` (`Original_Excel`, `Image_Index`, `Reference_Summary`) and all CSVs in `annotations/`. **Zero bounding box coordinates** (`xmin`, `ymin`, `xmax`, `ymax`, `x_center`, `y_center`, `width`, `height`) exist.
* **Finding**:
  All existing records in the project are **strictly image-level taxonomic classification labels** (species, host grain, location, and phone vs. microscopic modality).
* **Conclusion**:
  **No bounding-box annotations exist in the dataset.** Manual bounding-box annotation is **100% required** before any YOLO object detection model can be trained.

---

## 2. Dataset Inventory & Usable Image Counts

Across the dataset directory `Original Images/Health card/`:

| Category / Filter Status | Count | Percentage | Status for Object Detection |
| :--- | :---: | :---: | :--- |
| **Total Files on Disk** | **181** | 100.0% | Starting inventory |
| **Unsupported Raw Files (`IMG_7023.CR3`)** | **1** | 0.55% | **Excluded**: Proprietary Canon camera raw data unreadable by standard computer vision pipelines |
| **Exact Duplicate Image Copies (`- Copy.jpg`, `(1).jpg`)** | **5** | 2.76% | **Excluded**: Redundant intra-folder byte copies identified via SHA-256 deduplication |
| **Total Valid, Non-Duplicate Images** | **175** | **96.69%** | **Usable Baseline**: All verified in `annotations/splits_manifest.csv` |
| &mdash; *Phone Camera Modality* | *129* | *71.27%* | High-resolution macro photos of specimens on health cards |
| &mdash; *Microscopic Scans & Photos* | *46* | *25.41%* | Microscopic slides and plate captures |

---

## 3. Image Suitability & Morphology Findings

A detailed visual and computer vision connected-component audit was conducted on all 175 valid images:

### 3.1 Single Insect vs. Multiple Insect Images

| Modality | Single Isolated Insect | Multiple Insects / Arranged Specimens | Anatomical Subparts (Head / Abdomen Only) | Primary Characteristics |
| :--- | :---: | :---: | :---: | :--- |
| **Phone Camera ($n = 129$)** | ~7 images (5.4%) | **122 images (94.6%)** | 0 images (0%) | Captured on light/white inspection health cards. Most images contain **multiple specimens (ranging from 2 to 18 distinct insect individuals or grain-insect clusters)**. This makes phone images prime candidates for object detection. |
| **Microscopic Images ($n = 46$)** | 21 images (45.7%) | 15 images (32.6%) | **10 images (21.7%)** | High-magnification dorsal/ventral views. However, **10 images depict detached anatomical subparts** rather than whole insects. |
| **Total Collection ($n = 175$)** | **~28 images** | **137 images** | **10 images** | **Broad variety of single and multi-object scenes**. |

### 3.2 Suitability Categorization for YOLO Bounding-Box Annotation

1. **Highly Suitable for Whole-Insect Bounding Boxes ($n = 165$ images)**:
   * **129 Phone Images**: Clearly visible insects with sharp contrast against light-colored health cards. Bounding boxes can be drawn around individual insects, separating them from surrounding grain debris.
   * **36 Whole-Body Microscopic Images**: Clear dorsal, ventral, and lateral orientations of complete insect bodies.
2. **Problematic / Requiring Special Protocol ($n = 10$ images)**:
   * **Anatomical Subparts in Microscopic Folder**:
     * `Callosobruchus sp(PB) D ABDOMEN.tif`
     * `Callosobruchus sp(PB) D HEAD.tif`
     * `Callosobruchus(PB)_abdomen.tif`
     * `Callosobruchus(PB)_head_ventral.tif`
     * `Carpophilus dimidiatus(SB) S HEAD.tif`
     * `Lasioderma serricorne (CB) ABDOMEN SIDE.tif`
     * `Lasioderma serricorne(CB) HEAD SIDE.tif`
     * `Oryzaephilus surinamensis(STB) S ABDOMEN.tif`
     * `Oryzaephilus surinamensis(STB) S HEAD.tif`
     * `Tribolium sp (RFB) S ABDOMEN.tif`
   * *Risk*: Labeling an isolated insect head or abdomen as a general insect class (`Callosobruchus sp`) will degrade YOLO's feature learning, training the detector to trigger false positives on partial insect fragments rather than complete beetles.
   * *Recommendation*: Either exclude these 10 subpart images from the object-detection dataset, or create a distinct subcategory label (`insect_subpart`).
3. **Images Requiring Expert Verification**:
   * Overlapping clusters where two insects touch or occlude one another.
   * Fine distinction between `carpophilius dimidiatus (sap beetle_SAPB)` and `carpophilius dimidiatus (sap beetle_SB)` when multiple beetles are present in a single frame.

---

## 4. Why Manual Bounding-Box Annotation is Necessary

* **Classification vs. Detection**: Classification models (Experiments 1–3) take an entire image and output a single global label vector. Object detection models (YOLO) require exact spatial coordinates $[x_{\text{center}}, y_{\text{center}}, w, h]$ for **every individual insect instance** within the image.
* **Multi-Instance Nature**: Because our phone images contain multiple insects per frame (e.g., 5 to 15 beetles on a single card), a classification model cannot tell the user *where* each insect is, nor can it count them. Only bounding-box annotations will enable YOLO to learn:
  1. **Localization**: Where the insect is situated against the background grain card.
  2. **Classification**: Which species that specific localized bounding box belongs to.
  3. **Enumeration**: An automated count of infestation severity (e.g., "5 Pulse Beetles detected").

---

## 5. Recommended Annotation Format for YOLO

The industry-standard **YOLO Text Format (`.txt`)** is strongly recommended:

* For each image `image_name.jpg`, a companion text file `image_name.txt` is created with one line per annotated insect:
  ```text
  <class_id> <x_center> <y_center> <width> <height>
  ```
* All coordinate values are normalized floating-point numbers between $0.0$ and $1.0$:
  * $x_{\text{center}} = \frac{\text{bounding box center X}}{\text{image width}}$
  * $y_{\text{center}} = \frac{\text{bounding box center Y}}{\text{image height}}$
  * $\text{width} = \frac{\text{bounding box width}}{\text{image width}}$
  * $\text{height} = \frac{\text{bounding box height}}{\text{image height}}$

### Preserved 8-Class Mapping for YOLO:

| Class ID | Class Label / Name | Acronym | Common Name |
| :---: | :--- | :---: | :--- |
| `0` | `Callosobruchus sp (pulse beetle_PB)` | `PB` | Pulse Beetle |
| `1` | `carpophilius dimidiatus (sap beetle_SAPB)` | `SAPB` | Corn Sap Beetle (Groundnut) |
| `2` | `carpophilius dimidiatus (sap beetle_SB)` | `SB` | Corn Sap Beetle (Flour) |
| `3` | `Lasioderma serricorne (cigarette beetle_CB)` | `CB` | Cigarette Beetle |
| `4` | `Oryzaephilus surinamensis  (saw tooth beetle_STB)` | `STB` | Sawtoothed Grain Beetle |
| `5` | `Rhyzopertha dominica (lesser grain borer_LGB)` | `LGB` | Lesser Grain Borer |
| `6` | `Sitophilus sp (maize weevil_SZ)` | `SZ` | Maize Weevil |
| `7` | `Tribolium sp (rust red flour beetle_RFB` | `RFB` | Rust Red Flour Beetle |

---

## 6. Recommended Annotation & Preparation Workflow

1. **Tooling Selection**:
   * Use a dedicated bounding-box annotation tool: **CVAT** (Computer Vision Annotation Tool), **LabelImg**, or **Roboflow**.
   * Configure the tool with the exact 8-class taxonomy above.
2. **Annotation Rules**:
   * **Tight Boxes**: Draw the bounding box strictly around the insect body and appendages (legs, antennae) without excessive background margins.
   * **Multiple Insects**: Label every individual insect visible in the image.
   * **Occluded / Overlapping Insects**: Draw separate bounding boxes for each insect even if partially overlapping.
   * **Subpart Policy**: Exclude the 10 detached head/abdomen microscopic images from the main whole-insect detector training set.
3. **Structured YOLO Directory Layout**:
   ```text
   dataset_yolo/
   ├── data.yaml                     # Class names and split paths
   ├── images/
   │   ├── train/                    # 119 images
   │   ├── val/                      # 29 images
   │   └── test/                     # 27 images
   └── labels/
       ├── train/                    # Matching .txt files
       ├── val/
       └── test/
   ```

---

## 7. Potential Data Leakage Risks & Mitigation

1. **Specimen Multi-View Leakage**:
   * *Risk*: In our dataset, multiple phone photos were captured of the same specimen group from different distances or angles (e.g. `IMG20261014124722` vs `IMG20261014124722_01`). If one angle enters `train/` and another enters `val/`, the YOLO detector will memorize background paper textures and card lighting rather than insect morphology.
   * *Mitigation*: **Preserve the group-based splitting (`specimen_group_id`)** established in `annotations/splits_manifest.csv`. All images belonging to the same specimen group must remain strictly within the same split.
2. **Duplicate Image Leakage**:
   * *Mitigation*: The 5 duplicate copy files identified by SHA-256 deduplication must remain permanently excluded.
3. **Test Set Contamination**:
   * *Mitigation*: The 27 test images in `annotations/test.csv` must be labeled for final evaluation only and must never be accessed during YOLO training or hyperparameter tuning.

---

## 8. Dataset Sufficiency Analysis for YOLO

| Criterion | Evaluation | Assessment & Recommendations |
| :--- | :--- | :--- |
| **Total Image Count** | 165 usable whole-body images (119 train, 29 val, 27 test) | **Limited for a complex 8-class object detector**. Standard YOLO models typically benefit from 100+ images *per class*. |
| **Instance Count Multiplier** | Because phone images contain multiple insects (2 to 18 per image), annotating all individuals will yield an estimated **400 to 700 total bounding box instances**. | **Sufficient for a feasibility study / transfer learning**. Pretrained YOLOv8n or YOLO11n weights (from MS COCO) provide initial edge and objectness features. |
| **Class Imbalance** | Classes 3 (`CB`) and 5 (`LGB`) have only 10 training images each; Class 7 (`RFB`) has only 6 training images. | Minority classes may have low recall. Mosaic data augmentation and transfer learning will be essential. |
| **Feasibility Verdict** | **FEASIBLE WITH PRETRAINED YOLO**: A transfer-learning experiment using YOLOv8n or YOLO11n is scientifically feasible and highly valuable for grain pest localization once bounding boxes are annotated. |

---

## 9. Next Steps Requiring Approval

1. **Confirm Annotation Approach**: Review whether you wish to manually annotate bounding boxes using an external labeling tool (such as LabelImg or CVAT) or generate bounding-box candidate proposals using computer-vision contouring for human review.
2. **Subpart Decision**: Confirm the exclusion of the 10 detached anatomical microscopic images (`HEAD`, `ABDOMEN`) from the whole-insect object detection benchmark.
3. **Wait for Approval**: No YOLO training or dataset folder restructuring will occur until approved.
