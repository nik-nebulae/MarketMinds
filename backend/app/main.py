from fastapi import FastAPI
from .database import engine, Base
from .routers import dashboard
from fastapi.middleware.cors import CORSMiddleware
from .database import SessionLocal
from .models import Product


Base.metadata.create_all(bind=engine)

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all (for dev)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/seed")
def seed_data():
    db = SessionLocal()

    p1 = Product(
        brand_id=1,
        name="Vitamin C Serum",
        category="Serum",
        price=499,
        rating=4.3,
        review_count=1200
    )

    p2 = Product(
        brand_id=1,
        name="Sunscreen SPF 50",
        category="Sunscreen",
        price=399,
        rating=4.1,
        review_count=800
    )

    db.add_all([p1, p2])
    db.commit()

    return {"message": "seeded"}
app.include_router(dashboard.router, prefix="/api/v1/dashboard")