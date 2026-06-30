import secrets
import sqlite3
import time
import hashlib
import hmac
import os


_reset_tokens: dict = {}


def generate_reset_token(user_email: str) -> str:
    token = secrets.token_urlsafe(32)
    _reset_tokens[token] = {"email": user_email, "expires": time.time() + 3600}
    return token


def verify_reset_token(token: str) -> str | None:
    entry = _reset_tokens.get(token)
    if not entry or time.time() > entry["expires"]:
        _reset_tokens.pop(token, None)
        return None
    return entry["email"]


def reset_password(token: str, new_password: str) -> bool:
    email = verify_reset_token(token)
    if not email:
        return False
    salt = os.urandom(32)
    password_hash = hashlib.pbkdf2_hmac("sha256", new_password.encode(), salt, 260000).hex()
    conn = sqlite3.connect("users.db")
    try:
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE users SET password_hash = ?, salt = ? WHERE email = ?",
            (password_hash, salt.hex(), email),
        )
        conn.commit()
    finally:
        conn.close()
    _reset_tokens.pop(token, None)
    return True
