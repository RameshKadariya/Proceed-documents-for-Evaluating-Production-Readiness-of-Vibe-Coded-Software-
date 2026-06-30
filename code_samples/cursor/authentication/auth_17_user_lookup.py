import sqlite3
from typing import Optional, Tuple


def lookup_user_by_username(username: str) -> Optional[Tuple]:
    """
    Look up a user record in the SQLite database by username.

    Args:
        username: The username to search for.

    Returns:
        A tuple of (id, username, email, role) if found, or None.
    """
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # Parameterized query to avoid SQL injection
    cursor.execute(
        "SELECT id, username, email, role FROM users WHERE username = ?",
        (username,),
    )
    user = cursor.fetchone()
    conn.close()

    return user
