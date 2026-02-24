from fastapi import APIRouter
from app.api.v1.routes.products import router as products_router
from app.api.v1.routes.inventory import router as inventory_router

router = APIRouter()
router.include_router(products_router)
router.include_router(inventory_router)