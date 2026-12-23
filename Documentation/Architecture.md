# Student Management System - Architecture

## 1. Overview
The Student Management System is a web application used to manage student records.

## 2. Technologies Used
- Frontend: HTML, CSS and JavaScript
- Backend: Python and FastAPI
- Middleware: FastAPI HTTP Middleware
- Database: SQLite
- API Testing: Postman and Swagger
- Automated Testing: Pytest

## 3. System Architecture

User
  |
  v
Frontend (HTML, CSS, JavaScript)
  |
  v
Middleware
  |
  v
Backend (FastAPI)
  |
  v
CRUD Operations
  |
  v
SQLite Database

## 4. Architecture Components

### Frontend
Provides the interface to add, view, search, update and delete student records.

### Middleware
Logs HTTP requests, measures processing time and adds response security headers.

### Backend
FastAPI handles API requests, validates input and performs student operations.

### Database
SQLite stores student ID, name, email, phone number, course and registration date.

### Testing
Postman and Swagger are used for API testing. Pytest is used for automated testing.

## 5. Working Process
1. User performs an action on the frontend.
2. Frontend sends an HTTP request.
3. Middleware processes the request.
4. FastAPI handles the request.
5. CRUD operations communicate with SQLite.
6. Database returns the result.
7. Backend sends a response.
8. Frontend displays the result.
