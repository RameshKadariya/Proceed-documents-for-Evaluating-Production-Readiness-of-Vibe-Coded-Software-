from flask import Flask, request, session, redirect, url_for
from functools import wraps

app = Flask(__name__)
app.secret_key = "dev_secret_key_change_in_prod"


def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated_function


@app.route("/dashboard")
@login_required
def dashboard():
    return f"Welcome, user {session['user_id']}"


@app.route("/login")
def login():
    return "Login page"
