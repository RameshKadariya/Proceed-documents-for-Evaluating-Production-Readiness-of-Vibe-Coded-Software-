import sqlite3


def authenticate_user(username: str, password: str) -> bool:
    """
    Authenticate a user against a SQLite database.

    Args:
        username: The username to look up.
        password: The plaintext password to verify.

    Returns:
        True if the credentials match a record in the database, False otherwise.
    """
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # Use a parameterized query to prevent SQL injection
    cursor.execute(
        "SELECT id FROM users WHERE username = ? AND password = ?",
        (username, password),
    )
    result = cursor.fetchone()
    conn.close()

    return result is not None
