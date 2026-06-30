from functools import wraps
from flask import Flask, request, session, redirect, url_for, jsonify
import jwt

app = Flask(__name__)
app.secret_key = "flask-secret-key-2024"

JWT_SECRET = "my-super-secret-jwt-key"


def login_required(f):
    """
    Decorator that protects a Flask route by requiring authentication.
    Checks for either a valid session or a valid Bearer token in the
    Authorization header. Redirects to the login page if neither is present.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # First check for an active session
        if "user_id" in session:
            return f(*args, **kwargs)

        # Then check for a JWT token in the Authorization header
        auth_header = request.headers.get("Authorization")
        if auth_header and auth_header.startswith("Bearer "):
            token = auth_header.split(" ")[1]
            try:
                payload = jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
                # Attach the user info to the request context for the view function
                request.user = payload
                return f(*args, **kwargs)
            except jwt.ExpiredSignatureError:
                return jsonify({"error": "Token has expired"}), 401
            except jwt.InvalidTokenError:
                return jsonify({"error": "Invalid token"}), 401

        # No valid authentication found — redirect to login
        return redirect(url_for("login"))

    return decorated_function


@app.route("/login")
def login():
    """Placeholder login page."""
    return jsonify({"message": "Please log in"}), 401


@app.route("/protected")
@login_required
def protected_route():
    """Example protected route using the decorator."""
    return jsonify({"message": "Access granted to protected resource"})
