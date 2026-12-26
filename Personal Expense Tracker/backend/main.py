"""Expense Tracker REST API. Money is stored as integer paise."""
import logging
import os
import sqlite3
from contextlib import asynccontextmanager, contextmanager
from datetime import date
from decimal import Decimal
from pathlib import Path

from fastapi.staticfiles import StaticFiles
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field, field_validator

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
DB_PATH = Path(os.environ.get("EXPENSE_DB", Path(__file__).with_name("expenses.db")))


@contextmanager
def database():
    conn = sqlite3.connect(DB_PATH, timeout=10)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


@asynccontextmanager
async def lifespan(app):
    with database() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                amount_paise INTEGER NOT NULL CHECK(amount_paise > 0),
                category TEXT NOT NULL,
                date TEXT NOT NULL
            )
        """)
    yield


app = FastAPI(title="Expense Tracker API", lifespan=lifespan)


class Expense(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    title: str = Field(min_length=1, max_length=100)
    amount: Decimal = Field(gt=0, le=100000000, max_digits=10, decimal_places=2)
    category: str = Field(min_length=1, max_length=40)
    date: date

    @field_validator("category")
    @classmethod
    def normalize_category(cls, value):
        return value.title()


def serialize(row):
    return {
        "id": row["id"],
        "title": row["title"],
        "amount": format(Decimal(row["amount_paise"]) / 100, ".2f"),
        "category": row["category"],
        "date": row["date"],
    }


def values(expense):
    return (expense.title, int(expense.amount * 100),
            expense.category, expense.date.isoformat())


@app.exception_handler(sqlite3.Error)
async def database_error(request: Request, error: sqlite3.Error):
    logger.error("Database operation failed", exc_info=(type(error), error, error.__traceback__))
    return JSONResponse(status_code=500, content={"detail": "Database operation failed. See the backend terminal for details."})


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.get("/api/expenses")
def list_expenses():
    with database() as conn:
        rows = conn.execute("SELECT * FROM transactions ORDER BY date DESC, id DESC").fetchall()
        return [serialize(row) for row in rows]


@app.post("/api/expenses", status_code=201)
def add_expense(expense: Expense):
    with database() as conn:
        cursor = conn.execute(
            "INSERT INTO transactions(title, amount_paise, category, date) VALUES (?, ?, ?, ?)",
            values(expense)
        )
        return serialize(conn.execute("SELECT * FROM transactions WHERE id=?", (cursor.lastrowid,)).fetchone())


@app.put("/api/expenses/{expense_id}")
def update_expense(expense_id: int, expense: Expense):
    with database() as conn:
        cursor = conn.execute(
            "UPDATE transactions SET title=?, amount_paise=?, category=?, date=? WHERE id=?",
            (*values(expense), expense_id)
        )
        if not cursor.rowcount:
            raise HTTPException(404, "Expense not found.")
        return serialize(conn.execute("SELECT * FROM transactions WHERE id=?", (expense_id,)).fetchone())


@app.delete("/api/expenses/{expense_id}", status_code=204)
def delete_expense(expense_id: int):
    with database() as conn:
        cursor = conn.execute("DELETE FROM transactions WHERE id=?", (expense_id,))
        if not cursor.rowcount:
            raise HTTPException(404, "Expense not found.")


frontend_path = Path(__file__).resolve().parent.parent / "frontend" / "dist"

if frontend_path.exists():
    app.mount(
        "/",
        StaticFiles(directory=frontend_path, html=True),
        name="frontend"
    )