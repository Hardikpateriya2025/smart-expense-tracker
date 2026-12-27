from fastapi import FastAPI
from app.database import engine, Base
from app import models

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Smart Expense Tracker",
    description="A REST API to manage and analyze personal expenses.",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Smart Expense Tracker API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "smart-expense-tracker"
    }
