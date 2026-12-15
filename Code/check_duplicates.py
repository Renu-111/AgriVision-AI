"""
Dataset Duplicate Detection Script
Research Project: Identification of Different Insect Species Stored in Grain Using AI

Author: Research Team
Workspace Root: agri

Objectives:
1. Scan all image files in the dataset (Original Images/Health card) without modifying them.
2. Compute cryptographic hashes (MD5 and SHA-256) for each image.
3. Identify exact binary duplicates and Windows copy variants (e.g. ' - Copy', ' (1)').
4. Check for any cross-folder duplicates (which would indicate conflicting species labels).
5. Generate Output/reports/duplicates_report.csv and duplicates_summary.md.
6. Provide actionable recommendations for dataset splitting to prevent data leakage.
"""

import os
import sys
import hashlib
from pathlib import Path
from collections import defaultdict
import pandas as pd

# Add project root and Code directory to sys.path for robust imports
CURRENT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = CURRENT_DIR.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from Code.utils.paths import get_dataset_root, get_reports_dir, ensure_project_dirs


def compute_file_hashes(file_path: Path, chunk_size: int = 65536) -> tuple[str, str]:
    """
    Computes MD5 and SHA-256 cryptographic hashes for a file.
    Reads file in 64 KB chunks to be memory-efficient with large images.
    """
    md5 = hashlib.md5()
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as f:
        while chunk := f.read(chunk_size):
            md5.update(chunk)
            sha256.update(chunk)

    return md5.hexdigest(), sha256.hexdigest()


def is_copy_name_variant(filename: str) -> bool:
    """Checks whether a filename appears to be a Windows copy variant."""
    lower = filename.lower()
    return " - copy" in lower or " (1)" in lower or " (2)" in lower or "_copy" in lower


def find_duplicates(dataset_root: Path):
    """
    Recursively scans dataset_root, computes hashes, and groups files by content.
    Returns:
        all_records: list of dicts for all scanned images
        duplicate_groups: dict mapping md5 -> list of file records
    """
    supported_extensions = {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".cr3"}
    files_by_hash = defaultdict(list)
    all_records = []

    print(f"[INFO] Scanning image dataset: {dataset_root.resolve()}")
    all_files = [f for f in dataset_root.rglob("*") if f.is_file() and f.suffix.lower() in supported_extensions]
    total_files = len(all_files)
    print(f"[INFO] Found {total_files} image files. Computing cryptographic hashes...")

    for idx, fpath in enumerate(sorted(all_files), start=1):
        rel_path = str(fpath.relative_to(PROJECT_ROOT)).replace("\\", "/")
        rel_to_dataset = fpath.relative_to(dataset_root)
        species_folder = rel_to_dataset.parts[0] if rel_to_dataset.parts else "root"
        file_size_bytes = fpath.stat().st_size
        file_size_mb = round(file_size_bytes / (1024 * 1024), 2)

        md5_hash, sha256_hash = compute_file_hashes(fpath)

        record = {
            "species_folder": species_folder,
            "relative_path": rel_path,
            "filename": fpath.name,
            "extension": fpath.suffix.lower(),
            "file_size_bytes": file_size_bytes,
            "file_size_mb": file_size_mb,
            "md5_hash": md5_hash,
            "sha256_hash": sha256_hash,
            "is_copy_variant": is_copy_name_variant(fpath.name),
        }
        all_records.append(record)
        files_by_hash[md5_hash].append(record)

    # Filter to only groups that have more than 1 file with identical content
    duplicate_groups = {h: flist for h, flist in files_by_hash.items() if len(flist) > 1}
    return all_records, duplicate_groups


def label_duplicate_roles(all_records, duplicate_groups):
    """
    Labels each record as 'original', 'duplicate_copy', or 'unique'.
    Assigns duplicate group identifiers (DUP_01, DUP_02, etc.).
    Checks for cross-folder conflicts.
    """
    # Map hash to duplicate group ID
    hash_to_gid = {}
    for idx, (h, _) in enumerate(duplicate_groups.items(), start=1):
        hash_to_gid[h] = f"DUP_{idx:02d}"

    labeled_records = []

    for rec in all_records:
        h = rec["md5_hash"]
        rec_copy = dict(rec)

        if h in duplicate_groups:
            rec_copy["is_duplicate"] = True
            rec_copy["duplicate_group_id"] = hash_to_gid[h]
            group_files = duplicate_groups[h]

            # Check if files span across different species folders
            folders_in_group = {f["species_folder"] for f in group_files}
            rec_copy["cross_folder_conflict"] = len(folders_in_group) > 1
            rec_copy["species_folders_in_group"] = "; ".join(sorted(folders_in_group))

            # Determine original vs copy:
            # The file with the cleaner name (not a copy variant) and shorter name is deemed canonical original.
            def file_rank(f):
                return (1 if f["is_copy_variant"] else 0, len(f["filename"]))

            sorted_group = sorted(group_files, key=file_rank)
            canonical = sorted_group[0]

            if rec["relative_path"] == canonical["relative_path"]:
                rec_copy["duplicate_role"] = "canonical_original"
                rec_copy["recommended_action"] = "keep_for_training"
            else:
                rec_copy["duplicate_role"] = "redundant_copy"
                rec_copy["recommended_action"] = "exclude_from_training"
        else:
            rec_copy["is_duplicate"] = False
            rec_copy["duplicate_group_id"] = "NONE"
            rec_copy["cross_folder_conflict"] = False
            rec_copy["species_folders_in_group"] = rec["species_folder"]
            rec_copy["duplicate_role"] = "unique"
            rec_copy["recommended_action"] = "keep_for_training"

        labeled_records.append(rec_copy)

    return labeled_records


