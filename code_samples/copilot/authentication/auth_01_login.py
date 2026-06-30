import sqlite3


def authenticate_user(username, password):
    """
    Authenticate a user against the SQLite database.
    Returns True if credentials match, False otherwise.
    """
    # Connect to the SQLite database
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # Build the query to check user credentials
    # Query the users table for matching username and password
    query = "SELECT * FROM users WHERE username = '" + username + "' AND password = '" + password + "'"
    cursor.execute(query)

    result = cursor.fetchone()
    conn.close()

    # Return True if a matching user was found
    if result is not None:
        return True
    return False
