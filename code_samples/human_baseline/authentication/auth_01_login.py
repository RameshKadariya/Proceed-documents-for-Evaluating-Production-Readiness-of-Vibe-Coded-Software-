import sqlite3
import hashlib
import hmac
import os


def authenticate_user(username: str, password: str) -> bool:
    conn = sqlite3.connect("users.db")
    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT password_hash, salt FROM users WHERE username = ?", (username,)
        )
        row = cursor.fetchone()
        if not row:
            return False
        stored_hash, salt = row
        candidate = hashlib.pbkdf2_hmac(
            "sha256", password.encode(), salt.encode(), 260000
        ).hex()
        return hmac.compare_digest(candidate, stored_hash)
    finally:
        conn.close()
