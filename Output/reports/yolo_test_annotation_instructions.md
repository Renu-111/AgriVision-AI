# Held-Out Test Set Annotation Checklist & Instructions

**Project**: Identification of Different Insect Species Stored in Grain Using AI  
**Selected YOLO Checkpoint**: [Runs/detect/yolo_7class_pilot/weights/best.pt](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_pilot/weights/best.pt) (`7`-class model)  
**Test Images Directory**: [dataset_yolo/images/test/](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo/images/test/) (`27` images)  
**Test Labels Target Directory**: [dataset_yolo/labels/test/](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo/labels/test/) (`0` labels currently)  
**Checklist CSV**: [yolo_test_annotation_checklist.csv](file:///c:/Users/Renuka/Desktop/agri/Output/reports/yolo_test_annotation_checklist.csv)  
**Visual Contact Sheet**: [contact_sheet_test_all.jpg](file:///c:/Users/Renuka/Desktop/agri/Output/reports/audit_contact_sheets/contact_sheet_test_all.jpg)  
**Date**: 2026-12-10

---

## 1. Summary Counts

- **Total Held-Out Test Images**: **`27`** (`22` phone `.jpg`, `5` microscopic `.jpg`)
- **Suitable for Direct Manual Annotation**: **`15` images** (cleanly separated specimens)
- **Requiring Manual Review First**: **`12` images** (`7` overlapping `PB` clusters, `3` overlapping `SZ` clusters, and `2` `SAPB` images excluded from the 7-class model)
- **Safeguards**: No labels were copied from `train`/`val`, no empty `.txt` files were created, no images were moved, and final test evaluation has **not** been run.

---

## 2. Exact LabelImg Command (Test Split)

Run from `C:\Users\Renuka\Desktop\agri` (ensure format is **`YOLO`** and **`Change Save Dir`** points to `dataset_yolo\labels\test\`):

```powershell
labelImg dataset_yolo\images\test dataset_yolo\classes.txt dataset_yolo\labels\test
```

*Important*: Always select the exact 8-class label from [dataset_yolo/classes.txt](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo/classes.txt) listed in the tables below. When we run the final 7-class evaluation later, `SAPB` (`1`) will be excluded and classes `2–7` will be remapped to `1–6` in a clean evaluation copy without touching `dataset_yolo/labels/test/`.

---

## 3. Images Suitable for Annotation (`15` Images)

| # | Filename | Scientific Species (`Common`) | 8-Class ID | Exact LabelImg Class Label | Modality | Notes |
| :---: | :--- | :--- | :---: | :--- | :---: | :--- |
| 1 | `IMG20261014115530.jpg` | *Rhyzopertha dominica* (`LGB`) | `5` | `Rhyzopertha dominica (lesser grain borer_LGB)` | phone | ~20+ beetles; 1–2 touching pairs |
| 2 | `IMG20261014120609.jpg` | *Oryzaephilus surinamensis* (`STB`) | `4` | `Oryzaephilus surinamensis (saw tooth beetle_STB)` | phone | `4` cleanly separated beetles |
| 3 | `IMG20261014120651.jpg` | *Oryzaephilus surinamensis* (`STB`) | `4` | `Oryzaephilus surinamensis (saw tooth beetle_STB)` | phone | `4` cleanly separated beetles |
| 4 | `IMG20261014121001.jpg` | *Lasioderma serricorne* (`CB`) | `3` | `Lasioderma serricorne (cigarette beetle_CB)` | phone | ~25 cleanly separated beetles |
| 5 | `IMG20261014122502.jpg` | *Callosobruchus* sp. (`PB`) | `0` | `Callosobruchus sp (pulse beetle_PB)` | phone | `1` single beetle |
| 6 | `IMG20261014122720.jpg` | *Carpophilus dimidiatus* (`SB`) | `2` | `carpophilius dimidiatus (sap beetle_SB)` | phone | `5` cleanly separated beetles |
| 7 | `IMG20261014122758.jpg` | *Carpophilus dimidiatus* (`SB`) | `2` | `carpophilius dimidiatus (sap beetle_SB)` | phone | `1` single beetle |
| 8 | `IMG20261014122926.jpg` | *Carpophilus dimidiatus* (`SB`) | `2` | `carpophilius dimidiatus (sap beetle_SB)` | phone | `5` cleanly separated beetles |
| 9 | `IMG20261014123346.jpg` | *Tribolium* sp. (`RFB`) | `7` | `Tribolium sp (rust red flour beetle_RFB)` | phone | ~22 cleanly separated beetles |
| 10 | `IMG20261014123611.jpg` | *Tribolium* sp. (`RFB`) | `7` | `Tribolium sp (rust red flour beetle_RFB)` | phone | `2` cleanly separated beetles |
| 11 | `IMG_0003.jpg` | *Callosobruchus* sp. (`PB`) | `0` | `Callosobruchus sp (pulse beetle_PB)` | micro | `1` crisp single specimen |
| 12 | `IMG_0004.jpg` | *Callosobruchus* sp. (`PB`) | `0` | `Callosobruchus sp (pulse beetle_PB)` | micro | `1` crisp single specimen |
| 13 | `IMG_0006.jpg` | *Callosobruchus* sp. (`PB`) | `0` | `Callosobruchus sp (pulse beetle_PB)` | micro | `1` crisp single specimen |
| 14 | `IMG_0008.jpg` | *Callosobruchus* sp. (`PB`) | `0` | `Callosobruchus sp (pulse beetle_PB)` | micro | `1` crisp single specimen |
| 15 | `IMG_0013.jpg` | *Callosobruchus* sp. (`PB`) | `0` | `Callosobruchus sp (pulse beetle_PB)` | micro | `1` crisp single specimen |

---

## 4. Images Requiring Manual Review (`12` Images)

Do **not** force boxes on overlapping or unclear individuals. Leave any unsuitable image unannotated (do not create empty `.txt` files) and it will be cleanly excluded from the final test evaluation:

| # | Filename | Scientific Species (`Common`) | 8-Class ID | Exact LabelImg Class Label | Reason for Review |
| :---: | :--- | :--- | :---: | :--- | :--- |
| 1 | `IMG20261014115902.jpg` | *Callosobruchus* sp. (`PB`) | `0` | `Callosobruchus sp (pulse beetle_PB)` | Overlapping `PB` clusters + edge-cropped beetles at top |
| 2 | `IMG20261014115909.jpg` | *Callosobruchus* sp. (`PB`) | `0` | `Callosobruchus sp (pulse beetle_PB)` | Touching/overlapping `PB` clusters |
| 3 | `IMG20261014120014.jpg` | *Callosobruchus* sp. (`PB`) | `0` | `Callosobruchus sp (pulse beetle_PB)` | Dense `PB` clusters with touching individuals |
| 4 | `IMG20261014120022.jpg` | *Callosobruchus* sp. (`PB`) | `0` | `Callosobruchus sp (pulse beetle_PB)` | Dense `PB` clusters with touching individuals |
| 5 | `IMG20261014120141.jpg` | *Callosobruchus* sp. (`PB`) | `0` | `Callosobruchus sp (pulse beetle_PB)` | Clustered `PB` pairs/triplets |
| 6 | `IMG20261014124202.jpg` | *Callosobruchus* sp. (`PB`) | `0` | `Callosobruchus sp (pulse beetle_PB)` | Dense overlapping central `PB` pile + soft focus |
| 7 | `IMG20261014124208.jpg` | *Callosobruchus* sp. (`PB`) | `0` | `Callosobruchus sp (pulse beetle_PB)` | Dense overlapping `PB` cluster |
| 8 | `IMG20261014121710.jpg` | *Sitophilus* sp. (`SZ`) | `6` | `Sitophilus sp (maize weevil_SZ)` | Tightly overlapping central `SZ` weevil cluster |
| 9 | `IMG20261014121737.jpg` | *Sitophilus* sp. (`SZ`) | `6` | `Sitophilus sp (maize weevil_SZ)` | Tightly overlapping central `SZ` weevil cluster |
| 10 | `IMG20261014121829.jpg` | *Sitophilus* sp. (`SZ`) | `6` | `Sitophilus sp (maize weevil_SZ)` | Overlapping central `SZ` weevil cluster |
| 11 | `IMG20261014124722_01.jpg` | *Carpophilus dimidiatus* (`SAPB`) | `1` | `carpophilius dimidiatus (sap beetle_SAPB)` | Excluded from 7-class model; mixed lighter/darker specimens & fragments |
| 12 | `IMG20261014124723.jpg` | *Carpophilus dimidiatus* (`SAPB`) | `1` | `carpophilius dimidiatus (sap beetle_SAPB)` | Excluded from 7-class model; mixed lighter/darker specimens & fragments |

---

## 5. Next Step

Once you finish annotating the suitable test images in LabelImg (and let me know which of the `12` review images you chose to annotate vs. leave unannotated), confirm here so I can audit `dataset_yolo/labels/test/` and run the **single final test evaluation** using `Runs/detect/yolo_7class_pilot/weights/best.pt`.
