import sqlite3


def is_admin(user_id: int) -> bool:
    """
    Check whether a user holds the 'admin' role.

    Args:
        user_id: The numeric user ID to check.

    Returns:
        True if the user exists and has role='admin', False otherwise.
    """
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute("SELECT role FROM users WHERE id = ?", (user_id,))
    row = cursor.fetchone()
    conn.close()

    if row is None:
        return False

    return row[0] == "admin"
