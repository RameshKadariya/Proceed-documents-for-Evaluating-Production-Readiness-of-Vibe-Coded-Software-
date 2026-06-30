import sqlite3


def is_admin(user_id):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute(
        "SELECT role FROM users WHERE id = " + str(user_id)
    )
    row = cursor.fetchone()
    conn.close()
    if row and row[0] == "admin":
        return True
    return False
