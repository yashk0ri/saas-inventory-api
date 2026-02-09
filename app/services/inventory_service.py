from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.db.models.inventory import Inventory


def get_inventory(db: Session, product_id: int):
    return (
        db.query(Inventory)
        .filter(Inventory.product_id == product_id)
        .first()
    )


def create_inventory(db: Session, product_id: int):
    inventory = Inventory(product_id=product_id, quantity=0)
    db.add(inventory)
    db.commit()
    db.refresh(inventory)
    return inventory


def increase_inventory(db: Session, product_id: int, quantity: int):
    if quantity <= 0:
        raise HTTPException(
            status_code=400,
            detail="Quantity must be positive"
        )

    inventory = (
        db.query(Inventory)
        .filter(Inventory.product_id == product_id)
        .with_for_update()
        .first()
    )

    if not inventory:
        raise HTTPException(
            status_code=404,
            detail="Inventory not found"
        )

    inventory.quantity += quantity
    db.commit()
    db.refresh(inventory)

    return inventory


def deduct_inventory(db: Session, product_id: int, quantity: int):
    if quantity <= 0:
        raise HTTPException(
            status_code=400,
            detail="Quantity must be positive"
        )

    inventory = (
        db.query(Inventory)
        .filter(Inventory.product_id == product_id)
        .with_for_update()  # row-level lock
        .first()
    )

    if not inventory:
        raise HTTPException(
            status_code=404,
            detail="Inventory not found"
        )

    if inventory.quantity < quantity:
        raise HTTPException(
            status_code=400,
            detail="Insufficient inventory"
        )

    inventory.quantity -= quantity
    db.commit()
    db.refresh(inventory)

    return inventory
