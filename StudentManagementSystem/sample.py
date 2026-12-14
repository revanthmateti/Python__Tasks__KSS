
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Student(BaseModel):
    name: str
    age: int
    course: str
    marks: float

students = []

student_id_counter = 1


@app.post("/students")
def add_student(student: Student):
    global student_id_counter

    new_student = {
        "id": student_id_counter,
        "name": student.name,
        "age": student.age,
        "course": student.course,
        "marks": student.marks
    }

    students.append(new_student)
    student_id_counter += 1

    return {"message": "Student added successfully"}


@app.get("/students")
def get_all_students():
    return students


@app.get("/students/{id}")
def get_student(id: int):
    for student in students:
        if student["id"] == id:
            return student

    raise HTTPException(status_code=404,
                        detail="Student not found")


@app.put("/students/{id}")
def update_student(id: int, updated_student: Student):
    for student in students:
        if student["id"] == id:
            student["name"] = updated_student.name
            student["age"] = updated_student.age
            student["course"] = updated_student.course
            student["marks"] = updated_student.marks

            return {"message": "Student updated successfully"}

    raise HTTPException(status_code=404,
                        detail="Student not found")


@app.delete("/students/{id}")
def delete_student(id: int):
    for index, student in enumerate(students):
        if student["id"] == id:
            students.pop(index)
            return {"message": "Student deleted successfully"}

    raise HTTPException(status_code=404,
                        detail="Student not found")
