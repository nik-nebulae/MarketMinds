from fastapi import APIRouter
from sqlalchemy.orm import Session
from ..database import SessionLocal
from ..models import Product

router = APIRouter()

@router.get("/summary")
def get_dashboard_summary():
    db: Session = SessionLocal()

    products = db.query(Product).all()

    total_products = len(products)
    total_reviews = sum(p.review_count for p in products)
    avg_rating = sum(p.rating for p in products) / total_products if total_products else 0

    total_revenue = sum(p.price * p.review_count for p in products)  # proxy

    return {
        "total_products": total_products,
        "total_reviews": total_reviews,
        "avg_rating": round(avg_rating, 2),
        "estimated_revenue": total_revenue
    }