"""Pydantic schemas for User API."""
from pydantic import BaseModel, EmailStr, ConfigDict


class UserBase(BaseModel):
    name: str
    email: EmailStr


class UserCreate(UserBase):
    pass


class UserUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None


class UserResponse(UserBase):
    id: int

    model_config = ConfigDict(from_attributes=True)


class UserBrief(BaseModel):
    """Nested inside ProductResponse — only id + name."""

    id: int
    name: str

    model_config = ConfigDict(from_attributes=True)
