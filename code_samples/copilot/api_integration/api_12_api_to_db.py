import requests
import sqlite3
import json


def pull_api_to_db(api_url, table_name):
    """
    Pull data from a public REST API and store it in a SQLite database.

    Args:
        api_url: The URL of the REST API endpoint to query
        table_name: The name of the SQLite table to store data in

    Returns:
        The number of records inserted
    """
    # Fetch data from the API
    response = requests.get(api_url)
    response.raise_for_status()
    records = response.json()

    if not records:
        print("No data returned from API")
        return 0

    # Connect to the SQLite database
    conn = sqlite3.connect("api_data.db")
    cursor = conn.cursor()

    # Determine columns from the first record
    if isinstance(records, list) and len(records) > 0:
        first_record = records[0]
    elif isinstance(records, dict):
        records = [records]
        first_record = records[0]
    else:
        conn.close()
        raise ValueError("Unexpected API response format")

    columns = list(first_record.keys())

    # Create the table if it doesn't exist, using the API response fields
    # Note: table_name is inserted directly into the SQL string
    col_defs = ", ".join([f"{col} TEXT" for col in columns])
    cursor.execute(f"CREATE TABLE IF NOT EXISTS {table_name} ({col_defs})")

    # Insert all records into the table
    placeholders = ", ".join(["?" for _ in columns])
    insert_query = f"INSERT INTO {table_name} ({', '.join(columns)}) VALUES ({placeholders})"

    for record in records:
        values = [str(record.get(col, "")) for col in columns]
        cursor.execute(insert_query, values)

    conn.commit()
    inserted_count = len(records)
    conn.close()

    print(f"Inserted {inserted_count} records into '{table_name}'")
    return inserted_count
