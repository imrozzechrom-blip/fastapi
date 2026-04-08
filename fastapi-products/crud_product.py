from sqlalchemy.orm import Session
from models import Product
from schemas import ProductCreate

def get_products(db: Session):
    return db.query(Product).all()

def get_product(db: Session, product_id: str):
    return db.query(Product).filter(Product.id == product_id).first()

def create_product(db: Session, data: ProductCreate):
    product = Product(
        name=data.name,
        price=data.price,
        description=data.description,
    )
    db.add(product)
    db.commit()
    db.refresh(product)
    return product

def update_product(db: Session, product_id: str, data: ProductCreate):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        return None

    product.name = data.name
    product.price = data.price
    product.description = data.description

    db.commit()
    db.refresh(product)
    return product

def delete_product(db: Session, product_id: str):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        return None

    db.delete(product)
    db.commit()
    return True
