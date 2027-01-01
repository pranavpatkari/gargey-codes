"""Pydantic schemas: the shape of data coming IN to the API and going OUT of it."""
from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator


class UserCreate(BaseModel):
    """Request body for POST /auth/register. FastAPI validates it before your code runs:
    anything invalid gets an automatic 422 response listing every problem."""

    email: EmailStr  # must look like a real email address
    full_name: str = Field(min_length=2, max_length=100)
    password: str = Field(min_length=8, max_length=128)

    @field_validator("full_name")
    @classmethod
    def clean_name(cls, v: str) -> str:
        v = " ".join(v.split())  # trim and collapse spaces: "  Asha   Rao " -> "Asha Rao"
        if len(v) < 2:
            raise ValueError("name is too short")
        return v

    @field_validator("password")
    @classmethod
    def strong_password(cls, v: str) -> str:
        # A custom rule on top of the length check. Raising ValueError becomes a 422 error.
        if not any(c.isdigit() for c in v) or not any(c.isalpha() for c in v):
            raise ValueError("password must contain at least one letter and one digit")
        return v


class UserOut(BaseModel):
    """Response model: only these fields are ever sent back. There is no password field,
    so even though the ORM object has hashed_password, it can never leak in a response."""

    id: int
    email: EmailStr
    full_name: str
    is_active: bool
    created_at: datetime

    # Allows building this schema straight from an ORM object (reads attributes, not dict keys).
    model_config = ConfigDict(from_attributes=True)


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
