from fastapi import APIRouter
from app.api.v1.routes.products import router as products_router

router = APIRouter()
router.include_router(products_router)
