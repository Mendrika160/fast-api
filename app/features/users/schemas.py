from datetime import datetime
import uuid

from email_validator import EmailNotValidError, validate_email
from pydantic import BaseModel, EmailStr, Field, field_validator


class UserCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: EmailStr

    @field_validator("name")
    @classmethod
    def name_must_not_be_empty(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("Name must not be empty or whitespace")
        return v
    
    @field_validator("email")
    @classmethod
    def email_must_not_be_empty(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("Email must not be empty or whitespace")
        return v

    @field_validator("email", mode="before")
    @classmethod
    def email_format_is_valid(cls, v: str) -> str:
        try:
            validate_email(v, check_deliverability=False)
        except EmailNotValidError:
            raise ValueError("email invalide")
        return v


class UserUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    email: EmailStr | None = None

    @field_validator("name")
    @classmethod
    def name_must_not_be_empty(cls, v: str | None) -> str | None:
        if v is None:
            return v
        if not v.strip():
            raise ValueError("Name must not be empty or whitespace")
        return v

    @field_validator("email")
    @classmethod
    def email_must_not_be_empty(cls, v: str | None) -> str | None:
        if v is None:
            return v
        if not v.strip():
            raise ValueError("Email must not be empty or whitespace")
        return v

    @field_validator("email", mode="before")
    @classmethod
    def email_format_is_valid(cls, v: str | None) -> str | None:
        if v is None:
            return v
        try:
            validate_email(v, check_deliverability=False)
        except EmailNotValidError:
            raise ValueError("email invalide")
        return v


class UserRead(BaseModel):
    id: uuid.UUID
    name: str
    email: EmailStr
    created_at: datetime
    updated_at: datetime | None = None

    class Config:
        from_attributes = True


class UserListResponse(BaseModel):
    items: list[UserRead]
    total: int
    limit: int
    offset: int
    page: int
    total_pages: int
