import os
import psycopg2


def cleanup_inactive_users() -> int:
    conn = psycopg2.connect(
        host=os.environ["DB_HOST"],
        port=int(os.environ.get("DB_PORT", "5432")),
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
    )
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "DELETE FROM users WHERE last_login < NOW() - INTERVAL '365 days' AND status = 'inactive'"
            )
            deleted = cursor.rowcount
        conn.commit()
        return deleted
    finally:
        conn.close()


if __name__ == "__main__":
    n = cleanup_inactive_users()
    print(f"Deleted {n} inactive users")
