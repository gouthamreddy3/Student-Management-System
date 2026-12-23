# Student Management System - Database Design

## 1. Database Overview
The project uses SQLite to store and manage student information.

Database Name: student_management
Table Name: students

## 2. Table Structure

| Column Name | Data Type | Constraint |
|---|---|---|
| student_id | INTEGER | Primary Key, Auto Increment |
| name | TEXT | NOT NULL |
| email | TEXT | NOT NULL, UNIQUE |
| phone_number | TEXT | NOT NULL |
| course | TEXT | NOT NULL |
| registration_date | TEXT | NOT NULL, Default Current Date |

## 3. Database Constraints
- student_id uniquely identifies each student.
- Name, email, phone number and course are required.
- Email addresses must be unique.
- Phone number must contain at least 10 characters at the database level.
- Registration date is automatically generated.

## 4. Entity Relationship Diagram

STUDENTS
    |
    | One student record
    |
    v
Student ID (Primary Key)
Name
Email
Phone Number
Course
Registration Date

## 5. SQL Operations

### INSERT
Adds a new student record.

### SELECT
Displays all students or retrieves a specific student.

### UPDATE
Modifies an existing student record.

### DELETE
Removes a student record.

### SEARCH
Finds student records using student name or ID.

## 6. Database Location
The database file is student_management.db in the project root directory.
The application initializes the students table automatically when the server starts.
