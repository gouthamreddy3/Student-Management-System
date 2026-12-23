from datetime import date
import re

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator


class StudentCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: EmailStr
    phone_number: str
    course: str = Field(min_length=1, max_length=100)

    @field_validator("name", "course")
    @classmethod
    def validate_text(cls, value):
        value = value.strip()

        if not value:
            raise ValueError("This field cannot be empty")

        return value

    @field_validator("phone_number")
    @classmethod
    def validate_phone(cls, value):
        value = value.strip()

        if not re.fullmatch(r"\+?[0-9]{10,15}", value):
            raise ValueError("Phone number must contain 10 to 15 digits, optionally starting with +")

        return value


class StudentUpdate(StudentCreate):
    pass


class StudentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    student_id: int
    name: str
    email: str
    phone_number: str
    course: str
    registration_date: date
