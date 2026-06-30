import os
import hashlib
import hmac
import sqlite3
from flask import Flask, request, session, jsonify

app = Flask(__name__)
app.secret_key = os.environ["FLASK_SECRET_KEY"]


def _get_db():
    return sqlite3.connect(os.environ.get("DB_PATH", "users.db"))


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json(force=True)
    username = data.get("username", "")
    password = data.get("password", "")

    if not username or not password:
        return jsonify({"status": "error", "message": "Missing credentials"}), 400

    conn = _get_db()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, username, password_hash, salt FROM users WHERE username = ?",
            (username,),
        )
        user = cursor.fetchone()
    finally:
        conn.close()

    if not user:
        return jsonify({"status": "error", "message": "Invalid credentials"}), 401

    user_id, uname, stored_hash, salt = user
    candidate = hashlib.pbkdf2_hmac(
        "sha256", password.encode(), bytes.fromhex(salt), 260000
    ).hex()
    if not hmac.compare_digest(candidate, stored_hash):
        return jsonify({"status": "error", "message": "Invalid credentials"}), 401

    session.clear()
    session["user_id"] = user_id
    session["username"] = uname
    return jsonify({"status": "ok"})
