# Revised Clean Validation Subset Report

**Project**: Identification of Different Insect Species Stored in Grain Using AI  
**Clean Validation List**: [yolo_clean_validation_list.csv](file:///c:/Users/Renuka/Desktop/agri/Output/reports/yolo_clean_validation_list.csv)  
**Date**: 2026-12-10  
**Safeguards**: Original images, annotations, `val` split assignments, and `specimen_group_id` separation (`0` overlap with `train`) preserved. No artificial empty labels created; no retraining performed.

---

## 1. Individual Decisions on the Six Incomplete Validation Images

| # | Image Filename | Verified Species (Pilot ID) | Existing Boxes | Individual Decision | Reason |
| :---: | :--- | :--- | :---: | :--- | :--- |
| 1 | `IMG20261014122659.jpg` | *Carpophilus dimidiatus* `SB` (`1`) | `4` | **Suitable for annotation** (`+1` box → `5`) | All `5` beetles are cleanly separated and identifiable |
| 2 | `IMG20261014122738.jpg` | *Carpophilus dimidiatus* `SB` (`1`) | `3` | **Suitable for annotation** (`+2` boxes → `5`) | All `5` beetles are clearly distinguishable and identifiable |
| 3 | `IMG20261014123532.jpg` | *Tribolium* sp. `RFB` (`6`) | `9` | **Exclude from strict clean subset** *(unless `+12–16` boxes added)* | Contains `2–3` overlapping individuals in upper-right tangle + `12–16` unboxed beetles |
| 4 | `IMG20261014115031.jpg` | *Rhyzopertha dominica* `LGB` (`4`) | `8` | **Exclude from strict clean subset** | Contains `2` tight overlapping clumps + `2` edge-cropped beetles + `8–12` unboxed beetles |
| 5 | `IMG20261014120118.jpg` | *Callosobruchus* sp. `PB` (`0`) | `5` | **Exclude from strict clean subset** | Mostly fused pairs/triplets + `2` edge-cropped beetles |
| 6 | `IMG20261014123915.jpg` | *Callosobruchus* sp. `PB` (`0`) | `3` | **Exclude from strict clean subset** | Dense, heavily overlapping central pile (`~20+` beetles) + fragments |

---

## 2. Revised Clean Validation Counts (`19` Images, `45` Existing Boxes)

Excluding the `4` overlapping/clustered images (`123915`, `120118`, `115031`, `123532`) from the `23`-image pilot validation set leaves **`19` clean validation images** with **`45` current boxes** (`48` boxes once `+1` on `122659` and `+2` on `122738` are added), and **`0` `specimen_group_id` overlap with `train`**:

| Pilot ID | Class Name | Clean `val` Images (`Phone` / `Micro`) | Current Boxes | Post-Completion Boxes (`+3`) |
| :---: | :--- | :---: | :---: | :---: |
| `0` | `Callosobruchus sp (pulse beetle_PB)` | `5` (`4` / `1`) | `14` | `14` |
| `1` | `carpophilius dimidiatus (sap beetle_SB)` | `5` (`2` / `3`) | `10` | `13` (`+1` on `122659`, `+2` on `122738`) |
| `2` | `Lasioderma serricorne (cigarette beetle_CB)` | `1` (`1` / `0`) | `4` | `4` |
| `3` | `Oryzaephilus surinamensis (saw tooth beetle_STB)` | `2` (`2` / `0`) | `8` | `8` |
| `4` | `Rhyzopertha dominica (lesser grain borer_LGB)` | **`0`** (`0` / `0`) | **`0`** | **`0`** *(lost when `115031` is excluded)* |
| `5` | `Sitophilus sp (maize weevil_SZ)` | `2` (`2` / `0`) | `5` | `5` |
| `6` | `Tribolium sp (rust red flour beetle_RFB)` | `4` (`0` / `4`) | `4` | `4` *(phone `val` lost when `123532` is excluded)* |
| **Total** | **7 Classes** | **`19` (`11` / `8`)** | **`45`** | **`48`** |

---

## 3. Critical Coverage Note Before Second Experiment

- Excluding `IMG20261014115031.jpg` leaves **Class `4` (`LGB`) with `0` validation images**, and excluding `IMG20261014123532.jpg` leaves **Class `6` (`RFB`) with `0` phone validation images**.
- If you want `LGB` and phone `RFB` evaluated in the second experiment without forcing ambiguous boxes on `120118`/`123915`, the most practical option is to complete `IMG20261014122659.jpg` (`+1`), `IMG20261014122738.jpg` (`+2`), and `IMG20261014123532.jpg` (`RFB`, where most individuals are separable), and either add `1–2` clean `LGB` phone validation images or annotate only the cleanly separated `LGB` individuals in `IMG20261014115031.jpg`.
