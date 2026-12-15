# Dataset Readiness and Pre-Training Audit Report

**Project**: Identification of Different Insect Species Stored in Grain Using AI  
**Audit Date**: 2026-11-16  
**Audited Artifacts**:
- `annotations/train.csv` (119 records)
- `annotations/validation.csv` (29 records)
- `annotations/test.csv` (27 records)
- `Code/data/split_dataset.py`
- `Code/data/preprocess_images.py`
**Target Root**: `agri/`  
**Classification Readiness Verdict**: **READY FOR MODEL TRAINING**

---

## 1. Executive Summary & Audit Matrix

| Audit Check | Requirement | Result | Status |
| :--- | :--- | :---: | :---: |
| **Split File Existence** | `train.csv`, `validation.csv`, `test.csv` present in `annotations/` | Verified | **PASS** |
| **Physical File Existence** | All 175 image paths exist on disk in `Original Images/` | 175 / 175 (100%) | **PASS** |
| **Exclusion of Flagged Items**| 6 review records (5 duplicates + 1 raw) excluded from splits | 0 / 6 present in splits | **PASS** |
| **Data Leakage (Specimen Overlap)** | Zero specimen groups shared between train, val, test | 0 groups overlap (0.0%) | **PASS** |
| **Species Representation** | All 7 unified species represented in all three splits | 7 / 7 species in all splits | **PASS** |
| **Carpophilus Unification** | Unified biological label with preserved substrate metadata | SAPB (groundnut) / SB (flour) preserved | **PASS** |
| **RGB Conversion & Resizing** | All images convert to RGB and resize to (3, 224, 224) | 175 / 175 tested without error | **PASS** |
| **Augmentation Isolation** | Augmentations applied strictly during training mode | Inference is 100% deterministic | **PASS** |

---

## 2. Split Size Distribution

| Split Name | File Path | Total Images | Percentage | Specimen Groups | Function |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Training** | `annotations/train.csv` | **119** | 68.0% | 88 | Gradient descent weight optimization |
| **Validation** | `annotations/validation.csv` | **29** | 16.6% | 24 | Hyperparameter tuning & early stopping |
| **Testing** | `annotations/test.csv` | **27** | 15.4% | 24 | Final unbiased performance evaluation |
| **Total** | | **175** | **100.0%** | **136** | Complete verified dataset |

---

## 3. Species-Wise Distribution Across Splits

The 8 original catalog categories were unified into 7 biological species classes while preserving specimen identity:

| Unified Species | Common Name | Train (70%) | Validation (15%) | Test (15%) | Total Verified |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **_Callosobruchus sp._** | Pulse beetle | 48 | 9 | 13 | **70** |
| **_Carpophilus dimidiatus_** | Sap beetle (Combined) | 22 | 8 | 5 | **35** |
| *└ Subtype SAPB* | *Sap beetle (groundnut)* | *9* | *3* | *3* | *15* |
| *└ Subtype SB* | *Sap beetle (flour)* | *13* | *5* | *2* | *20* |
| **_Sitophilus sp._** | Maize weevil | 11 | 3 | 3 | **17** |
| **_Oryzaephilus surinamensis_** | Saw-toothed grain beetle | 12 | 2 | 2 | **16** |
| **_Tribolium sp._** | Rust red flour beetle | 6 | 5 | 2 | **13** |
| **_Lasioderma serricorne_** | Cigarette beetle | 10 | 1 | 1 | **12** |
| **_Rhyzopertha dominica_** | Lesser grain borer | 10 | 1 | 1 | **12** |
| **Total Images** | | **119** | **29** | **27** | **175** |

---

## 4. Modality Distribution Across Splits

| Modality | Train Set | Validation Set | Test Set | Total Images |
| :--- | :---: | :---: | :---: | :---: |
| **Smartphone Camera Photos (`phone`)** | 87 | 20 | 22 | **129** |
| **Microscopic Scans & Photos (`microscopic`)** | 32 | 9 | 5 | **46** |
| **Total** | **119** | **29** | **27** | **175** |

---

## 5. Verification of Specimen Independence (Zero Leakage)

- **Specimen Group Grouping**:
  - Microscopic plate multi-views (dorsal, ventral, head, abdomen) were grouped atomically (e.g. `PB_micro_plate_01`, `CB_micro_plate_01`).
  - Paired phone and microscopic photos of the same specimen were grouped under shared specimen IDs (`PB_specimen_01` to `PB_specimen_13`).
