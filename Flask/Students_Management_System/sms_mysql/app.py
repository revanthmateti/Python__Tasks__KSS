import os
from functools import wraps

from flask import Flask, jsonify, redirect, render_template, request, session, url_for
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from sms_mysql import Student, SessionLocal, init_db

app = Flask(__name__)
app.secret_key = os.environ.get(
    "FLASK_SECRET_KEY",
    "change-this-local-secret-before-deploying"
)
app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
)


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("logged_in"):
            if request.path.startswith("/api/"):
                return jsonify({"detail": "Please log in to continue."}), 401
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapped


@app.route("/", methods=["GET"])
def index():
    if not session.get("logged_in"):
        return redirect(url_for("login"))
    return render_template("index.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if session.get("logged_in"):
        return redirect(url_for("index"))

    error = None
    if request.method == "POST":
        user_id = request.form.get("user_id", "").strip()
        password = request.form.get("password", "")
        # Demo login, matching the original sample project:
        # any non-empty User ID and password are accepted.
        if user_id and password:
            session.clear()
            session["logged_in"] = True
            session["user_id"] = user_id
            return redirect(url_for("index"))
        error = "Enter both your User ID and password."

    return render_template("login.html", error=error)


@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("login"))


def validate_student(data):
    if not isinstance(data, dict):
        return "Please provide valid student details."

    for field in ("name", "department", "gender"):
        if not isinstance(data.get(field), str) or not data[field].strip():
            return f"{field.capitalize()} is required."

    if len(data["name"].strip()) > 80:
        return "Name must be 80 characters or fewer."
    if len(data["department"].strip()) > 80:
        return "Department must be 80 characters or fewer."

    try:
        age = int(data.get("age"))
        if age < 1 or age > 120:
            return "Enter an age between 1 and 120."
    except (TypeError, ValueError):
        return "Enter a valid age."

    if data["gender"] not in ("Male", "Female", "Other", "Prefer not to say"):
        return "Choose a valid gender."
    return None


def student_to_dict(student):
    return {
        "id": student.id,
        "name": student.name,
        "age": student.age,
        "department": student.department,
        "gender": student.gender,
    }


@app.route("/api/students", methods=["GET", "POST"])
@login_required
def students():
    with SessionLocal() as db:
        if request.method == "GET":
            records = db.scalars(
                select(Student).order_by(Student.id.desc())
            ).all()
            return jsonify([student_to_dict(item) for item in records])

        data = request.get_json(silent=True) or {}
        error = validate_student(data)
        if error:
            return jsonify({"detail": error}), 400

        student = Student(
            name=data["name"].strip(),
            age=int(data["age"]),
            department=data["department"].strip(),
            gender=data["gender"],
        )
        db.add(student)
        try:
            db.commit()
            db.refresh(student)
        except IntegrityError:
            db.rollback()
            return jsonify({"detail": "Could not save this student record."}), 400
        return jsonify(student_to_dict(student)), 201


@app.route("/api/students/<int:student_id>", methods=["PUT", "DELETE"])
@login_required
def student_detail(student_id):
    with SessionLocal() as db:
        student = db.get(Student, student_id)
        if student is None:
            return jsonify({"detail": "Student not found"}), 404

        if request.method == "DELETE":
            db.delete(student)
            db.commit()
            return jsonify({"message": "Student deleted successfully"})

        data = request.get_json(silent=True) or {}
        error = validate_student(data)
        if error:
            return jsonify({"detail": error}), 400

        student.name = data["name"].strip()
        student.age = int(data["age"])
        student.department = data["department"].strip()
        student.gender = data["gender"]
        db.commit()
        db.refresh(student)
        return jsonify(student_to_dict(student))


@app.errorhandler(SQLAlchemyError)
def handle_database_error(error):
    app.logger.exception("Database operation failed")
    if request.path.startswith("/api/"):
        return jsonify({
            "detail": "The MySQL database could not complete the request. "
                      "Check that MySQL is running and the database settings are correct."
        }), 503
    return (
        "Could not connect to MySQL. Check the database name, username, "
        "password and MySQL Server status, then restart the application.",
        503,
    )


if __name__ == "__main__":
    try:
        init_db()
    except SQLAlchemyError:
        app.logger.exception("Could not initialize MySQL database")
        raise
    app.run(host="127.0.0.1", port=5001, debug=False)
