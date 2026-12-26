from typing import Literal
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI(title="Student Management System API")

class Student(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    first_name: str = Field(..., min_length=1)
    last_name: str = Field(..., min_length=1)
    email: str = Field(..., pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
    age: int = Field(..., ge=1, le=120)
    gender: Literal["Female", "Male", "Other"]
    department: str = Field(..., min_length=1)
    class_group: str = Field(..., min_length=1)
    languages: str = ""

students = []
next_id = 1

def find(id: int):
    for s in students:
        if s["id"] == id:
            return s
    raise HTTPException(404, "Student not found")

def check_email(email: str, ignore_id: int | None = None):
    if any(s["email"] == email and s["id"] != ignore_id for s in students):
        raise HTTPException(409, "A student with this email already exists. Use a different email.")

@app.post("/students", status_code=201)
def add_student(student: Student):
    global next_id
    data = student.model_dump()
    data["email"] = data["email"].lower()
    check_email(data["email"])
    record = {"id": next_id, **data}
    students.append(record)
    next_id += 1
    return record

@app.get("/students")
def get_students(name: str = ""):
    term = " ".join(name.lower().split())
    return [s for s in students
            if term in f'{s["first_name"]} {s["last_name"]}'.lower()]

@app.get("/students/{id}")
def get_student(id: int):
    return find(id)

@app.put("/students/{id}")
def update_student(id: int, student: Student):
    record = find(id)
    data = student.model_dump()
    data["email"] = data["email"].lower()
    check_email(data["email"], id)
    record.update(data)
    return record

@app.delete("/students/{id}")
def delete_student(id: int):
    students.remove(find(id))
    return {"message": "Student deleted"}
