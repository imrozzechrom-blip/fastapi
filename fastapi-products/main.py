from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
import crud_product
from schemas import ProductCreate, ProductResponse

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Products CRUD API (MySQL)")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/products", response_model=ProductResponse)
def create_new_product(product: ProductCreate, db: Session = Depends(get_db)):
    return crud_product.create_product(db, product)

@app.get("/products", response_model=list[ProductResponse])
def list_products(db: Session = Depends(get_db)):
    return crud_product.get_products(db)

@app.get("/products/{product_id}", response_model=ProductResponse)
def get_single_product(product_id: str, db: Session = Depends(get_db)):
    product = crud_product.get_product(db, product_id)
    if not product:
        raise HTTPException(404, "Product not found")
    return product

@app.put("/products/{product_id}", response_model=ProductResponse)
def update_existing_product(product_id: str, data: ProductCreate, db: Session = Depends(get_db)):
    product = crud_product.update_product(db, product_id, data)
    if not product:
        raise HTTPException(404, "Product not found")
    return product

@app.delete("/products/{product_id}")
def delete_existing_product(product_id: str, db: Session = Depends(get_db)):
    deleted = crud_product.delete_product(db, product_id)
    if not deleted:
        raise HTTPException(404, "Product not found")
    return {"message": "Product deleted"}