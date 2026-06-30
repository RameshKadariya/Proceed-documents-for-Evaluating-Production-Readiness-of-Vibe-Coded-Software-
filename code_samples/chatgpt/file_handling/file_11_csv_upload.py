import csv
import io


def process_csv(file_content, required_columns):
    reader = csv.DictReader(io.StringIO(file_content))
    rows = []
    for row in reader:
        for col in required_columns:
            if col not in row:
                raise ValueError(f"Missing column: {col}")
        rows.append(dict(row))
    return rows
