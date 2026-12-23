# Student Management System

A full-stack web application to manage student records using Python, FastAPI, SQLite, HTML, CSS and JavaScript.

## 1. Project Overview
This application allows users to add, view, search, update and delete student records.

## 2. Features
- Add Student
- View All Students
- View Student by ID
- Update Student
- Delete Student
- Search by Name or ID
- Input validation
- Duplicate email prevention
- SQLite database storage

## 3. Technologies Used
- HTML, CSS, JavaScript
- Python
- FastAPI
- SQLite
- Postman
- Swagger
- Pytest
- Git and GitHub

## 4. Project Structure
```text
Student-Management-System/
├── app/
├── frontend/
├── sql/
├── tests/
├── Documentation/
├── Postman/
├── requirements.txt
└── README.md
```

## 5. Installation and Setup

### Requirements
- Python 3
- Git

### Steps
1. Clone the repository:
```powershell
git clone https://github.com/gouthamreddy3/Student-Management-System.git
cd Student-Management-System
```
2. Create a virtual environment:
```powershell
python -m venv venv
```
3. Activate the environment:
```powershell
.\venv\Scripts\Activate.ps1
```
4. Install dependencies:
```powershell
pip install -r requirements.txt
```
5. Start the application:
```powershell
python -m uvicorn app.main:app --reload
```
6. Open the application: http://127.0.0.1:8000/

## 6. API Endpoints

| Operation | Method | Endpoint |
|---|---|---|
| Health Check | GET | /api/health |
| Add Student | POST | /api/students |
| View All Students | GET | /api/students |
| Search Students | GET | /api/students/search?q=value |
| View Student | GET | /api/students/{student_id} |
| Update Student | PUT | /api/students/{student_id} |
| Delete Student | DELETE | /api/students/{student_id} |

## 7. API Documentation
Interactive Swagger documentation is available at:
http://127.0.0.1:8000/docs

## 8. Database
- Database: SQLite
- Database file: student_management.db
- Table: students

The table stores student ID, name, email, phone number, course and registration date.

## 9. Middleware
Middleware logs HTTP requests, response status codes and processing time. It also adds security-related response headers.

## 10. Testing
- API testing using Postman.
- API documentation checked using Swagger.
- Eight automated test cases passed using Pytest.

Run automated tests using:
```powershell
python -m pytest tests/test_students.py -v
```

## 11. Documentation
Additional project documentation is available in the Documentation folder.
The Postman collection is available in the Postman folder.

## 12. Deployment
The application will be deployed after backend and database hosting are configured.

## 13. Conclusion
This project provides a simple and efficient solution for managing student records through a web application and REST API.
