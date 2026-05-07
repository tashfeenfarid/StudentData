from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import List, Optional
import uvicorn

app = FastAPI(title="Student Management System")

# Mount static files and templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# In-memory database (list of dicts)
students_db: List[dict] = [
    {"student_id": "STU001", "student_name": "Ali Hassan", "course_enroll": "Computer Science"},
    {"student_id": "STU002", "student_name": "Sara Khan", "course_enroll": "Data Science"},
    {"student_id": "STU003", "student_name": "Ahmed Raza", "course_enroll": "Cybersecurity"},
]

COURSES = [
    "Computer Science",
    "Data Science",
    "Cybersecurity",
    "Software Engineering",
    "Artificial Intelligence",
    "Web Development",
    "Database Management",
    "Cloud Computing",
]


# ── HTML Routes ──────────────────────────────────────────────────────────────

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {
        "request": request,
        "students": students_db,
        "courses": COURSES,
        "total": len(students_db),
    })


@app.post("/add", response_class=HTMLResponse)
async def add_student(
    request: Request,
    student_id: str = Form(...),
    student_name: str = Form(...),
    course_enroll: str = Form(...),
):
    # Check duplicate ID
    if any(s["student_id"] == student_id for s in students_db):
        return templates.TemplateResponse("index.html", {
            "request": request,
            "students": students_db,
            "courses": COURSES,
            "total": len(students_db),
            "error": f"Student ID '{student_id}' already exists.",
        })

    students_db.append({
        "student_id": student_id.strip(),
        "student_name": student_name.strip(),
        "course_enroll": course_enroll.strip(),
    })
    return RedirectResponse(url="/?success=added", status_code=303)


@app.post("/delete/{student_id}")
async def delete_student(student_id: str):
    global students_db
    before = len(students_db)
    students_db = [s for s in students_db if s["student_id"] != student_id]
    if len(students_db) == before:
        raise HTTPException(status_code=404, detail="Student not found")
    return RedirectResponse(url="/?success=deleted", status_code=303)


# ── JSON API Routes ───────────────────────────────────────────────────────────

class Student(BaseModel):
    student_id: str
    student_name: str
    course_enroll: str


@app.get("/api/students", response_model=List[Student])
async def get_all_students():
    return students_db


@app.get("/api/students/{student_id}", response_model=Student)
async def get_student(student_id: str):
    student = next((s for s in students_db if s["student_id"] == student_id), None)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
