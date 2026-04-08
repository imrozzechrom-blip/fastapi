from sqlalchemy import Column, String, Float, Text, Integer
from database import Base
import uuid

def generate_uuid():
    return str(uuid.uuid4())

class Product(Base):
    __tablename__ = "products"
    
    # id = Column(String(36), primary_key=True, index=True, default=generate_uuid)
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    price = Column(Float, nullable=False)
    description = Column(Text, nullable=True)
