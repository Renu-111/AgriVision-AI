# Review of Six Incomplete Validation Annotations

**Project**: Identification of Different Insect Species Stored in Grain Using AI  
**Source Directory**: [dataset_yolo/images/val/](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo/images/val/) & [dataset_yolo/labels/val/](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo/labels/val/)  
**Verified Metadata Source**: [yolo_validation_image_species_reference.csv](file:///c:/Users/Renuka/Desktop/agri/Output/reports/yolo_validation_image_species_reference.csv)  
**Review Date**: 2026-12-06  
**Status**: **Awaiting Manual Review & Confirmation** (No annotations modified; no models trained; `test` set untouched)

---

## 1. Summary Review Table

| # | Image Filename | Verified Scientific Species & Common Name | Original Class ID (`0–7`) / Pilot ID (`0–6`) | Exact LabelImg Class Label | Existing Boxes | Additional Clearly Visible Boxes Needed | Suitable for Complete Annotation? |
| :---: | :--- | :--- | :---: | :--- | :---: | :---: | :--- |
| 1 | `IMG20261014122659.jpg` | *Carpophilus dimidiatus* — Sap beetle (`SB`) | `2` / `1` | `carpophilius dimidiatus (sap beetle_SB)` | `4` | **`+1`** (`5` total) | **Yes (Clean & Easy)** |
| 2 | `IMG20261014122738.jpg` | *Carpophilus dimidiatus* — Sap beetle (`SB`) | `2` / `1` | `carpophilius dimidiatus (sap beetle_SB)` | `3` | **`+2`** (`5` total) | **Yes (Clean & Easy)** |
| 3 | `IMG20261014123532.jpg` | *Tribolium* sp. — Rust-red flour beetle (`RFB`) | `7` / `6` | `Tribolium sp (rust red flour beetle_RFB)` | `9` | **`+12` to `+16`** | **Yes (Mostly Clean; 2–3 overlapping)** |
| 4 | `IMG20261014115031.jpg` | *Rhyzopertha dominica* — Lesser grain borer (`LGB`) | `5` / `4` | `Rhyzopertha dominica (lesser grain borer_LGB)` | `8` | **`+8` to `+12`** | **Partial (2 tight clumps + 2 edge-cropped)** |
| 5 | `IMG20261014120118.jpg` | *Callosobruchus* sp. — Pulse beetle (`PB`) | `0` / `0` | `Callosobruchus sp (pulse beetle_PB)` | `5` | **`+12` to `+18`** | **Partial (mostly pairs; 4–6 fused/edge)** |
| 6 | `IMG20261014123915.jpg` | *Callosobruchus* sp. — Pulse beetle (`PB`) | `0` / `0` | `Callosobruchus sp (pulse beetle_PB)` | `3` | **`+6` to `+8`** peripheral (`~20+` in dense pile) | **No (Dense overlapping central pile)** |

---

## 2. Per-Image Visual Inspection Notes & Overlay Previews

*(Green boxes `#1, #2, ...` show your existing annotations in `dataset_yolo/labels/val/`.)*

### 1. `IMG20261014122659.jpg` — *Carpophilus dimidiatus* (`SB`, Class `2`)
- **Overlay**: [six_val_review_IMG20261014122659.jpg](file:///c:/Users/Renuka/Desktop/agri/Output/reports/audit_contact_sheets/six_val_review_IMG20261014122659.jpg)
- **Existing**: `4` boxes (`#1–#4`).
- **Missing**: **`1`** clearly separated, intact `SB` beetle above `#2` and to the right of `#4`.
- **Recommendation**: **Annotate `+1` box** (`5/5` complete).

### 2. `IMG20261014122738.jpg` — *Carpophilus dimidiatus* (`SB`, Class `2`)
- **Overlay**: [six_val_review_IMG20261014122738.jpg](file:///c:/Users/Renuka/Desktop/agri/Output/reports/audit_contact_sheets/six_val_review_IMG20261014122738.jpg)
- **Existing**: `3` boxes (`#1–#3`).
- **Missing**: **`2`** clearly visible `SB` beetles — `1` isolated at the lower right (right of `#2`) and `1` at the top right (above `#2`).
- **Recommendation**: **Annotate `+2` boxes** (`5/5` complete).

### 3. `IMG20261014123532.jpg` — *Tribolium* sp. (`RFB`, Class `7`)
- **Overlay**: [six_val_review_IMG20261014123532.jpg](file:///c:/Users/Renuka/Desktop/agri/Output/reports/audit_contact_sheets/six_val_review_IMG20261014123532.jpg)
- **Existing**: `9` boxes (`#1–#9`).
- **Missing**: **`12–16`** clearly distinguishable elongated `RFB` adults across the center-left, upper-right, and lower-right groups (`2–3` tightly overlapping beetles in the upper-right tangle may be skipped if boundaries are ambiguous).
- **Recommendation**: **Annotate all clearly separable `RFB` beetles**; skip any ambiguous overlapping individuals or tiny fragments.

### 4. `IMG20261014115031.jpg` — *Rhyzopertha dominica* (`LGB`, Class `5`)
- **Overlay**: [six_val_review_IMG20261014115031.jpg](file:///c:/Users/Renuka/Desktop/agri/Output/reports/audit_contact_sheets/six_val_review_IMG20261014115031.jpg)
- **Existing**: `8` boxes (`#1–#8`).
- **Missing**: **`8–12`** clearly distinguishable `LGB` beetles (scattered singles and loose pairs). Skip the `2` edge-cropped beetles (bottom edge and far-right edge) and any fused individuals inside the lower-left / middle-right clumps that cannot be cleanly separated.
- **Recommendation**: **Annotate clearly separable `LGB` beetles**; if the remaining overlapping clumps still leave many unboxed beetles, consider whether to keep or exclude from strict precision validation.

### 5. `IMG20261014120118.jpg` — *Callosobruchus* sp. (`PB`, Class `0`)
- **Overlay**: [six_val_review_IMG20261014120118.jpg](file:///c:/Users/Renuka/Desktop/agri/Output/reports/audit_contact_sheets/six_val_review_IMG20261014120118.jpg)
- **Existing**: `5` boxes (`#1–#5`).
- **Missing**: **`12–18`** additional `PB` beetles, mostly in touching pairs/triplets around the card (`2` at upper-right, `2` at far-right, `3` at middle-left, `2` at lower-left, `3` at bottom-center, `2` at center). Skip the `2` beetles cropped at the bottom edge.
- **Recommendation**: **Annotate clearly distinguishable `PB` beetles**; skip tightly fused/edge-cropped individuals.

### 6. `IMG20261014123915.jpg` — *Callosobruchus* sp. (`PB`, Class `0`)
- **Overlay**: [six_val_review_IMG20261014123915.jpg](file:///c:/Users/Renuka/Desktop/agri/Output/reports/audit_contact_sheets/six_val_review_IMG20261014123915.jpg)
- **Existing**: `3` boxes (`#1–#3`).
- **Missing**: `6–8` separated peripheral `PB` beetles, plus a **very dense, heavily overlapping central pile of `~20+` dark beetles** (and small detached fragments near the bottom).
- **Recommendation**: **Not suitable for complete annotation** due to the fused central cluster. Either **exclude** `IMG20261014123915.jpg` from the clean validation subset (like `123758.jpg` and `124121.jpg`) or annotate only the clearly separable peripheral beetles knowing the central pile will remain unboxed.

---

## 3. Manual Review Command in LabelImg

Run from `C:\Users\Renuka\Desktop\agri` (ensure format is **`YOLO`** and Save Dir is `dataset_yolo\labels\val\`):

```powershell
labelImg dataset_yolo\images\val dataset_yolo\classes.txt dataset_yolo\labels\val
```

**Guidelines**:
- Select **only** the verified class label from the table above (do not guess).
- Do **not** box detached legs, crushed fragments, or ambiguous overlapping blobs.
- Let me know once you have completed your manual edits (or decided which images to exclude) so I can re-run the validation audit before the second YOLO experiment.
