"""
Unit Tests for Stored-Grain Insect AI Research Dataset Pipeline
Workspace Root: agri

Tests path resolution, duplicate detection outputs, and label manifest integrity.
Run with: python -m unittest tests/test_dataset_manifest.py
"""

import sys
import unittest
from pathlib import Path
import pandas as pd

# Ensure project root is in sys.path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from Code.utils.paths import (
    get_project_root,
    get_dataset_root,
    get_excel_path,
    get_annotations_dir,
    get_reports_dir,
)
from Code.utils.labels import VERIFIED_TAXONOMY


class TestDatasetPipeline(unittest.TestCase):
    """Test suite ensuring data integrity and correct workspace path alignment."""

    def setUp(self):
        self.project_root = get_project_root()
        self.dataset_root = get_dataset_root()
        self.excel_path = get_excel_path()
        self.manifest_path = get_annotations_dir() / "dataset_manifest.csv"
        self.dup_report_path = get_reports_dir() / "duplicates_report.csv"

    def test_01_paths_resolution(self):
        """Verifies that all core project paths exist and anchor to the outer workspace."""
        self.assertTrue(self.project_root.exists(), "Project root does not exist")
        self.assertTrue(self.dataset_root.exists(), "Dataset root does not exist")
        self.assertTrue(self.excel_path.exists(), "Excel workbook does not exist")
        self.assertEqual(self.project_root.name, "agri", "Project root must be 'agri'")

    def test_02_duplicates_report(self):
        """Verifies duplicates_report.csv exists, has 181 rows and valid SHA-256 hashes."""
        self.assertTrue(self.dup_report_path.exists(), "duplicates_report.csv not found")
        df = pd.read_csv(self.dup_report_path)
        self.assertEqual(len(df), 181, f"Expected 181 rows in duplicates report, got {len(df)}")
        self.assertIn("sha256_hash", df.columns, "sha256_hash column missing")
        self.assertEqual(df["sha256_hash"].str.len().unique()[0], 64, "Invalid SHA-256 hash length")

        # Verify duplicate count
        redundant_copies = (df["duplicate_role"] == "redundant_copy").sum()
        self.assertEqual(redundant_copies, 5, f"Expected exactly 5 redundant duplicate files, got {redundant_copies}")

    def test_03_manifest_structure_and_columns(self):
        """Verifies dataset_manifest.csv contains the required columns and all 181 files."""
        self.assertTrue(self.manifest_path.exists(), "dataset_manifest.csv not found")
        df = pd.read_csv(self.manifest_path)
        self.assertEqual(len(df), 181, f"Expected 181 rows in manifest, got {len(df)}")

        required_cols = [
            "image_path",
            "filename",
            "species",
            "grain",
            "location",
            "image_modality",
            "label_status",
        ]
        for col in required_cols:
            self.assertIn(col, df.columns, f"Required column '{col}' missing from manifest")

    def test_04_physical_images_exist_on_disk(self):
        """Ensures that every image referenced in the manifest physically exists on disk."""
        df = pd.read_csv(self.manifest_path)
        for _, row in df.iterrows():
            fpath = self.project_root / row["image_path"]
            self.assertTrue(fpath.exists(), f"Image path on disk not found: {fpath}")

    def test_05_verified_species_labels(self):
        """Ensures all species labels match the verified Excel taxonomy with zero UNCERTAIN values."""
        df = pd.read_csv(self.manifest_path)
        verified_labels = {v["excel_species_label"] for v in VERIFIED_TAXONOMY.values()}
        unique_species = set(df["species"].unique())

        self.assertNotIn("UNCERTAIN", unique_species, "Found unverified/UNCERTAIN species labels")
        self.assertTrue(unique_species.issubset(verified_labels), "Unknown species label found in manifest")

    def test_06_label_status_categories(self):
        """Verifies that label statuses are properly categorized."""
        df = pd.read_csv(self.manifest_path)
        statuses = df["label_status"].value_counts().to_dict()

        self.assertEqual(statuses.get("verified_record", 0), 175)
        self.assertEqual(statuses.get("review_redundant_duplicate", 0), 5)
        self.assertEqual(statuses.get("review_unsupported_raw_format", 0), 1)

    def test_07_verification_reports_exist(self):
        """Verifies that the label verification output reports exist and are non-empty."""
        reports_dir = get_reports_dir()
        sp_sum = reports_dir / "species_summary.csv"
        crosstab = reports_dir / "species_vs_modality_summary.csv"
        manual_rev = reports_dir / "manual_verification_required.csv"
        report_md = reports_dir / "label_verification_report.md"

        self.assertTrue(sp_sum.exists(), "species_summary.csv not found")
        self.assertTrue(crosstab.exists(), "species_vs_modality_summary.csv not found")
        self.assertTrue(manual_rev.exists(), "manual_verification_required.csv not found")
        self.assertTrue(report_md.exists(), "label_verification_report.md not found")

        df_manual = pd.read_csv(manual_rev)
        self.assertEqual(len(df_manual), 6, f"Expected 6 manual review records, found {len(df_manual)}")

    def test_08_splits_integrity_and_zero_leakage(self):
        """Verifies split manifests, counts, and zero specimen group leakage."""
        ann_dir = get_annotations_dir()
        train_df = pd.read_csv(ann_dir / "train_manifest.csv")
        val_df = pd.read_csv(ann_dir / "val_manifest.csv")
        test_df = pd.read_csv(ann_dir / "test_manifest.csv")

        total_split_images = len(train_df) + len(val_df) + len(test_df)
        self.assertEqual(total_split_images, 175, f"Expected 175 split images, got {total_split_images}")

        # Check zero specimen group leakage
        train_groups = set(train_df["specimen_group_id"])
        val_groups = set(val_df["specimen_group_id"])
        test_groups = set(test_df["specimen_group_id"])

        self.assertEqual(len(train_groups.intersection(val_groups)), 0, "Leakage: train and val share specimen groups")
        self.assertEqual(len(train_groups.intersection(test_groups)), 0, "Leakage: train and test share specimen groups")
        self.assertEqual(len(val_groups.intersection(test_groups)), 0, "Leakage: val and test share specimen groups")

        # Check species representation in all splits
        for df_split, name in [(train_df, "train"), (val_df, "val"), (test_df, "test")]:
            species_count = df_split["species_unified"].nunique()
            self.assertEqual(species_count, 7, f"Not all 7 unified species present in {name}")

    def test_09_preprocessing_pipeline(self):
        """Verifies RGB conversion, 224x224 resizing, and normalization."""
        from Code.data.preprocess_images import InsectImagePreprocessor
        preprocessor = InsectImagePreprocessor(target_size=(224, 224))

        sample_path = self.project_root / "Original Images/Health card/Callosobruchus sp _PB/IMG20261014115840.jpg"
        out_arr = preprocessor.preprocess(sample_path, is_training=False)

        self.assertEqual(out_arr.shape, (3, 224, 224))
        self.assertEqual(out_arr.dtype, "float32")
        self.assertTrue(-3.0 < out_arr.mean() < 3.0)


if __name__ == "__main__":
    unittest.main()
