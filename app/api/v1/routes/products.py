from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_company_id
from app.schemas.product import ProductCreate, ProductOut
from app.services.product_service import create_product, list_products
from app.utils.pagination import get_pagination_params

router = APIRouter(prefix="/products", tags=["Products"])


@router.post("/", response_model=ProductOut)
def create(
    product_in: ProductCreate,
    db: Session = Depends(get_db),
    company_id: int = Depends(get_company_id)
):
    return create_product(
        db=db,
        product_in=product_in,
        company_id=company_id
    )


@router.get("/", response_model=list[ProductOut])
def list_(
    pagination=Depends(get_pagination_params),
    db: Session = Depends(get_db),
    company_id: int = Depends(get_company_id)
):
    offset, limit = pagination
    return list_products(db, company_id, offset, limit)
