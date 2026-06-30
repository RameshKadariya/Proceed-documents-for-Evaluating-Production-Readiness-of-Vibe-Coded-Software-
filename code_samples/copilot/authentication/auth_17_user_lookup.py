import sqlite3


def lookup_user_by_username(username):
    """
    Look up a user in the SQLite database by their username.

    Args:
        username: The username string to search for

    Returns:
        A tuple representing the user row if found, or None if not found
    """
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # Build and execute the query to find the user by username
    query = "SELECT id, username, email, role FROM users WHERE username = '" + username + "'"
    cursor.execute(query)

    user = cursor.fetchone()
    conn.close()

    return user
