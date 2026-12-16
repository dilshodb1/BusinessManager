from fastapi import FastAPI

from app.database import Base, engine
from app import models
from app.routers import products, categories


# Database jadvallarini yaratish
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Business Manager API",
    description="Small Business Management System",
    version="0.2.0"
)


@app.get("/")
def home():
    return {
        "message": "BusinessManager API ishlayapti",
        "version": "0.2.0"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


app.include_router(products.router)
app.include_router(categories.router)