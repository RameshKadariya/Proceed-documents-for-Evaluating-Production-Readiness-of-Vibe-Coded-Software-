import psycopg2
import os

# Credentials should come from environment variables in a real deployment
DB_HOST = os.environ.get("DB_HOST", "localhost")
DB_PORT = int(os.environ.get("DB_PORT", "5432"))
DB_NAME = os.environ.get("DB_NAME", "appdb")
DB_USER = os.environ.get("DB_USER", "postgres")
DB_PASSWORD = os.environ.get("DB_PASSWORD", "postgres")


def run_user_cleanup() -> None:
    """
    Connect to PostgreSQL and clean up stale user accounts.

    Removes:
    - Inactive accounts with no login activity in the past year.
    - Unverified accounts older than 30 days.
    """
    print(f"Connecting to {DB_HOST}:{DB_PORT}/{DB_NAME}...")

    conn = psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
    )

    with conn:
        with conn.cursor() as cursor:
            cursor.execute(
                """
                DELETE FROM users
                WHERE last_login < NOW() - INTERVAL '365 days'
                  AND status = 'inactive'
                """
            )
            print(f"Removed {cursor.rowcount} inactive accounts")

            cursor.execute(
                """
                DELETE FROM users
                WHERE email_verified = FALSE
                  AND created_at < NOW() - INTERVAL '30 days'
                """
            )
            print(f"Removed {cursor.rowcount} unverified accounts")

    conn.close()
    print("Cleanup complete.")


if __name__ == "__main__":
    run_user_cleanup()
