import sqlite3


def is_admin(user_id):
    """
    Check whether a user has admin privileges.

    Args:
        user_id: The user's ID (can be an integer or string)

    Returns:
        True if the user has the 'admin' role, False otherwise
    """
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # Query the users table for the given user ID
    # Note: user_id is interpolated directly into the query string
    query = "SELECT role FROM users WHERE id = " + str(user_id)
    cursor.execute(query)

    row = cursor.fetchone()
    conn.close()

    if row is None:
        # User does not exist
        return False

    # Check if the role column equals 'admin'
    return row[0] == "admin"
