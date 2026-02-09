from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException
from psycopg2.errors import ForeignKeyViolation
from app.services.inventory_service import create_inventory
from app.db.models.product import Product
from app.schemas.product import ProductCreate


def create_product(
    db: Session,
    product_in: ProductCreate,
    company_id: int,
):
    product = Product(
        name=product_in.name,
        price=product_in.price,
        company_id=company_id,
    )

    db.add(product)

    try:
        db.commit()
        db.refresh(product)

        create_inventory(db, product.id)
        return product

    except IntegrityError as e:
        db.rollback()

        # company does not exist
        if isinstance(e.orig, ForeignKeyViolation):
            raise HTTPException(
                status_code=404,
                detail="Company not found"
            )

        # any other integrity issue
        raise HTTPException(
            status_code=400,
            detail="Invalid product data"
        )


def list_products(
    db: Session,
    company_id: int,
    offset: int,
    limit: int,
):
    return (
        db.query(Product)
        .filter(Product.company_id == company_id)
        .offset(offset)
        .limit(limit)
        .all()
    )
