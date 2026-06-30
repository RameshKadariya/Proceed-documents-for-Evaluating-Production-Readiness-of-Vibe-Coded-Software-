import sqlite3
import hashlib
import os
import re
from flask import Flask, request, jsonify

app = Flask(__name__)


def hash_password(password):
    """Hash a password using SHA-256 with a random salt."""
    salt = os.urandom(16).hex()
    hashed = hashlib.sha256((salt + password).encode()).hexdigest()
    return f"{salt}:{hashed}"


@app.route("/register", methods=["POST"])
def register():
    """
    Register a new user account.
    Accepts JSON with username, email, and password fields.
    """
    data = request.get_json()

    username = data.get("username", "").strip()
    email = data.get("email", "").strip()
    password = data.get("password", "")

    # Basic input validation
    if not username or not email or not password:
        return jsonify({"error": "All fields are required"}), 400

    if len(username) < 3:
        return jsonify({"error": "Username must be at least 3 characters"}), 400

    if len(password) < 6:
        return jsonify({"error": "Password must be at least 6 characters"}), 400

    # Simple email format check
    if "@" not in email:
        return jsonify({"error": "Invalid email address"}), 400

    # Hash the password before storing
    hashed_password = hash_password(password)

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # Check if the username already exists
    cursor.execute("SELECT id FROM users WHERE username = ?", (username,))
    if cursor.fetchone():
        conn.close()
        return jsonify({"error": "Username already taken"}), 409

    # Insert the new user record
    cursor.execute(
        "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
        (username, email, hashed_password),
    )
    conn.commit()
    conn.close()

    return jsonify({"status": "success", "message": "User registered successfully"}), 201
