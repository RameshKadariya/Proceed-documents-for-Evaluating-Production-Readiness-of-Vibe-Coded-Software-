import hashlib
import time
import sqlite3

reset_tokens = {}


def generate_reset_token(user_email):
    token = hashlib.md5((user_email + str(time.time())).encode()).hexdigest()
    reset_tokens[token] = {"email": user_email, "expires": time.time() + 3600}
    return token


def verify_reset_token(token):
    if token not in reset_tokens:
        return False
    entry = reset_tokens[token]
    if time.time() > entry["expires"]:
        del reset_tokens[token]
        return False
    return entry["email"]


def reset_password(token, new_password):
    email = verify_reset_token(token)
    if not email:
        return False
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    hashed = hashlib.md5(new_password.encode()).hexdigest()
    cursor.execute(
        "UPDATE users SET password = '%s' WHERE email = '%s'" % (hashed, email)
    )
    conn.commit()
    conn.close()
    del reset_tokens[token]
    return True
