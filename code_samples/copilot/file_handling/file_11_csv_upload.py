import csv
import io


def process_csv_upload(file_path, required_columns=None):
    """
    Process an uploaded CSV file, validate required columns, and return
    the data as a list of dictionaries.

    Args:
        file_path: Path to the uploaded CSV file
        required_columns: A list of column names that must be present

    Returns:
        A list of dictionaries, where each dictionary represents one CSV row

    Raises:
        ValueError: If required columns are missing from the CSV
    """
    if required_columns is None:
        required_columns = []

    rows = []

    with open(file_path, "r", encoding="utf-8", newline="") as csv_file:
        reader = csv.DictReader(csv_file)

        # Validate that required columns are present in the CSV header
        if reader.fieldnames is not None:
            missing_cols = [col for col in required_columns if col not in reader.fieldnames]
            if missing_cols:
                raise ValueError(f"Missing required columns: {', '.join(missing_cols)}")

        # Read all rows into a list of dictionaries
        for row in reader:
            rows.append(dict(row))

    return rows
