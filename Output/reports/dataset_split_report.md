# Dataset Splitting and Data Leakage Prevention Report

**Project**: Identification of Different Insect Species Stored in Grain Using AI  
**Source**: `annotations/dataset_manifest.csv` (Verified Records Only)  
**Total Images Processed**: 175  
**Total Unique Specimen Groups**: 136  
**Random Seed**: 42  

---

## 1. Split Distribution Overview

| Split Name | Image Count | Percentage | Specimen Groups | Purpose |
| :--- | :---: | :---: | :---: | :--- |
| **Train Set** | **119** | **68.0%** | 92 | Model weights optimization & training |
| **Validation Set** | **29** | **16.6%** | 22 | Hyperparameter tuning & early stopping |
| **Test Set** | **27** | **15.4%** | 22 | Final unbiased performance benchmark |
| **Total** | **175** | **100.0%** | **136** | Zero group leakage between splits |

---

## 2. Species Representation Across Splits

| species_unified | test | train | val | Total |
| --- | --- | --- | --- | --- |
| Callosobruchus sp. | 13 | 48 | 9 | 70 |
| Carpophilus dimidiatus | 5 | 22 | 8 | 35 |
| Lasioderma serricorne | 1 | 10 | 1 | 12 |
| Oryzaephilus surinamensis | 2 | 12 | 2 | 16 |
| Rhyzopertha dominica | 1 | 10 | 1 | 12 |
| Sitophilus sp. | 3 | 11 | 3 | 17 |
| Tribolium sp. | 2 | 6 | 5 | 13 |
| Total | 27 | 119 | 29 | 175 |

---

## 3. Modality Representation Across Splits

| image_modality | test | train | val | Total |
| --- | --- | --- | --- | --- |
| microscopic | 5 | 32 | 9 | 46 |
| phone | 22 | 87 | 20 | 129 |
| Total | 27 | 119 | 29 | 175 |

---

## 4. Carpophilus dimidiatus Unification & Metadata Preservation

- **Unified Label**: `Carpophilus dimidiatus` (Class ID 1)
- **Biological Ground Truth**: Both `SAPB` and `SB` represent the same species (*Carpophilus dimidiatus*).
- **Preserved Metadata**:
  - `subtype`: `SAPB` (15 images) vs `SB` (20 images)
  - `grain`: `groundnut` (for SAPB) vs `flour` (for SB)
- **Substrate Stratification**:
  - `SAPB` (groundnut) split: 11 train, 2 val, 2 test
  - `SB` (flour) split: 11 train, 6 val, 3 test

---

## 5. Representation Limitations & Research Takeaways

1. **Sitophilus sp. (Maize Weevil) Modality Limitation**:
   - `Sitophilus sp.` has **0 microscopic images** on disk (all 17 verified images are phone camera photos).
   - Microscopic-only experiments will evaluate the remaining 6 species.
2. **Small Class Sample Sizes**:
   - `Lasioderma serricorne` (12 total: 10 train, 1 val, 1 test) and `Rhyzopertha dominica` (12 total: 10 train, 1 val, 1 test) have limited validation/test sample sizes.
   - For these classes, data augmentation during training is essential, and per-class confusion matrices should be monitored closely.
3. **Zero Data Leakage Guarantee**:
   - All multi-view plate scans (e.g. `Callosobruchus sp(PB) D HEAD.tif`, `D ABDOMEN.tif`, `ventral.tif`) were partitioned strictly as an atomic group, ensuring no shared specimen imagery spans across Train, Validation, and Test sets.
