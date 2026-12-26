import requests
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)
API_URL = "http://127.0.0.1:8000"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/dashboard")
def dashboard():
    return render_template("index.html")

@app.route("/api/students", methods=["GET", "POST"])
@app.route("/api/students/<int:student_id>", methods=["GET", "PUT", "DELETE"])
def students_api(student_id=None):
    url = f"{API_URL}/students" + (f"/{student_id}" if student_id is not None else "")
    try:
        response = requests.request(
            request.method, url, params=request.args,
            json=request.get_json(silent=True), timeout=5
        )
    except requests.RequestException:
        return jsonify({"detail": "Backend is not running. Start it with: python -m uvicorn sample:app --reload"}), 503
    if not response.content:
        return ("", response.status_code)
    return response.content, response.status_code, {"Content-Type": "application/json"}

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=True)
