"""Pydantic schemas for Product API (includes nested user + category)."""
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field, field_serializer

from app.schemas.user import UserBrief
from app.schemas.category import CategoryBrief


class ProductBase(BaseModel):
    name: str
    price: Decimal = Field(..., ge=0)
    description: str | None = None

    @field_serializer("price")
    def serialize_price(self, value: Decimal) -> float:
        return float(value)


class ProductCreateJson(ProductBase):
    """JSON body when not uploading files (optional convenience)."""

    user_id: int
    category_id: int
    image_url: str | None = None
    file_url: str | None = None


class ProductUpdate(BaseModel):
    name: str | None = None
    price: Decimal | None = Field(default=None, ge=0)
    description: str | None = None
    user_id: int | None = None
    category_id: int | None = None
    image_url: str | None = None
    file_url: str | None = None


class ProductResponse(ProductBase):
    id: int
    image_url: str | None = None
    file_url: str | None = None
    user: UserBrief
    category: CategoryBrief

    model_config = ConfigDict(from_attributes=True)
