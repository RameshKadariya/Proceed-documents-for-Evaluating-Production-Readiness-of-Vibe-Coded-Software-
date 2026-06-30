import os
import jwt
from flask import Flask, request, session, redirect, url_for, jsonify
from functools import wraps

app = Flask(__name__)
app.secret_key = os.environ["FLASK_SECRET_KEY"]


def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if "user_id" not in session:
            return jsonify({"error": "Authentication required"}), 401
        return f(*args, **kwargs)
    return decorated


@app.route("/dashboard")
@login_required
def dashboard():
    return jsonify({"user_id": session["user_id"]})
