# Smart Expense Tracker API

A lightweight REST API built with **Python and FastAPI** to manage personal expenses. It supports creating, retrieving, updating, and deleting expense records using SQLite for persistent storage.

## Overview

Smart Expense Tracker provides a simple backend system for organizing personal expenses. Each expense stores details such as its title, amount, category, date, and optional description.

The project follows a modular architecture, separating API routes, database configuration, data models, validation schemas, and CRUD operations.

## Features

- Create new expense records.
- Retrieve all expenses.
- Retrieve individual expenses by ID.
- Update existing expense records.
- Delete expense records.
- Input validation using Pydantic.
- Persistent storage using SQLite.
- Interactive API documentation with Swagger UI.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API framework |
| SQLAlchemy | Database ORM |
| SQLite | Database |
| Pydantic | Data validation |
| Uvicorn | ASGI server |
| Pytest | Testing framework |

## Project Structure

\`\`\`text
smart-expense-tracker/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── crud.py
├── requirements.txt
├── README.md
└── .gitignore
\`\`\`

## Getting Started

### 1. Clone the repository

\`\`\`bash
git clone https://github.com/Hardikpateriya2025/smart-expense-tracker.git
cd smart-expense-tracker
\`\`\`

### 2. Create a virtual environment

\`\`\`bash
python3 -m venv venv
\`\`\`

### 3. Activate the environment

**macOS / Linux**

\`\`\`bash
source venv/bin/activate
\`\`\`

**Windows**

\`\`\`bash
venv\\Scripts\\activate
\`\`\`

### 4. Install dependencies

\`\`\`bash
python -m pip install -r requirements.txt
\`\`\`

### 5. Run the application

\`\`\`bash
python -m uvicorn app.main:app --reload
\`\`\`

The API will run at:

http://127.0.0.1:8000

## API Documentation

FastAPI automatically generates interactive API documentation.

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Welcome message |
| GET | /health | Health check |
| POST | /expenses/ | Create an expense |
| GET | /expenses/ | Retrieve all expenses |
| GET | /expenses/{id} | Retrieve an expense by ID |
| PUT | /expenses/{id} | Update an expense |
| DELETE | /expenses/{id} | Delete an expense |

## Example Request

### Create an Expense

**POST /expenses/**

\`\`\`json
{
  "title": "Lunch",
  "amount": 150.50,
  "category": "Food",
  "date": "2026-12-27",
  "description": "Lunch at a restaurant"
}
\`\`\`

## Database

The application uses SQLite with SQLAlchemy as its ORM.

The database file is created locally when the application initializes its database tables. Database files are excluded from version control.

## Future Improvements

- Monthly expense summaries and analytics
- Category and date-based filtering
- User authentication
- Budget management
- Frontend dashboard

## Author

**Hardik Pateriya**

GitHub: [@Hardikpateriya2025](https://github.com/Hardikpateriya2025)

---

Built with Python, FastAPI, and SQLite.
