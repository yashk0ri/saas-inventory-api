from typing import Generator
from fastapi import Header, Depends
from sqlalchemy.orm import Session

from app.db.session import SessionLocal


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_company_id(x_company_id: int = Header(...)):
    return x_company_id
