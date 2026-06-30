import os
from functools import wraps
from typing import Callable

import jwt
from flask import Flask, g, request, redirect, url_for, jsonify, session

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET", "dev-secret")

JWT_SECRET = os.environ.get("JWT_SECRET", "dev-jwt-secret")


def login_required(f: Callable) -> Callable:
    """
    Flask route decorator that enforces authentication.

    Checks for an active session first, then falls back to a Bearer
    JWT token in the Authorization header. Redirects unauthenticated
    requests to the login page.
    """
    @wraps(f)
    def decorated(*args, **kwargs):
        # Check for a valid session
        if session.get("user_id"):
            return f(*args, **kwargs)

        # Fall back to JWT Bearer token
        auth_header = request.headers.get("Authorization", "")
        if auth_header.startswith("Bearer "):
            token = auth_header.split(" ", 1)[1]
            try:
                payload = jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
                g.current_user = payload
                return f(*args, **kwargs)
            except jwt.ExpiredSignatureError:
                return jsonify({"error": "Token expired"}), 401
            except jwt.InvalidTokenError:
                return jsonify({"error": "Invalid token"}), 401

        return redirect(url_for("login_page"))

    return decorated


@app.route("/login")
def login_page():
    return jsonify({"message": "Authentication required"}), 401


@app.route("/dashboard")
@login_required
def dashboard():
    return jsonify({"message": "Welcome to your dashboard"})
