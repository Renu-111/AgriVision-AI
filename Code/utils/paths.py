"""
Path Utilities Module
Research Project: Identification of Different Insect Species Stored in Grain Using AI

Author: Research Team
Workspace Root: agri

Purpose:
Provides reliable, centralized path resolution across the entire project.
No matter where a script is executed from (e.g. from the project root or inside a subfolder),
this module ensures all paths point accurately to the main 'agri' workspace directories.
"""

from pathlib import Path
import sys

def get_project_root() -> Path:
    """
    Finds and returns the absolute path to the main project root ('agri').
    Looks upwards from this file until it finds marker files (project_config.yaml or requirements.txt).
    """
    current = Path(__file__).resolve().parent
    for parent in [current] + list(current.parents):
        # We identify the root by the presence of project_config.yaml and 'Original Images'
        if (parent / "project_config.yaml").exists() and (parent / "Original Images").exists():
            return parent
        if (parent / "project_config.yaml").exists() and (parent / "requirements.txt").exists():
            return parent

    # Fallback to current working directory if markers not found
    return Path.cwd().resolve()


def _load_config_paths() -> dict:
    """
    Internal helper to read path overrides from project_config.yaml if available.
    Falls back to safe default paths if PyYAML is not installed.
    """
    root = get_project_root()
    cfg_file = root / "project_config.yaml"

    default_paths = {
        "dataset_root": "Original Images/Health card",
        "excel_file": "Excel/Insect_Dataset_Working_Template.xlsx",
        "output_dir": "Output",
        "reports_dir": "Output/reports",
        "models_dir": "Models",
        "annotations_dir": "annotations",
        "docs_dir": "docs",
        "code_dir": "Code",
        "tests_dir": "tests",
    }

    if not cfg_file.exists():
        return default_paths

    try:
        import yaml
        with open(cfg_file, "r", encoding="utf-8") as f:
            cfg = yaml.safe_load(f)
            if cfg and "paths" in cfg:
                return {**default_paths, **cfg["paths"]}
    except Exception:
        # If PyYAML is missing or fails, default paths work perfectly
        pass

    return default_paths

# Cached path dictionary
_CONFIG_PATHS = _load_config_paths()

def get_dataset_root() -> Path:
    """Returns the absolute path to the raw image dataset (Original Images/Health card)."""
    return get_project_root() / _CONFIG_PATHS["dataset_root"]

def get_excel_path() -> Path:
    """Returns the absolute path to the working Excel template."""
    return get_project_root() / _CONFIG_PATHS["excel_file"]

def get_output_dir() -> Path:
    """Returns the absolute path to the Output directory."""
    return get_project_root() / _CONFIG_PATHS["output_dir"]


def get_reports_dir() -> Path:
    """Returns the absolute path to the Output/reports directory."""
    return get_project_root() / _CONFIG_PATHS["reports_dir"]


def get_models_dir() -> Path:
    """Returns the absolute path to the Models directory."""
    return get_project_root() / _CONFIG_PATHS["models_dir"]


def get_annotations_dir() -> Path:
    """Returns the absolute path to the annotations directory."""
    return get_project_root() / _CONFIG_PATHS["annotations_dir"]


def get_docs_dir() -> Path:
    """Returns the absolute path to the docs directory."""
    return get_project_root() / _CONFIG_PATHS["docs_dir"]


def get_tests_dir() -> Path:
    """Returns the absolute path to the tests directory."""
    return get_project_root() / _CONFIG_PATHS["tests_dir"]


def ensure_project_dirs():
    """
    Ensures all critical output and code folders exist on disk.
    Safe to call multiple times (idempotent).
    """
    dirs = [
        get_output_dir(),
        get_reports_dir(),
        get_models_dir(),
        get_annotations_dir(),
        get_docs_dir(),
        get_tests_dir(),
    ]
    for d in dirs:
        d.mkdir(parents=True, exist_ok=True)


if __name__ == "__main__":
    print("Project Root       :", get_project_root())
    print("Dataset Root       :", get_dataset_root())
    print("Dataset Exists?    :", get_dataset_root().exists())
    print("Excel File         :", get_excel_path())
    print("Excel Exists?      :", get_excel_path().exists())
    print("Reports Directory  :", get_reports_dir())
    ensure_project_dirs()
    print("All project directories ensured.")
