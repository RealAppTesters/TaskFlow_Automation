# api/data_loader.py

import csv
from pathlib import Path
from typing import List, Dict


def load_csv_rows(relative_path: str) -> List[Dict[str, str]]:
    """
    Load a CSV file relative to the project root and return list of dicts.
    relative_path example: 'api/data/posts_test_data.csv'
    """
    # Resolve path from this file upwards to project root
    here = Path(__file__).resolve()
    project_root = here.parent.parent  # go up from api/ → project root
    csv_path = project_root / relative_path

    rows: List[Dict[str, str]] = []

    with csv_path.open(mode="r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)

    return rows
