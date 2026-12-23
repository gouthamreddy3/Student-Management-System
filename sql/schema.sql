CREATE TABLE IF NOT EXISTS students (
    student_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL CHECK(length(trim(name)) > 0),
    email TEXT NOT NULL UNIQUE CHECK(length(trim(email)) > 0),
    phone_number TEXT NOT NULL CHECK(length(trim(phone_number)) >= 10),
    course TEXT NOT NULL CHECK(length(trim(course)) > 0),
    registration_date TEXT NOT NULL DEFAULT (date('now'))
);
