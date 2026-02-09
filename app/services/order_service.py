from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException
from app.db.models.order import Order


def create_order(db: Session, user_id: int, company_id: int):
    order = Order(
        user_id=user_id,
        company_id=company_id,
        status="pending"
    )
    db.add(order)
    db.commit()
    db.refresh(order)
    return order


def create_order_with_inventory(
    db,
    user_id: int,
    company_id: int,
    product_id: int,
    quantity: int
):
    try:
        deduct_inventory(db, product_id, quantity)

        order = Order(
            user_id=user_id,
            company_id=company_id,
            status="completed"
        )

        db.add(order)
        db.commit()
        db.refresh(order)
        return order

    except Exception:
        db.rollback()
        raise

