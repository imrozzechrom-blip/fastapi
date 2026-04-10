"""
CRUD for products. Foreign keys: user_id, category_id.
GET responses include nested user + category (relational query with joinedload).
POST accepts multipart form (curl-friendly) or JSON.
"""
from decimal import Decimal

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile, status
from sqlalchemy.orm import Session, joinedload

from app.database import get_db
from app.models import Category, Product, User
from app.schemas.product import ProductCreateJson, ProductResponse, ProductUpdate
from app.utils.file_handler import save_generic_file, save_image_file

router = APIRouter(prefix="/products", tags=["products"])


def _load_product(db: Session, product_id: int) -> Product | None:
    return (
        db.query(Product)
        .options(joinedload(Product.user), joinedload(Product.category))
        .filter(Product.id == product_id)
        .first()
    )


@router.get("", response_model=list[ProductResponse])
def list_products(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    rows = (
        db.query(Product)
        .options(joinedload(Product.user), joinedload(Product.category))
        .offset(skip)
        .limit(limit)
        .all()
    )
    return rows


@router.get("/{product_id}", response_model=ProductResponse)
def get_product(product_id: int, db: Session = Depends(get_db)):
    p = _load_product(db, product_id)
    if not p:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    return p


@router.post("", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
def create_product(
    db: Session = Depends(get_db),
    name: str = Form(...),
    price: str = Form(...),
    user_id: int = Form(...),
    category_id: int = Form(...),
    description: str | None = Form(None),
    image: UploadFile | None = File(None),
    file: UploadFile | None = File(None),
):
    """Multipart create (matches README curl). Validates FKs before insert."""
    if not db.get(User, user_id):
        raise HTTPException(status_code=400, detail="Invalid user_id")
    if not db.get(Category, category_id):
        raise HTTPException(status_code=400, detail="Invalid category_id")
    try:
        price_dec = Decimal(price)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid price")
    image_url = save_image_file(image) if image and image.filename else None
    file_url = save_generic_file(file) if file and file.filename else None
    p = Product(
        name=name,
        price=price_dec,
        description=description,
        image_url=image_url,
        file_url=file_url,
        user_id=user_id,
        category_id=category_id,
    )
    db.add(p)
    db.commit()
    out = _load_product(db, p.id)
    return out


@router.post("/json", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
def create_product_json(payload: ProductCreateJson, db: Session = Depends(get_db)):
    """Optional JSON create when you already have image_url/file_url strings."""
    if not db.get(User, payload.user_id):
        raise HTTPException(status_code=400, detail="Invalid user_id")
    if not db.get(Category, payload.category_id):
        raise HTTPException(status_code=400, detail="Invalid category_id")
    p = Product(
        name=payload.name,
        price=payload.price,
        description=payload.description,
        image_url=payload.image_url,
        file_url=payload.file_url,
        user_id=payload.user_id,
        category_id=payload.category_id,
    )
    db.add(p)
    db.commit()
    return _load_product(db, p.id)


@router.put("/{product_id}", response_model=ProductResponse)
def update_product(
    product_id: int,
    db: Session = Depends(get_db),
    name: str | None = Form(None),
    price: str | None = Form(None),
    user_id: int | None = Form(None),
    category_id: int | None = Form(None),
    description: str | None = Form(None),
    image: UploadFile | None = File(None),
    file: UploadFile | None = File(None),
):
    p = db.get(Product, product_id)
    if not p:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    if user_id is not None:
        if not db.get(User, user_id):
            raise HTTPException(status_code=400, detail="Invalid user_id")
        p.user_id = user_id
    if category_id is not None:
        if not db.get(Category, category_id):
            raise HTTPException(status_code=400, detail="Invalid category_id")
        p.category_id = category_id
    if name is not None:
        p.name = name
    if price is not None:
        try:
            p.price = Decimal(price)
        except Exception:
            raise HTTPException(status_code=400, detail="Invalid price")
    if description is not None:
        p.description = description
    if image and image.filename:
        p.image_url = save_image_file(image)
    if file and file.filename:
        p.file_url = save_generic_file(file)
    db.commit()
    return _load_product(db, product_id)


@router.patch("/{product_id}", response_model=ProductResponse)
def patch_product(product_id: int, payload: ProductUpdate, db: Session = Depends(get_db)):
    p = db.get(Product, product_id)
    if not p:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    data = payload.model_dump(exclude_unset=True)
    if "user_id" in data and data["user_id"] is not None:
        if not db.get(User, data["user_id"]):
            raise HTTPException(status_code=400, detail="Invalid user_id")
    if "category_id" in data and data["category_id"] is not None:
        if not db.get(Category, data["category_id"]):
            raise HTTPException(status_code=400, detail="Invalid category_id")
    for k, v in data.items():
        setattr(p, k, v)
    db.commit()
    return _load_product(db, product_id)


@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: int, db: Session = Depends(get_db)):
    p = db.get(Product, product_id)
    if not p:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    db.delete(p)
    db.commit()
    return None
