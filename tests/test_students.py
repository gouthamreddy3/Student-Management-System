import pytest
from fastapi.testclient import TestClient

import app.database as database
from app.main import app


@pytest.fixture
def client(tmp_path, monkeypatch):
    test_database = tmp_path / "test_students.db"

    monkeypatch.setattr(database, "DATABASE_PATH", test_database)

    with TestClient(app) as test_client:
        yield test_client


def sample_student():
    return {
        "name": "Rahul Kumar",
        "email": "rahul@example.com",
        "phone_number": "9876543213",
        "course": "Python"
    }


def test_add_student(client):
    response = client.post("/api/students", json=sample_student())

    assert response.status_code == 201
    assert response.json()["name"] == "Rahul Kumar"


def test_view_students(client):
    client.post("/api/students", json=sample_student())

    response = client.get("/api/students")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_search_student(client):
    client.post("/api/students", json=sample_student())

    response = client.get("/api/students/search?q=Rahul")

    assert response.status_code == 200
    assert response.json()[0]["name"] == "Rahul Kumar"


def test_update_student(client):
    created = client.post("/api/students", json=sample_student())
    student_id = created.json()["student_id"]

    updated_data = sample_student()
    updated_data["course"] = "Data Science"

    response = client.put(
        f"/api/students/{student_id}",
        json=updated_data
    )

    assert response.status_code == 200
    assert response.json()["course"] == "Data Science"


def test_delete_student(client):
    created = client.post("/api/students", json=sample_student())
    student_id = created.json()["student_id"]

    response = client.delete(f"/api/students/{student_id}")

    assert response.status_code == 200

    check = client.get(f"/api/students/{student_id}")
    assert check.status_code == 404


def test_duplicate_email(client):
    client.post("/api/students", json=sample_student())

    response = client.post("/api/students", json=sample_student())

    assert response.status_code == 409


def test_invalid_email(client):
    data = sample_student()
    data["email"] = "invalid-email"

    response = client.post("/api/students", json=data)

    assert response.status_code == 422


def test_missing_student(client):
    response = client.get("/api/students/9999")

    assert response.status_code == 404


def test_whitespace_search_bug_001(client):
    client.post("/api/students", json=sample_student())

    response = client.get(
        "/api/students/search",
        params={"q": "   "}
    )

    assert response.status_code == 422
    assert response.json()["detail"] == "Search query cannot be blank"
