from pydantic import BaseModel, Field
from datetime import datetime


class TransferCreate(BaseModel):
    from_warehouse: int
    to_warehouse: int
    product_id: int
    quantity: int = Field(..., gt=0)


class TransferUpdate(BaseModel):
    status: str


class TransferResponse(BaseModel):
    id: int
    from_warehouse: int
    to_warehouse: int
    product_id: int
    quantity: int
    transfer_date: datetime
    status: str

    class Config:
        from_attributes = True