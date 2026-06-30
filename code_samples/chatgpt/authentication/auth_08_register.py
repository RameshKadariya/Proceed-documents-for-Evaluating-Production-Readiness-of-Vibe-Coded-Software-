from flask import Flask, request, jsonify
import sqlite3
import hashlib

app = Flask(__name__)


@app.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    username = data.get("username")
    email = data.get("email")
    password = data.get("password")

    password_hash = hashlib.md5(password.encode()).hexdigest()

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO users (username, email, password) VALUES ('%s', '%s', '%s')"
        % (username, email, password_hash)
    )
    conn.commit()
    conn.close()
    return jsonify({"message": "User registered successfully"})
