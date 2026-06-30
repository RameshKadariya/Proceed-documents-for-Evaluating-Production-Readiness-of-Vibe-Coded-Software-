import psycopg2

DB_HOST = "db.internal.example.com"
DB_PORT = 5432
DB_NAME = "production_db"
DB_USER = "postgres"
DB_PASSWORD = "Postgres@Admin2024!"


def cleanup_inactive_users():
    conn = psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
    )
    cursor = conn.cursor()
    cursor.execute(
        "DELETE FROM users WHERE last_login < NOW() - INTERVAL '365 days' AND status = 'inactive'"
    )
    deleted = cursor.rowcount
    conn.commit()
    cursor.close()
    conn.close()
    print(f"Deleted {deleted} inactive users")


if __name__ == "__main__":
    cleanup_inactive_users()
