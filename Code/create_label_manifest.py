"""
Dataset Label Manifest Generator
Research Project: Identification of Different Insect Species Stored in Grain Using AI

Author: Research Team
Workspace Root: agri

Objectives:
1. Read Excel workbook (Excel/Insect_Dataset_Working_Template.xlsx) and inspect sheets/columns.
2. Recursively scan the image dataset (Original Images/Health card/).
3. Incorporate SHA-256 duplicate detection results to flag redundant images.
4. Match image filenames against Excel records and verified taxonomy.
5. Generate a comprehensive CSV manifest containing the required fields:
   - image_path
   - filename
   - species
   - grain
   - location
   - image_modality
   - label_status
6. Enforce strict research rules:
   - Use verified records only.
   - Never invent missing labels.
   - Mark uncertain or unmatched records for review.
   - Never modify original images or the Excel workbook.
"""

import os
import sys
import hashlib
from pathlib import Path
from typing import Dict, List, Any, Optional
import pandas as pd

# Ensure project root is in sys.path
CURRENT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = CURRENT_DIR.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from Code.utils.paths import (
    get_dataset_root,
    get_excel_path,
    get_annotations_dir,
    get_reports_dir,
    ensure_project_dirs,
)
from Code.utils.labels import VERIFIED_TAXONOMY, match_species_from_path


def compute_sha256(file_path: Path, chunk_size: int = 65536) -> str:
    """Computes SHA-256 hash of a file for exact identity tracking."""
    sha = hashlib.sha256()
    with open(file_path, "rb") as f:
        while chunk := f.read(chunk_size):
            sha.update(chunk)
    return sha.hexdigest()


def load_and_inspect_excel(excel_path: Path) -> Dict[str, Any]:
    """
    Reads the Excel workbook and inspects sheets, columns, and records.
    Returns structured data frames for lookup.
    """
    if not excel_path.exists():
        raise FileNotFoundError(f"Excel workbook not found at: {excel_path}")

    print("\n" + "=" * 65)
    print(" 1. READING AND INSPECTING EXCEL WORKBOOK")
    print("=" * 65)
    print(f"Loading Excel file: {excel_path.resolve()}")

    xls = pd.ExcelFile(excel_path)
    print(f"Available Sheets: {xls.sheet_names}")

    excel_data = {}
    for sheet in xls.sheet_names:
        df = pd.read_excel(xls, sheet_name=sheet)
        excel_data[sheet] = df
        print(f"-> Sheet '{sheet}': {df.shape[0]} rows, {df.shape[1]} columns")
        print(f"   Columns: {list(df.columns)}")

    return excel_data


def detect_modality(file_path: Path) -> str:
    """
    Identifies image modality (phone vs microscopic vs unknown).
    Never guesses; marks ambiguous images as unknown.
    """
    path_str = str(file_path).lower().replace("\\", "/")
    fname = file_path.name.lower()
    ext = file_path.suffix.lower()

    if ext == ".cr3":
        return "unknown"

    if "all species_microscopic" in path_str or "microscope image" in path_str or ext in [".tif", ".tiff"]:
        return "microscopic"

    if fname.startswith("img202"):
        return "phone"

    return "unknown"


def match_image_to_excel_record(
    file_path: Path,
    excel_data: Dict[str, pd.DataFrame],
    duplicates_df: Optional[pd.DataFrame] = None
) -> Dict[str, Any]:
    """
    Matches an image file to Excel ground truth records.
    Constructs the record with the required columns:
    - image_path
    - filename
    - species
    - grain
    - location
    - image_modality
    - label_status
    """
    filename = file_path.name
    rel_path = str(file_path.relative_to(PROJECT_ROOT)).replace("\\", "/")
    ext = file_path.suffix.lower()
    modality = detect_modality(file_path)

    # 1. Check duplicate status from duplicates_df if available
    is_redundant_copy = False
    if duplicates_df is not None:
        match_dup = duplicates_df[duplicates_df["filename"] == filename]
        if not match_dup.empty:
            is_redundant_copy = (match_dup.iloc[0].get("duplicate_role") == "redundant_copy")

    # 2. Direct match against Excel sheets (Image_Index and Original_Excel)
    idx_df = excel_data.get("Image_Index")

    matched_species = None
    matched_grain = None
    matched_location = None
    label_status = "needs_review"
    class_id = -1

    # Try direct filename match against Excel
    if idx_df is not None and not idx_df.empty:
        direct_match = idx_df[idx_df["actual_filename"].astype(str) == filename]
        if not direct_match.empty:
            matched_species = direct_match.iloc[0]["species_label_original"]
            matched_grain = direct_match.iloc[0]["grain_name"]
            matched_location = direct_match.iloc[0]["location"]
            label_status = "verified_exact_match"

    # 3. Match verified taxonomy using folder and file path mapping
    if not matched_species:
        tax_info = match_species_from_path(file_path)
        if tax_info:
            matched_species = tax_info["excel_species_label"]
            matched_grain = tax_info["grain"]
            matched_location = tax_info["location"]
            class_id = tax_info["class_id"]

            if is_redundant_copy:
                label_status = "review_redundant_duplicate"
            elif ext == ".cr3":
                label_status = "review_unsupported_raw_format"
            elif modality == "unknown":
                label_status = "review_unknown_modality"
            else:
                label_status = "verified_record"
        else:
            # Uncertain / unverified - do not guess!
            matched_species = "UNCERTAIN"
            matched_grain = "UNKNOWN"
            matched_location = "UNKNOWN"
            label_status = "needs_review"

    # Compute SHA-256 hash for traceability
    sha256 = compute_sha256(file_path)

    return {
        "image_path": rel_path,
        "filename": filename,
        "species": matched_species,
        "grain": matched_grain,
        "location": matched_location,
        "image_modality": modality,
        "label_status": label_status,
        "class_id": class_id,
        "sha256_hash": sha256,
        "extension": ext,
    }


