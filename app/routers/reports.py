from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.database import get_db
from app.dependencies import get_current_manager
from app.models.product import Product
from app.models.transfer import Transfer
from app.models.warehouse import Warehouse

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


@router.get("/inventory")
def warehouse_inventory(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_manager)
):

    warehouses = db.query(Warehouse).all()

    result = []

    for warehouse in warehouses:

        products = db.query(Product).filter(
            Product.warehouse_id == warehouse.id
        ).all()

        result.append({
            "warehouse_id": warehouse.id,
            "warehouse_name": warehouse.warehouse_name,
            "location": warehouse.location,
            "products": products
        })

    return result



@router.get("/products")
def search_products(

    sku: str = None,
    name: str = None,

    db: Session = Depends(get_db),
    current_user=Depends(get_current_manager)

):

    query = db.query(Product)

    if sku:
        query = query.filter(Product.sku.contains(sku))

    if name:
        query = query.filter(Product.product_name.contains(name))

    return query.all()


@router.get("/transfers")
def transfer_report(

    status: str = None,

    db: Session = Depends(get_db),
    current_user=Depends(get_current_manager)

):

    query = db.query(Transfer)

    if status:
        query = query.filter(Transfer.status == status)

    return query.all()


@router.get("/products/page")
def product_pagination(

    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1),

    db: Session = Depends(get_db),
    current_user=Depends(get_current_manager)

):

    skip = (page - 1) * limit

    return db.query(Product).offset(skip).limit(limit).all()