- **Mathematical Overlap Audit**:
  $$\text{Train Groups} \cap \text{Validation Groups} = \emptyset \quad (0 \text{ shared})$$
  $$\text{Train Groups} \cap \text{Test Groups} = \emptyset \quad (0 \text{ shared})$$
  $$\text{Validation Groups} \cap \text{Test Groups} = \emptyset \quad (0 \text{ shared})$$
- **Conclusion**: Zero data leakage between splits. Model evaluation on validation and test sets will represent true generalization rather than memorized specimens.

---

## 6. Verification of Excluded Records

The 6 records flagged for manual review in `Output/reports/manual_verification_required.csv` were checked against `train.csv`, `validation.csv`, and `test.csv`:

1. `Callosobruchus sp _PB/IMG20261014120045 (1).jpg` &rarr; **EXCLUDED** (Duplicate copy)
2. `Oryzaephilus surinamensis _STB/IMG20261014120449 - Copy.jpg` &rarr; **EXCLUDED** (Duplicate copy)
3. `Oryzaephilus surinamensis _STB/IMG20261014120530 - Copy.jpg` &rarr; **EXCLUDED** (Duplicate copy)
4. `Oryzaephilus surinamensis _STB/IMG20261014120657 - Copy.jpg` &rarr; **EXCLUDED** (Duplicate copy)
5. `Sitophilus sp _SZ/IMG20261014121658 - Copy.jpg` &rarr; **EXCLUDED** (Duplicate copy)
6. `Pulse beetle_Callosobruchus/IMG_7023.CR3` &rarr; **EXCLUDED** (Canon raw format)

**Audit Result**: 0 / 6 review records entered the training, validation, or test manifests.

---

## 7. Verification of *Carpophilus dimidiatus* Unification

- **Taxonomic Unification**:
  - Both `SAPB` and `SB` are mapped to the unified biological label `Carpophilus dimidiatus` (`unified_class_id: 1`).
- **Metadata Preservation**:
  - `subtype`: `SAPB` (15 images) and `SB` (20 images) are preserved in dedicated manifest columns.
  - `grain`: `groundnut` (for SAPB) and `flour` (for SB) are preserved.
  - `location`: `SHIVAMOGGA` is preserved.
- **Stratified Substrate Balance**:
  - `SAPB` (groundnut): 9 Train, 3 Val, 3 Test
  - `SB` (flour): 13 Train, 5 Val, 2 Test
  - The model will encounter both host substrates during training, preventing background confounding.

---

## 8. Preprocessing & Augmentation Pipeline Verification

Audited in `Code/data/preprocess_images.py`:
- **RGB Conversion**: Verified across all 175 images. Converts grayscale and TIFF alpha planes to 3 RGB channels.
- **Resizing**: Standardized to $(3, 224, 224)$.
- **Pixel Standardization**: $(X / 255.0 - \mu) / \sigma$ with ImageNet parameters ($\mu = [0.485, 0.456, 0.406]$, $\sigma = [0.229, 0.224, 0.225]$).
- **Augmentation Isolation**:
  - When `is_training=False`, difference between two passes on the same image is **0.000** (deterministic).
  - When `is_training=True`, stochastic flips, rotations ($\pm 15^\circ$), and subtle brightness/contrast jitter are applied.

---

## 9. Sample Limitations & Methodological Recommendations

1. **_Sitophilus sp._ Microscopic Absence**:
   - `Sitophilus sp.` has 0 microscopic images on disk.
   - *Recommendation*: For microscopic-only evaluation, evaluate on 6 classes; for combined and phone-camera evaluations, evaluate on all 7 classes.
2. **Small Validation and Test Sizes for Rare Species**:
   - *Lasioderma serricorne* (12 total: 10 train, 1 val, 1 test)
   - *Rhyzopertha dominica* (12 total: 10 train, 1 val, 1 test)
   - *Recommendation*: Due to having only 1 validation and 1 test sample, a single misclassification impacts per-class accuracy significantly. When evaluating models:
     - Report **Macro-averaged F1-Score** alongside overall accuracy.
     - Inspect the full **Confusion Matrix**.
     - Apply **weighted cross-entropy loss** or **class-balanced focal loss** during training.
     - Leverage transfer learning (e.g. pre-trained MobileNetV2 / ResNet50) rather than training from scratch.

---

## 10. Final Readiness Verdict

> [!NOTE]
> **READINESS STATUS: READY FOR MODEL TRAINING**
>
> All dataset preparation stages (inspection, duplicate detection, label verification, specimen grouping, data leakage prevention, stratified splitting, and image preprocessing) are **100% complete and verified**.
>
> The workspace is fully prepared for baseline CNN training and transfer learning experiments.
