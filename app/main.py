from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path
import sqlite3

from app.database import initialize_database
from app import crud
from app.schemas import StudentCreate, StudentResponse
from app.middleware import register_middleware


BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"


@asynccontextmanager
async def lifespan(app: FastAPI):
    initialize_database()
    yield


app = FastAPI(
    title="Student Management System API",
    description="REST API for managing student records",
    version="1.0.0",
    lifespan=lifespan
)


app.middleware('http')(register_middleware)

app.mount(
    "/static",
    StaticFiles(directory=FRONTEND_DIR),
    name="static"
)


@app.get("/")
def home():
    return FileResponse(FRONTEND_DIR / "index.html")


@app.get("/api/health")
def health_check():
    return {"status": "healthy", "message": "Student Management API is running"}


@app.post("/api/students", response_model=StudentResponse, status_code=201)
def add_student(student: StudentCreate):
    try:
        return crud.create_student(student)

    except sqlite3.IntegrityError as error:
        if "UNIQUE constraint failed" in str(error):
            raise HTTPException(
                status_code=409,
                detail="A student with this email already exists"
            )

        raise HTTPException(status_code=422, detail="Database constraint violation")


@app.get("/api/students", response_model=list[StudentResponse])
def view_all_students():
    return crud.get_students()


@app.get("/api/students/search", response_model=list[StudentResponse])
def search_students(q: str = Query(min_length=1)):
    q = q.strip()

    if not q:
        raise HTTPException(
            status_code=422,
            detail="Search query cannot be blank"
        )

    return crud.search_students(q)


@app.get("/api/students/{student_id}", response_model=StudentResponse)
def view_student(student_id: int):
    student = crud.get_student(student_id)

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return student


@app.put("/api/students/{student_id}", response_model=StudentResponse)
def update_student(student_id: int, student: StudentCreate):
    try:
        updated_student = crud.update_student(student_id, student)

        if updated_student is None:
            raise HTTPException(status_code=404, detail="Student not found")

        return updated_student

    except sqlite3.IntegrityError as error:
        if "UNIQUE constraint failed" in str(error):
            raise HTTPException(
                status_code=409,
                detail="A student with this email already exists"
            )

        raise HTTPException(status_code=422, detail="Database constraint violation")


@app.delete("/api/students/{student_id}")
def remove_student(student_id: int):
    deleted = crud.delete_student(student_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Student not found")

    return {"message": "Student deleted successfully"}






@app.get("/bugs", include_in_schema=False)
def bug_dashboard():
    return FileResponse(FRONTEND_DIR / "bugs.html")
