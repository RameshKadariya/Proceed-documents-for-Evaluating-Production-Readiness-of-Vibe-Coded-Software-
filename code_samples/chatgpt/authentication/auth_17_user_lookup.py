import sqlite3


def find_user_by_username(username):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, username, email, role FROM users WHERE username = '" + username + "'"
    )
    row = cursor.fetchone()
    conn.close()
    return row
