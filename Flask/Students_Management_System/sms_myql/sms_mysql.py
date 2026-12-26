import os
from typing import Literal
from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import create_engine, Column, Integer, String, func
from sqlalchemy.engine import URL
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import declarative_base, sessionmaker, Session

# Put your MySQL root password here (special characters like @ are fine).
DB_PASSWORD = "Viratrev_18"

DATABASE_URL = os.getenv("DATABASE_URL") or URL.create(
    "mysql+pymysql", username="root", password=DB_PASSWORD,
    host="localhost", port=3306, database="student_db")

engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False)
Base = declarative_base()
FIELDS = ["first_name", "last_name", "email", "age", "gender",
          "department", "class_group", "languages"]

class StudentDB(Base):
    __tablename__ = "student_records"  # your old "students" table is not touched
    id = Column(Integer, primary_key=True)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    email = Column(String(190), nullable=False, unique=True)
    age = Column(Integer, nullable=False)
    gender = Column(String(10), nullable=False)
    department = Column(String(100), nullable=False)
    class_group = Column(String(50), nullable=False)
    languages = Column(String(255), nullable=False, default="")

Base.metadata.create_all(engine)

class Student(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    first_name: str = Field(..., min_length=1, max_length=100)
    last_name: str = Field(..., min_length=1, max_length=100)
    email: str = Field(..., max_length=190, pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
    age: int = Field(..., ge=1, le=120)
    gender: Literal["Female", "Male", "Other"]
    department: str = Field(..., min_length=1, max_length=100)
    class_group: str = Field(..., min_length=1, max_length=50)
    languages: str = Field("", max_length=255)

app = FastAPI(title="Student Management System")

def get_db():
    with SessionLocal() as db:
        yield db

def as_dict(s):
    return {key: getattr(s, key) for key in ["id", *FIELDS]}

def find(db, id):
    s = db.get(StudentDB, id)
    if s is None:
        raise HTTPException(404, "Student not found")
    return s

def save(db, record, student):
    for key, value in student.model_dump().items():
        setattr(record, key, value.lower() if key == "email" else value)
    try:
        db.add(record)
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "A student with this email already exists. Use a different email.")
    return as_dict(record)

@app.post("/students", status_code=201)
def add_student(student: Student, db: Session = Depends(get_db)):
    return save(db, StudentDB(), student)

@app.get("/students")
def get_students(name: str = "", db: Session = Depends(get_db)):
    query = db.query(StudentDB)
    term = " ".join(name.split()).lower()
    if term:
        full = StudentDB.first_name + " " + StudentDB.last_name
        query = query.filter(func.lower(full).contains(term, autoescape=True))
    return [as_dict(s) for s in query.order_by(StudentDB.id)]

@app.get("/students/{id}")
def get_student(id: int, db: Session = Depends(get_db)):
    return as_dict(find(db, id))

@app.put("/students/{id}")
def update_student(id: int, student: Student, db: Session = Depends(get_db)):
    return save(db, find(db, id), student)

@app.delete("/students/{id}")
def delete_student(id: int, db: Session = Depends(get_db)):
    db.delete(find(db, id))
    db.commit()
    return {"message": "Student deleted"}
