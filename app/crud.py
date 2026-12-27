from sqlalchemy.orm import Session
from app import models, schemas


def create_expense(db: Session, expense: schemas.ExpenseCreate):
    db_expense = models.Expense(**expense.model_dump())
    db.add(db_expense)
    db.commit()
    db.refresh(db_expense)
    return db_expense


def get_expenses(db: Session):
    return (
        db.query(models.Expense)
        .order_by(models.Expense.date.desc())
        .all()
    )


def get_expense(db: Session, expense_id: int):
    return (
        db.query(models.Expense)
        .filter(models.Expense.id == expense_id)
        .first()
    )


def update_expense(db: Session, expense_id: int, expense: schemas.ExpenseUpdate):
    db_expense = get_expense(db, expense_id)

    if db_expense is None:
        return None

    updates = expense.model_dump(exclude_unset=True)

    for key, value in updates.items():
        setattr(db_expense, key, value)

    db.commit()
    db.refresh(db_expense)
    return db_expense


def delete_expense(db: Session, expense_id: int):
    db_expense = get_expense(db, expense_id)

    if db_expense is None:
        return None

    db.delete(db_expense)
    db.commit()
    return db_expense
