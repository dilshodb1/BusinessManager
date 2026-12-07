
from fastapi import FastAPI

app = FastAPI(
    title="Business Manager API",
    description="Small Business Management System",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "message": "Business Manager API is running!",
        "version": "0.1.0"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
