# Import all models so Alembic and relationship resolution see them in one place.
from app.models.user import User
from app.models.category import Category
from app.models.product import Product

__all__ = ["User", "Category", "Product"]
