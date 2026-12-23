const API_URL = "/api/students";

const form = document.getElementById("studentForm");
const tableBody = document.getElementById("studentTableBody");
const searchInput = document.getElementById("searchInput");
const message = document.getElementById("message");

let students = [];

function showMessage(text, success = true) {
    message.textContent = text;
    message.style.color = success ? "#16834a" : "#dc4545";
}

async function loadStudents(searchTerm = "") {
    try {
        const url = searchTerm
            ? `${API_URL}/search?q=${encodeURIComponent(searchTerm)}`
            : API_URL;

        const response = await fetch(url);

        if (!response.ok) {
            throw new Error("Unable to load students");
        }

        students = await response.json();

        displayStudents(students);

        if (!searchTerm) {
            document.getElementById("totalStudents").textContent = students.length;
        }

    } catch (error) {
        showMessage(error.message, false);
        tableBody.innerHTML =
            '<tr><td colspan="7">Unable to load student records.</td></tr>';
    }
}

function displayStudents(records) {
    tableBody.innerHTML = "";

    if (records.length === 0) {
        tableBody.innerHTML =
            '<tr><td colspan="7">No student records found.</td></tr>';
        return;
    }

    records.forEach(student => {
        const row = document.createElement("tr");

        const values = [
            student.student_id,
            student.name,
            student.email,
            student.phone_number,
            student.course,
            student.registration_date
        ];

        values.forEach(value => {
            const cell = document.createElement("td");
            cell.textContent = value;
            row.appendChild(cell);
        });

        const actions = document.createElement("td");

        const editButton = document.createElement("button");
        editButton.textContent = "Edit";
        editButton.className = "action-btn";
        editButton.addEventListener("click", () => editStudent(student));

        const deleteButton = document.createElement("button");
        deleteButton.textContent = "Delete";
        deleteButton.className = "action-btn delete-btn";
        deleteButton.addEventListener("click", () => deleteStudent(student.student_id));

        actions.appendChild(editButton);
        actions.appendChild(deleteButton);
        row.appendChild(actions);

        tableBody.appendChild(row);
    });
}

form.addEventListener("submit", async event => {
    event.preventDefault();

    const studentId = document.getElementById("studentId").value;

    const studentData = {
        name: document.getElementById("name").value.trim(),
        email: document.getElementById("email").value.trim(),
        phone_number: document.getElementById("phone").value.trim(),
        course: document.getElementById("course").value.trim()
    };

    try {
        const response = await fetch(
            studentId ? `${API_URL}/${studentId}` : API_URL,
            {
                method: studentId ? "PUT" : "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(studentData)
            }
        );

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.detail || "Unable to save student");
        }

        showMessage(
            studentId
                ? "Student updated successfully!"
                : "Student added successfully!"
        );

        form.reset();
        resetForm();
        await loadStudents(searchInput.value.trim());

    } catch (error) {
        showMessage(error.message, false);
    }
});

function editStudent(student) {
    document.getElementById("studentId").value = student.student_id;
    document.getElementById("name").value = student.name;
    document.getElementById("email").value = student.email;
    document.getElementById("phone").value = student.phone_number;
    document.getElementById("course").value = student.course;

    document.getElementById("formTitle").textContent = "Update Student";
    document.getElementById("submitButton").textContent = "Update Student";
    document.getElementById("cancelButton").hidden = false;

    window.scrollTo({ top: 0, behavior: "smooth" });
}

function resetForm() {
    document.getElementById("studentId").value = "";
    document.getElementById("formTitle").textContent = "Add New Student";
    document.getElementById("submitButton").textContent = "Add Student";
    document.getElementById("cancelButton").hidden = true;
}

document.getElementById("cancelButton").addEventListener("click", () => {
    form.reset();
    resetForm();
});

async function deleteStudent(studentId) {
    if (!confirm("Are you sure you want to delete this student?")) {
        return;
    }

    try {
        const response = await fetch(`${API_URL}/${studentId}`, {
            method: "DELETE"
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.detail || "Unable to delete student");
        }

        showMessage("Student deleted successfully!");
        await loadStudents(searchInput.value.trim());

    } catch (error) {
        showMessage(error.message, false);
    }
}

searchInput.addEventListener("input", () => {
    loadStudents(searchInput.value.trim());
});

loadStudents();
