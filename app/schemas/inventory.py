from pydantic import BaseModel


class InventoryOut(BaseModel):
    id: int
    product_id: int
    quantity: int

    class Config:
        from_attributes = True  