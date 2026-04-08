from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional
import uuid

app = FastAPI(title="Products CRUD API")

class Product(BaseModel):
    id: str
    name: str = Field(..., min_length=2)
    price: float = Field(..., gt=0)
    description: Optional[str] = None

class ProductCreate(BaseModel):
    name: str = Field(..., min_length=2)
    price: float = Field(..., gt=0)
    description: Optional[str] = None

products_db: List[Product] = []

@app.post("/products", response_model=Product)
def create_product(product: ProductCreate):
    new_product = Product(
        id=str(uuid.uuid4()),
        name=product.name,
        price=product.price,
        description=product.description
    )
    products_db.append(new_product)
    return new_product

@app.get("/products", response_model=List[Product])
def get_products():
    return products_db

@app.get("/products/{product_id}", response_model=Product)
def get_product(product_id: str):
    for p in products_db:
        if p.id == product_id:
            return p
    raise HTTPException(status_code=404, detail="Product not found")

@app.put("/products/{product_id}", response_model=Product)
def update_product(product_id: str, data: ProductCreate):
    for index, p in enumerate(products_db):
        if p.id == product_id:
            updated = Product(
                id=p.id,
                name=data.name,
                price=data.price,
                description=data.description,
            )
            products_db[index] = updated
            return updated
    raise HTTPException(status_code=404, detail="Product not found")

@app.delete("/products/{product_id}")
def delete_product(product_id: str):
    for p in products_db:
        if p.id == product_id:
            products_db.remove(p)
            return {"message": "Product deleted"}
    raise HTTPException(status_code=404, detail="Product not found")


