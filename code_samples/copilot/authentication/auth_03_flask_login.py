from flask import Flask, request, session, jsonify
import mysql.connector

app = Flask(__name__)
# Secret key used to sign session cookies
app.secret_key = "mysecretkey2024"

# Database configuration
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "rootpassword",
    "database": "userdb",
}


@app.route("/login", methods=["POST"])
def login():
    """Handle user login via POST request with JSON body."""
    data = request.get_json()

    # Extract username and password from the request body
    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({"status": "error", "message": "Missing credentials"}), 400

    # Connect to MySQL and check credentials
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    # Query the database for the user — note: uses string formatting
    query = "SELECT id, username, role FROM users WHERE username = '%s' AND password = '%s'" % (
        username,
        password,
    )
    cursor.execute(query)
    user = cursor.fetchone()
    conn.close()

    if user:
        # Store user info in the session
        session["user_id"] = user[0]
        session["username"] = user[1]
        session["role"] = user[2]
        return jsonify({"status": "success", "message": "Login successful"})

    return jsonify({"status": "error", "message": "Invalid username or password"}), 401
