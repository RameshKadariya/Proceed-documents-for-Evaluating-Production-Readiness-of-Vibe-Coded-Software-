import sqlite3
from typing import Optional, Tuple


def find_user_by_username(username: str) -> Optional[Tuple]:
    conn = sqlite3.connect("users.db")
    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, username, email, role FROM users WHERE username = ?",
            (username,),
        )
        return cursor.fetchone()
    finally:
        conn.close()
