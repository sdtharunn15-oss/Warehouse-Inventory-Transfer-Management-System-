from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.warehouse import Warehouse
from app.schemas.warehouse import WarehouseCreate, WarehouseUpdate, WarehouseResponse
from app.dependencies import get_current_admin

router = APIRouter(
    prefix="/warehouses",
    tags=["Warehouses"]
)



@router.post("/", response_model=WarehouseResponse)
def create_warehouse(
    warehouse: WarehouseCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_admin)
):

    new_warehouse = Warehouse(
        warehouse_name=warehouse.warehouse_name,
        location=warehouse.location,
        manager_name=warehouse.manager_name,
        is_active=warehouse.is_active
    )

    db.add(new_warehouse)
    db.commit()
    db.refresh(new_warehouse)

    return new_warehouse


@router.get("/", response_model=list[WarehouseResponse])
def get_warehouses(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_admin)
):
    return db.query(Warehouse).all()


@router.get("/{warehouse_id}", response_model=WarehouseResponse)
def get_warehouse(
    warehouse_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_admin)
):
    warehouse = db.query(Warehouse).filter(
        Warehouse.id == warehouse_id
    ).first()

    if warehouse is None:
        raise HTTPException(status_code=404, detail="Warehouse not found")

    return warehouse


@router.put("/{warehouse_id}", response_model=WarehouseResponse)
def update_warehouse(
    warehouse_id: int,
    warehouse: WarehouseUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_admin)
):

    db_warehouse = db.query(Warehouse).filter(
        Warehouse.id == warehouse_id
    ).first()

    if db_warehouse is None:
        raise HTTPException(status_code=404, detail="Warehouse not found")

    db_warehouse.warehouse_name = warehouse.warehouse_name
    db_warehouse.location = warehouse.location
    db_warehouse.manager_name = warehouse.manager_name
    db_warehouse.is_active = warehouse.is_active

    db.commit()
    db.refresh(db_warehouse)

    return db_warehouse



@router.delete("/{warehouse_id}")
def delete_warehouse(
    warehouse_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_admin)
):

    warehouse = db.query(Warehouse).filter(
        Warehouse.id == warehouse_id
    ).first()

    if warehouse is None:
        raise HTTPException(status_code=404, detail="Warehouse not found")

    db.delete(warehouse)
    db.commit()

    return {"message": "Warehouse deleted successfully"}

    