from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.services.inventory_service import get_inventory as get_inventory_service
from app.schemas.inventory import InventoryOut

router = APIRouter(prefix="/inventory", tags=["Inventory"])

@router.get("/{product_id}", response_model=InventoryOut)
def read_inventory(
    product_id: int,
    db: Session = Depends(get_db),
):
  return get_inventory_service(db, product_id)
