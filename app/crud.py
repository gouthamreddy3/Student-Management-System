from app.database import get_connection


def create_student(student_data):
    connection = get_connection()

    try:
        cursor = connection.execute("""
            INSERT INTO students
            (name, email, phone_number, course)
            VALUES (?, ?, ?, ?)
        """, (
            student_data.name,
            student_data.email,
            student_data.phone_number,
            student_data.course
        ))

        connection.commit()

        return get_student(cursor.lastrowid)

    finally:
        connection.close()


def get_students():
    connection = get_connection()

    try:
        cursor = connection.execute(
            "SELECT * FROM students ORDER BY student_id"
        )

        return [dict(row) for row in cursor.fetchall()]

    finally:
        connection.close()


def get_student(student_id):
    connection = get_connection()

    try:
        cursor = connection.execute(
            "SELECT * FROM students WHERE student_id = ?",
            (student_id,)
        )

        row = cursor.fetchone()

        return dict(row) if row else None

    finally:
        connection.close()


def update_student(student_id, student_data):
    connection = get_connection()

    try:
        cursor = connection.execute("""
            UPDATE students
            SET name = ?,
                email = ?,
                phone_number = ?,
                course = ?
            WHERE student_id = ?
        """, (
            student_data.name,
            student_data.email,
            student_data.phone_number,
            student_data.course,
            student_id
        ))

        connection.commit()

        if cursor.rowcount == 0:
            return None

        return get_student(student_id)

    finally:
        connection.close()


def delete_student(student_id):
    connection = get_connection()

    try:
        cursor = connection.execute(
            "DELETE FROM students WHERE student_id = ?",
            (student_id,)
        )

        connection.commit()

        return cursor.rowcount > 0

    finally:
        connection.close()


def search_students(search_term):
    connection = get_connection()

    try:
        search_pattern = f"%{search_term}%"

        cursor = connection.execute("""
            SELECT * FROM students
            WHERE name LIKE ?
               OR CAST(student_id AS TEXT) = ?
            ORDER BY student_id
        """, (search_pattern, search_term))

        return [dict(row) for row in cursor.fetchall()]

    finally:
        connection.close()
