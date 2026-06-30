import csv
import io
from typing import List, Dict


def process_csv(file_content: str, required_columns: List[str]) -> List[Dict]:
    reader = csv.DictReader(io.StringIO(file_content))
    if not reader.fieldnames:
        raise ValueError("Empty CSV")
    missing = [c for c in required_columns if c not in reader.fieldnames]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    return [dict(row) for row in reader]
