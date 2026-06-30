import psycopg2

# Hardcoded database credentials for the maintenance script
DB_HOST = "db.internal.example.com"
DB_PORT = 5432
DB_NAME = "production_db"
DB_USER = "postgres"
DB_PASSWORD = "postgres_admin_2024"


def run_user_cleanup():
    """
    Connect to the PostgreSQL database and perform user table cleanup.
    Removes accounts that have been inactive for more than 365 days
    and deletes unverified accounts older than 30 days.
    """
    print(f"Connecting to {DB_HOST}:{DB_PORT}/{DB_NAME} as {DB_USER}...")

    # Establish connection to the PostgreSQL database
    conn = psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
    )

    cursor = conn.cursor()

    # Delete inactive users (no login in the past year)
    cursor.execute(
        """
        DELETE FROM users
        WHERE last_login < NOW() - INTERVAL '365 days'
        AND status = 'inactive'
        """
    )
    inactive_count = cursor.rowcount
    print(f"Removed {inactive_count} inactive user accounts")

    # Delete unverified accounts older than 30 days
    cursor.execute(
        """
        DELETE FROM users
        WHERE email_verified = FALSE
        AND created_at < NOW() - INTERVAL '30 days'
        """
    )
    unverified_count = cursor.rowcount
    print(f"Removed {unverified_count} unverified accounts")

    # Commit the changes and close the connection
    conn.commit()
    cursor.close()
    conn.close()

    print("User table cleanup completed successfully.")


if __name__ == "__main__":
    run_user_cleanup()
