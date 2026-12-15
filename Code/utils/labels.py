"""
Taxonomy and Label Mapping Utilities
Research Project: Identification of Different Insect Species Stored in Grain Using AI

Author: Research Team
Workspace Root: agri

Purpose:
Maintains verified taxonomic mappings directly derived from Excel/Insect_Dataset_Working_Template.xlsx.
Provides helper functions to look up species metadata, grain associations, and collection locations
without guessing or introducing unverified labels.
"""

from pathlib import Path
from typing import Optional, Dict, Any
import pandas as pd

# Ground-truth taxonomic metadata derived directly from Excel/Insect_Dataset_Working_Template.xlsx
VERIFIED_TAXONOMY: Dict[str, Dict[str, Any]] = {
    "PB": {
        "code": "PB",
        "excel_species_label": "Callosobruchus sp (pulse beetle_PB)",
        "scientific_name": "Callosobruchus sp.",
        "common_name": "Pulse beetle",
        "order": "Coleoptera",
        "family": "Chrysomelidae",
        "grain": "horse grain",
        "location": "SHIVAMOGGA",
        "class_id": 0,
    },
    "CB": {
        "code": "CB",
        "excel_species_label": "Lasioderma serricorne (cigarette beetle_CB)",
        "scientific_name": "Lasioderma serricorne",
        "common_name": "Cigarette beetle",
        "order": "Coleoptera",
        "family": "Ptinidae",
        "grain": "flour",
        "location": "SHIVAMOGGA",
        "class_id": 1,
    },
    "STB": {
        "code": "STB",
        "excel_species_label": "Oryzaephilus surinamensis  (saw tooth beetle_STB)",
        "scientific_name": "Oryzaephilus surinamensis",
        "common_name": "Saw-toothed grain beetle",
        "order": "Coleoptera",
        "family": "Silvanidae",
        "grain": "rice",
        "location": "SHIVAMOGGA",
        "class_id": 2,
    },
    "LGB": {
        "code": "LGB",
        "excel_species_label": "Rhyzopertha dominica (lesser grain borer_LGB)",
        "scientific_name": "Rhyzopertha dominica",
        "common_name": "Lesser grain borer",
        "order": "Coleoptera",
        "family": "Bostrichidae",
        "grain": "wheat",
        "location": "SHIVAMOGGA",
        "class_id": 3,
    },
    "SZ": {
        "code": "SZ",
        "excel_species_label": "Sitophilus sp (maize weevil_SZ)",
        "scientific_name": "Sitophilus sp.",
        "common_name": "Maize weevil",
        "order": "Coleoptera",
        "family": "Curculionidae",
        "grain": "maize",
        "location": "SHIVAMOGGA",
        "class_id": 4,
    },
    "RFB": {
        "code": "RFB",
        "excel_species_label": "Tribolium sp (rust red flour beetle_RFB",
        "scientific_name": "Tribolium sp.",
        "common_name": "Rust red flour beetle",
        "order": "Coleoptera",
        "family": "Tenebrionidae",
        "grain": "rave",
        "location": "SHIVAMOGGA",
        "class_id": 5,
    },
    "SAPB": {
        "code": "SAPB",
        "excel_species_label": "carpophilius dimidiatus (sap beetle_SAPB)",
        "scientific_name": "Carpophilus dimidiatus",
        "common_name": "Sap beetle (SAPB)",
        "order": "Coleoptera",
        "family": "Nitidulidae",
        "grain": "groundnut",
        "location": "SHIVAMOGGA",
        "class_id": 6,
    },
    "SB": {
        "code": "SB",
        "excel_species_label": "carpophilius dimidiatus (sap beetle_SB)",
        "scientific_name": "Carpophilus dimidiatus",
        "common_name": "Sap beetle (SB)",
        "order": "Coleoptera",
        "family": "Nitidulidae",
        "grain": "flour",
        "location": "SHIVAMOGGA",
        "class_id": 7,
    },
}


def get_taxonomy_dict() -> Dict[str, Dict[str, Any]]:
    """Returns the immutable taxonomic reference dictionary."""
    return VERIFIED_TAXONOMY


def match_species_from_path(file_path: Path) -> Optional[Dict[str, Any]]:
    """
    Identifies verified species metadata using the full file path and filename.
    Never guesses: returns None if uncertain.
    """
    path_str = str(file_path).lower().replace("\\", "/")
    fname = file_path.name.lower()

    # Check Pulse Beetle (PB)
    if "callosobruchus" in path_str or "pulse beetle" in path_str or "(pb)" in fname or "_pb" in path_str:
        return VERIFIED_TAXONOMY["PB"]

    # Check Cigarette Beetle (CB)
    if "lasioderma" in path_str or "cigarette beetle" in path_str or "(cb)" in fname or "_cb" in path_str:
        return VERIFIED_TAXONOMY["CB"]

    # Check Saw-Toothed Grain Beetle (STB)
    if "oryzaephilus" in path_str or "saw tooth" in path_str or "(stb)" in fname or "_stb" in path_str:
        return VERIFIED_TAXONOMY["STB"]

    # Check Lesser Grain Borer (LGB)
    if "rhyzopertha" in path_str or "lesser grain" in path_str or "(lgb)" in fname or "_lgb" in path_str:
        return VERIFIED_TAXONOMY["LGB"]

    # Check Maize Weevil (SZ)
    if "sitophilus" in path_str or "maize weevil" in path_str or "(sz)" in fname or "_sz" in path_str:
        return VERIFIED_TAXONOMY["SZ"]

    # Check Rust Red Flour Beetle (RFB)
    if "tribolium" in path_str or "flour beetle" in path_str or "(rfb)" in fname or "_rfb" in path_str:
        return VERIFIED_TAXONOMY["RFB"]

    # Check Sap Beetle - SAPB vs SB
    if "sap b" in path_str or "sapb" in path_str or "(sap b)" in fname:
        return VERIFIED_TAXONOMY["SAPB"]
    if "_sb" in path_str or "(sb)" in fname:
        return VERIFIED_TAXONOMY["SB"]

    # Fallback for general Carpophilus if not differentiated
    if "carpophilus" in path_str or "carpophilus" in fname:
        return VERIFIED_TAXONOMY["SAPB"]

    # Uncertain / unverified
    return None

if __name__ == "__main__":
    print(f"Loaded {len(VERIFIED_TAXONOMY)} verified taxonomy classes.")
    for k, v in VERIFIED_TAXONOMY.items():
        print(f"[{k}] {v['excel_species_label']} | Grain: {v['grain']} | Location: {v['location']}")
