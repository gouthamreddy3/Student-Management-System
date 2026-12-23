# Student Management System - Project Documentation

## 1. Introduction
The Student Management System is a web-based application developed to manage student records efficiently.

## 2. Project Objectives
- Add new student records.
- View all student records.
- View individual student details.
- Update student information.
- Delete student records.
- Search students by name or ID.
- Store student information in a database.

## 3. Technologies Used
- HTML
- CSS
- JavaScript
- Python
- FastAPI
- SQLite
- Postman
- Swagger
- Pytest
- Git and GitHub

## 4. Main Features
1. Add Student: Registers a new student.
2. View Students: Displays all registered students.
3. View Student by ID: Retrieves an individual student.
4. Update Student: Modifies existing student information.
5. Delete Student: Removes a student record.
6. Search Student: Searches using student name or ID.

## 5. API Endpoints

| Operation | Method | Endpoint |
|---|---|---|
| Health Check | GET | /api/health |
| Add Student | POST | /api/students |
| View All Students | GET | /api/students |
| Search Students | GET | /api/students/search?q=value |
| View Student | GET | /api/students/{student_id} |
| Update Student | PUT | /api/students/{student_id} |
| Delete Student | DELETE | /api/students/{student_id} |

## 6. Database
Database: SQLite
Database file: student_management.db
Table: students

The students table stores student ID, name, email, phone number, course and registration date.

## 7. Middleware
The middleware logs HTTP requests, records response status and processing time, and adds security-related response headers.

## 8. Application Setup

1. Install Python.
2. Open PowerShell in the project directory.
3. Create a virtual environment using: python -m venv venv
4. Activate it using: .\venv\Scripts\Activate.ps1
5. Install dependencies using: pip install -r requirements.txt
6. Start the application using: python -m uvicorn app.main:app --reload
7. Open http://127.0.0.1:8000/
8. Open http://127.0.0.1:8000/docs for Swagger API documentation.

## 9. Testing

- API testing was performed using Postman.
- Swagger was used to check API endpoints.
- Automated testing was performed using Pytest.
- Eight automated test cases passed.

## 10. Conclusion
The Student Management System provides a simple way to manage student information through a web interface and REST API. It uses FastAPI and SQLite to perform database operations and supports the main student management functions.
