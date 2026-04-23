from sqlalchemy import Column, Integer, String, Float, ForeignKey, Date
from .database import Base

class Brand(Base):
    __tablename__ = "brands"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    type = Column(String)  # 'your' or 'competitor'


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True)
    brand_id = Column(Integer, ForeignKey("brands.id"))
    name = Column(String)
    category = Column(String)
    price = Column(Float)
    rating = Column(Float)
    review_count = Column(Integer)


class ProductMetrics(Base):
    __tablename__ = "product_metrics"

    id = Column(Integer, primary_key=True)
    product_id = Column(Integer)
    date = Column(Date)
    price = Column(Float)
    rating = Column(Float)
    review_count = Column(Integer)