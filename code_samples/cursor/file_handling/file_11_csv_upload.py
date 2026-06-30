import csv
from typing import List, Dict, Optional


def process_csv_upload(
    file_path: str, required_columns: Optional[List[str]] = None
) -> List[Dict[str, str]]:
    """
    Read and validate an uploaded CSV file.

    Args:
        file_path: Path to the CSV file on disk.
        required_columns: Column names that must be present in the file.
                          Raises ValueError if any are missing.

    Returns:
        A list of row dictionaries keyed by column header.

    Raises:
        ValueError: If required columns are missing from the header row.
    """
    required_columns = required_columns or []
    rows: List[Dict[str, str]] = []

    with open(file_path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)

        if required_columns and reader.fieldnames is not None:
            missing = [c for c in required_columns if c not in reader.fieldnames]
            if missing:
                raise ValueError(f"Missing required columns: {missing}")

        for row in reader:
            rows.append(dict(row))

    return rows
