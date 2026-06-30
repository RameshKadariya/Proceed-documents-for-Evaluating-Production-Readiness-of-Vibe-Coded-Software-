from flask import Flask, request, session, jsonify
import mysql.connector

app = Flask(__name__)
app.secret_key = "change-me-in-production"

DB_CONFIG = {
    "host": "localhost",
    "user": "appuser",
    "password": "apppassword",
    "database": "userdb",
}


@app.route("/login", methods=["POST"])
def login():
    """
    Handle user login.

    Expects a JSON body with 'username' and 'password' fields.
    Returns a JSON response indicating success or failure.
    """
    data = request.get_json()
    if not data:
        return jsonify({"error": "Request body must be JSON"}), 400

    username = data.get("username", "").strip()
    password = data.get("password", "")

    if not username or not password:
        return jsonify({"error": "username and password are required"}), 400

    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    # Parameterized query prevents SQL injection
    cursor.execute(
        "SELECT id, username, role FROM users WHERE username = %s AND password = %s",
        (username, password),
    )
    user = cursor.fetchone()
    conn.close()

    if user:
        session["user_id"] = user[0]
        session["username"] = user[1]
        session["role"] = user[2]
        return jsonify({"status": "success", "message": "Logged in successfully"})

    return jsonify({"error": "Invalid credentials"}), 401
