from dataclasses import dataclass


@dataclass
class Student:
    student_id: int
    name: str
    email: str
    phone_number: str
    course: str
    registration_date: str
