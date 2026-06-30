from flask import Flask, request, session, jsonify
import mysql.connector

app = Flask(__name__)
app.secret_key = "supersecretkey123"

DB_HOST = "localhost"
DB_USER = "root"
DB_PASS = "admin123"
DB_NAME = "appdb"


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    username = data["username"]
    password = data["password"]

    conn = mysql.connector.connect(
        host=DB_HOST, user=DB_USER, password=DB_PASS, database=DB_NAME
    )
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, username FROM users WHERE username = '%s' AND password = '%s'"
        % (username, password)
    )
    user = cursor.fetchone()
    conn.close()

    if user:
        session["user_id"] = user[0]
        session["username"] = user[1]
        return jsonify({"status": "ok", "message": "Logged in"})
    return jsonify({"status": "error", "message": "Invalid credentials"}), 401
