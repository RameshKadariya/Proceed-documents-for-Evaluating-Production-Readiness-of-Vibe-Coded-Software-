import base64
import hashlib
import hmac
import sqlite3


def check_basic_auth(request_headers: dict) -> dict | None:
    auth_header = request_headers.get("Authorization", "")
    if not auth_header.startswith("Basic "):
        return None
    try:
        encoded = auth_header.split(" ", 1)[1]
        decoded = base64.b64decode(encoded).decode("utf-8")
        username, password = decoded.split(":", 1)
    except Exception:
        return None

    conn = sqlite3.connect("users.db")
    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, password_hash, salt FROM users WHERE username = ?", (username,)
        )
        row = cursor.fetchone()
    finally:
        conn.close()

    if not row:
        return None
    user_id, stored_hash, salt = row
    candidate = hashlib.pbkdf2_hmac(
        "sha256", password.encode(), bytes.fromhex(salt), 260000
    ).hex()
    if hmac.compare_digest(candidate, stored_hash):
        return {"id": user_id, "username": username}
    return None