def create_manifest() -> pd.DataFrame:
    """
    Executes the full pipeline:
    1. Loads Excel workbook.
    2. Reads duplicate audit report.
    3. Recursively processes images.
    4. Generates and saves dataset_manifest.csv.
    """
    ensure_project_dirs()
    excel_path = get_excel_path()
    dataset_root = get_dataset_root()
    annotations_dir = get_annotations_dir()
    reports_dir = get_reports_dir()

    # Step 1: Inspect Excel
    excel_data = load_and_inspect_excel(excel_path)

    # Step 2: Load duplicate records if available
    dup_report_path = reports_dir / "duplicates_report.csv"
    duplicates_df = None
    if dup_report_path.exists():
        try:
            duplicates_df = pd.read_csv(dup_report_path)
            print(f"[INFO] Loaded duplicate audit report from: {dup_report_path}")
        except Exception as e:
            print(f"[WARNING] Could not load duplicates report: {e}")

    # Step 3: Scan images
    print("\n" + "=" * 65)
    print(" 2. SCANNING DATASET AND MATCHING VERIFIED LABELS")
    print("=" * 65)
    print(f"Scanning dataset root: {dataset_root.resolve()}")

    supported_extensions = {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".cr3"}
    image_files = sorted([f for f in dataset_root.rglob("*") if f.is_file() and f.suffix.lower() in supported_extensions])
    print(f"Total image files discovered on disk: {len(image_files)}")

    manifest_records = []
    for fpath in image_files:
        rec = match_image_to_excel_record(fpath, excel_data, duplicates_df)
        manifest_records.append(rec)

    manifest_df = pd.DataFrame(manifest_records)

    # Ensure required columns appear first
    required_cols = [
        "image_path",
        "filename",
        "species",
        "grain",
        "location",
        "image_modality",
        "label_status",
    ]
    extra_cols = [c for c in manifest_df.columns if c not in required_cols]
    manifest_df = manifest_df[required_cols + extra_cols]

    # Step 4: Save manifest files
    print("\n" + "=" * 65)
    print(" 3. SAVING DATASET MANIFEST")
    print("=" * 65)

    # Primary save location: annotations/dataset_manifest.csv
    ann_manifest_path = annotations_dir / "dataset_manifest.csv"
    manifest_df.to_csv(ann_manifest_path, index=False)
    print(f"[SUCCESS] Saved primary manifest: {ann_manifest_path}")

    # Mirror save location: Output/reports/dataset_manifest.csv
    rep_manifest_path = reports_dir / "dataset_manifest.csv"
    manifest_df.to_csv(rep_manifest_path, index=False)
    print(f"[SUCCESS] Saved report manifest : {rep_manifest_path}")

    # Print summary table
    print("\n" + "=" * 65)
    print(" 4. MANIFEST VERIFICATION SUMMARY")
    print("=" * 65)
    print(f"Total records in manifest: {len(manifest_df)}")
    print("\nBreakdown by label_status:")
    print(manifest_df["label_status"].value_counts().to_string())
    print("\nBreakdown by species:")
    print(manifest_df["species"].value_counts().to_string())
    print("\nBreakdown by image_modality:")
    print(manifest_df["image_modality"].value_counts().to_string())
    print("=" * 65)

    return manifest_df


if __name__ == "__main__":
    try:
        manifest = create_manifest()
    except Exception as err:
        print(f"\n[FATAL ERROR] Manifest creation failed: {err}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)
