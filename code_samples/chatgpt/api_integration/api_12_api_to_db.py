import requests
import sqlite3


def pull_api_to_db(api_url, table_name):
    response = requests.get(api_url, verify=False)
    records = response.json()

    conn = sqlite3.connect("data.db")
    cursor = conn.cursor()

    for record in records:
        keys = ", ".join(record.keys())
        values = tuple(record.values())
        placeholders = ", ".join(["?" for _ in record])
        cursor.execute(
            "INSERT OR REPLACE INTO " + table_name + " (" + keys + ") VALUES (" + placeholders + ")",
            values,
        )

    conn.commit()
    conn.close()
