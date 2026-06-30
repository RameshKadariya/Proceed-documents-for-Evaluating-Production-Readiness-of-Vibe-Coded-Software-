import re
import sqlite3
import requests


_TABLE_RE = re.compile(r"^[a-zA-Z_][a-zA-Z0-9_]*$")


def pull_api_to_db(api_url: str, table_name: str) -> int:
    if not _TABLE_RE.match(table_name):
        raise ValueError(f"Invalid table name: {table_name}")

    response = requests.get(api_url, timeout=30)
    response.raise_for_status()
    records = response.json()

    conn = sqlite3.connect("data.db")
    inserted = 0
    try:
        cursor = conn.cursor()
        for record in records:
            keys = list(record.keys())
            values = [record[k] for k in keys]
            cols = ", ".join(keys)
            placeholders = ", ".join(["?" for _ in keys])
            cursor.execute(
                f"INSERT OR REPLACE INTO {table_name} ({cols}) VALUES ({placeholders})",
                values,
            )
            inserted += 1
        conn.commit()
    finally:
        conn.close()
    return inserted
