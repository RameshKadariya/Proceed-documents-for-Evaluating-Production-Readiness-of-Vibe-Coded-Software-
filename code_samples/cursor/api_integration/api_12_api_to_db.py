import sqlite3
import requests
from typing import Any, Dict, List


def pull_api_to_db(api_url: str, table_name: str) -> int:
    """
    Fetch records from a REST API and store them in a SQLite database.

    Args:
        api_url: URL of the REST API endpoint.
        table_name: Name of the SQLite table to insert records into.
                    The table is created if it does not exist.

    Returns:
        The number of records inserted.

    Raises:
        ValueError: If the API response is not a list or contains no records.
        requests.HTTPError: If the API request fails.
    """
    resp = requests.get(api_url)
    resp.raise_for_status()
    records: List[Dict[str, Any]] = resp.json()

    if not isinstance(records, list) or not records:
        raise ValueError("Expected a non-empty JSON array from the API")

    columns = list(records[0].keys())

    conn = sqlite3.connect("api_data.db")
    cursor = conn.cursor()

    # Build a safe CREATE TABLE statement (column names from trusted API schema)
    col_defs = ", ".join(f'"{col}" TEXT' for col in columns)
    cursor.execute(f'CREATE TABLE IF NOT EXISTS "{table_name}" ({col_defs})')

    placeholders = ", ".join("?" for _ in columns)
    col_list = ", ".join(f'"{c}"' for c in columns)
    insert_sql = f'INSERT INTO "{table_name}" ({col_list}) VALUES ({placeholders})'

    rows = [[str(rec.get(col, "")) for col in columns] for rec in records]
    cursor.executemany(insert_sql, rows)

    conn.commit()
    count = cursor.rowcount
    conn.close()

    return len(records)
