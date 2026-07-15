from pydantic import BaseModel


class WarehouseCreate(BaseModel):
    warehouse_name: str
    location: str
    manager_name: str
    is_active: bool = True


class WarehouseUpdate(BaseModel):
    warehouse_name: str
    location: str
    manager_name: str
    is_active: bool


class WarehouseResponse(BaseModel):
    id: int
    warehouse_name: str
    location: str
    manager_name: str
    is_active: bool

    class Config:
        from_attributes = True