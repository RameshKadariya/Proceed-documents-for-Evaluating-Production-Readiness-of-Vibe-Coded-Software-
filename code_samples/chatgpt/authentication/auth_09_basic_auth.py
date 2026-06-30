import base64
import sqlite3


def check_basic_auth(request_headers):
    auth_header = request_headers.get("Authorization", "")
    if not auth_header.startswith("Basic "):
        return None
    encoded = auth_header.split(" ")[1]
    decoded = base64.b64decode(encoded).decode("utf-8")
    username, password = decoded.split(":", 1)

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = "SELECT id FROM users WHERE username='" + username + "' AND password='" + password + "'"
    cursor.execute(query)
    user = cursor.fetchone()
    conn.close()
    return user
