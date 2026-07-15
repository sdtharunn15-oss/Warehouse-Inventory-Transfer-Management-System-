from pydantic import BaseModel, Field


class ProductCreate(BaseModel):
    product_name: str
    sku: str
    stock_quantity: int = Field(..., gt=0)
    unit_price: float = Field(..., gt=0)
    warehouse_id: int


class ProductUpdate(BaseModel):
    product_name: str
    stock_quantity: int = Field(..., gt=0)
    unit_price: float = Field(..., gt=0)


class ProductResponse(BaseModel):
    id: int
    product_name: str
    sku: str
    stock_quantity: int
    unit_price: float
    warehouse_id: int

    class Config:
        from_attributes = True