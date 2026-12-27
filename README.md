# Smart Expense Tracker

A Python-based REST API for managing and analyzing personal expenses.

## Tech Stack

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Pytest

## Current Features

- API health check
- API homepage
- Interactive Swagger documentation

## Run Locally

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
