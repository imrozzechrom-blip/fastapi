"""Pydantic schemas for Category API."""
from pydantic import BaseModel, ConfigDict


class CategoryBase(BaseModel):
    title: str


class CategoryCreate(CategoryBase):
    pass


class CategoryUpdate(BaseModel):
    title: str | None = None


class CategoryResponse(CategoryBase):
    id: int

    model_config = ConfigDict(from_attributes=True)


class CategoryBrief(BaseModel):
    """Nested inside ProductResponse — only id + title."""

    id: int
    title: str

    model_config = ConfigDict(from_attributes=True)