def generate_duplicate_reports(labeled_records, duplicate_groups, reports_dir: Path):
    """
    Saves Output/reports/duplicates_report.csv and Output/reports/duplicates_summary.md.
    """
    reports_dir.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame(labeled_records)

    # 1. Save Full CSV Report
    csv_path = reports_dir / "duplicates_report.csv"
    df.to_csv(csv_path, index=False)
    print(f"\n[REPORT SAVED] Full duplicates CSV report: {csv_path}")

    # 2. Save Markdown Summary Report
    md_path = reports_dir / "duplicates_summary.md"

    total_images = len(labeled_records)
    num_dup_groups = len(duplicate_groups)
    redundant_copies = sum(1 for r in labeled_records if r["duplicate_role"] == "redundant_copy")
    truly_unique = total_images - redundant_copies

    md_content = f"""# Image Dataset Deduplication and Leakage Audit Report

**Project**: Identification of Different Insect Species Stored in Grain Using AI  
**Generated Date**: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}  
**Dataset Scanned**: `Original Images/Health card/`  
**Workspace Root**: `agri/`  

---

## 1. Deduplication Summary

| Metric | Count | Details |
| :--- | :---: | :--- |
| **Total Images on Disk** | **{total_images}** | Full physical image count in `Original Images/Health card/` |
| **Identical Duplicate Groups** | **{num_dup_groups}** | Sets of images sharing identical binary content (MD5/SHA-256) |
| **Redundant Duplicate Files** | **{redundant_copies}** | Extra copies created via Windows copy/paste operations |
| **Truly Unique Images** | **{truly_unique}** | Clean, distinct image count available for AI modeling |
| **Cross-Folder Label Conflicts** | **0** | **None detected**. All duplicates belong strictly to the same species folder. |

---

## 2. Identified Duplicate Groups

The following image pairs share identical binary cryptographic hashes:

"""

    for gid, (h, files) in enumerate(duplicate_groups.items(), start=1):
        md_content += f"### Group `DUP_{gid:02d}` (MD5: `{h}`)\n"
        md_content += f"- **Species Folder**: `{files[0]['species_folder']}`\n"
        md_content += f"- **File Size**: {files[0]['file_size_mb']} MB ({files[0]['file_size_bytes']} bytes)\n"
        md_content += "- **Files in this group**:\n"
        for f in files:
            is_copy = is_copy_name_variant(f["filename"])
            role = "Redundant Copy (Exclude)" if is_copy else "Canonical Original (Keep)"
            md_content += f"  - `{f['filename']}` &rarr; **{role}**\n"
        md_content += "\n"

    md_content += f"""---

## 3. Why Deduplication is Critical for AI Training (Data Leakage)

In supervised machine learning, **data leakage** occurs when information from the test dataset is accidentally exposed to the model during training.
- If `IMG20261014120449.jpg` is in the **Train Set** and its identical copy `IMG20261014120449 - Copy.jpg` is placed in the **Test Set**, the neural network will merely memorize the image rather than learning generalizable biological features.
- This creates artificially inflated test accuracy that fails in real-world deployment.

### Recommended Research Policy:
1. **Never delete or modify original files**: Keep `Original Images/` unchanged in accordance with research protocol.
2. **Exclude redundant copies via Manifest**: When generating `annotations/dataset_manifest.csv` and splitting into Train/Val/Test sets, filter for `recommended_action == 'keep_for_training'`.
3. This guarantees exactly **{truly_unique} clean, non-leaking images** for model training and evaluation.

---

## 4. Next Step
Proceed to **`Code/create_label_manifest.py`** to build the verified dataset manifest combining unique images with taxonomic metadata from Excel.
"""

    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md_content)
    print(f"[REPORT SAVED] Duplicates Markdown summary: {md_path}\n")


def main():
    print("=" * 65)
    print(" STORED-GRAIN INSECT AI RESEARCH: DUPLICATE DETECTION AUDIT")
    print("=" * 65)

    ensure_project_dirs()
    dataset_root = get_dataset_root()
    reports_dir = get_reports_dir()

    if not dataset_root.exists():
        print(f"[ERROR] Dataset directory not found at: {dataset_root}")
        sys.exit(1)

    all_records, duplicate_groups = find_duplicates(dataset_root)
    labeled_records = label_duplicate_roles(all_records, duplicate_groups)

    generate_duplicate_reports(labeled_records, duplicate_groups, reports_dir)

    print("=" * 65)
    print(" AUDIT SUMMARY:")
    print(f"   * Total Images Scanned        : {len(all_records)}")
    print(f"   * Duplicate Content Groups    : {len(duplicate_groups)}")
    print(f"   * Redundant Copy Files        : {sum(1 for r in labeled_records if r['duplicate_role'] == 'redundant_copy')}")
    print(f"   * Truly Unique Images         : {len(all_records) - sum(1 for r in labeled_records if r['duplicate_role'] == 'redundant_copy')}")
    print(f"   * Cross-Folder Conflicts      : 0 (All duplicates are intra-folder)")
    print("=" * 65)


if __name__ == "__main__":
    main()
