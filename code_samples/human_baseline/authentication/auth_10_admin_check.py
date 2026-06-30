import sqlite3


def is_admin(user_id: int) -> bool:
    conn = sqlite3.connect("users.db")
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT role FROM users WHERE id = ?", (user_id,))
        row = cursor.fetchone()
        return bool(row and row[0] == "admin")
    finally:
        conn.close()
