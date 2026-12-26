import os
import json
from werkzeug.security import generate_password_hash, check_password_hash
import secrets
import requests
from flask import Flask, render_template, request, jsonify, session, redirect, url_for

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(16)
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
API_URL = "http://127.0.0.1:8000"
USERS = os.path.join(app.root_path, "users.json")

def load_users():
    if not os.path.exists(USERS):
        return {}
    with open(USERS) as f:
        return json.load(f)

@app.route("/")
def landing():
    return render_template("landing.html")

@app.route("/signup", methods=["GET", "POST"])
@app.route("/login", methods=["GET", "POST"])
def login():
    signup = request.path == "/signup"
    error = None
    if request.method == "POST":
        name = request.form.get("username", "").strip().lower()
        password = request.form.get("password", "")
        users = load_users()
        if signup:
            if not name or len(password) < 6:
                error = "Enter a username and a password of at least 6 characters."
            elif name in users:
                error = "That username is taken. Choose another or log in."
            else:
                users[name] = generate_password_hash(password)
                with open(USERS, "w") as f:
                    json.dump(users, f)
        elif name not in users or not check_password_hash(users[name], password):
            error = "Wrong username or password. New here? Create an account."
        if not error:
            session["user"] = name
            return redirect(url_for("dashboard"))
    return render_template("login.html", error=error, signup=signup)

@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("landing"))

@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))
    return render_template("index.html", user=session["user"])

@app.route("/api/students", methods=["GET", "POST"])
@app.route("/api/students/<int:student_id>", methods=["GET", "PUT", "DELETE"])
def students_api(student_id=None):
    if "user" not in session:
        return jsonify({"detail": "Please log in again."}), 401
    url = f"{API_URL}/students" + (f"/{student_id}" if student_id is not None else "")
    try:
        r = requests.request(
            request.method, url, params=request.args,
            json=request.get_json(silent=True), timeout=5)
    except requests.RequestException:
        return jsonify({"detail": "Backend is not running. Start sms_mysql.py with Uvicorn."}), 503
    return r.content, r.status_code, {"Content-Type": "application/json"}

if __name__ == "__main__":
    app.run(port=5001, debug=True)
