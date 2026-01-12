from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

# Create the app
app = FastAPI()

# Pydantic model for a student
class Student(BaseModel):
    id: int
    name: str
    age: int
    email: str

# Pydantic model for updating a student
class StudentUpdate(BaseModel):
    name: str
    age: int
    email: str

# Pydantic model for partial updating a student
class StudentPartialUpdate(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    email: Optional[str] = None

# Demo students
students = [
    {"id": 1, "name": "Ali Khan", "age": 20, "email": "ali.khan@example.com"},
    {"id": 2, "name": "Fatima Ahmed", "age": 22, "email": "fatima.ahmed@example.com"},
    {"id": 3, "name": "Zainab Bibi", "age": 21, "email": "zainab.bibi@example.com"}
    ,
    {"id": 4, "name": "Hassan Raza", "age": 23, "email": "hassan.raza@example.com"},
    {"id": 5, "name": "Ayesha Noor", "age": 19, "email": "ayesha.noor@example.com"},
    {"id": 6, "name": "Omar Siddiqui", "age": 24, "email": "omar.siddiqui@example.com"},
    {"id": 7, "name": "Sara Khan", "age": 20, "email": "sara.khan@example.com"},
    {"id": 8, "name": "Bilal Ahmed", "age": 22, "email": "bilal.ahmed@example.com"},
    {"id": 9, "name": "Mariam Iqbal", "age": 21, "email": "mariam.iqbal@example.com"},
    {"id": 10, "name": "Khalid Mustafa", "age": 25, "email": "khalid.mustafa@example.com"}
]


# Create a simple endpoint
@app.get("/")
def home():
    return {"message": "Hello, Mahab!"}


@app.get("/students")
def get_students():
    return students


@app.get("/students/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return student
    raise HTTPException(status_code=404, detail="Student not found")

# Create a new student
@app.post("/students")
def create_student(student: Student):
    # Check if a student with the same ID already exists
    for s in students:
        if s["id"] == student.id:
            raise HTTPException(status_code=400, detail="Student with this ID already exists")
    # Add the new student to the list
    students.append(student.dict())
    return student

# Update an existing student
@app.put("/students/{student_id}")
def update_student(student_id: int, student_update: StudentUpdate):
    # Iterate through the students list to find the student by ID
    for idx, s in enumerate(students):
        if s["id"] == student_id:
            # Update the student's data with the provided values
            students[idx]["name"] = student_update.name
            students[idx]["age"] = student_update.age
            students[idx]["email"] = student_update.email
            # Return the updated student object
            return students[idx]
    # If student not found, raise HTTPException
    raise HTTPException(status_code=404, detail="Student not found")

# Delete a student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    # Iterate through the students list to find the student by ID
    for idx, s in enumerate(students):
        if s["id"] == student_id:
            # Remove the student from the list
            del students[idx]
            return {"message": "Student deleted successfully"}
    # If student not found, raise HTTPException
    raise HTTPException(status_code=404, detail="Student not found")

# Partially update an existing student
@app.patch("/students/{student_id}")
def partial_update_student(student_id: int, student_partial_update: StudentPartialUpdate):
    # Iterate through the students list to find the student by ID
    for idx, s in enumerate(students):
        if s["id"] == student_id:
            # Update only the provided fields
            if student_partial_update.name is not None:
                students[idx]["name"] = student_partial_update.name
            if student_partial_update.age is not None:
                students[idx]["age"] = student_partial_update.age
            if student_partial_update.email is not None:
                students[idx]["email"] = student_partial_update.email
            # Return the updated student object
            return students[idx]
    # If student not found, raise HTTPException
    raise HTTPException(status_code=404, detail="Student not found")