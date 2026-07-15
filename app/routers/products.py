from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_manager
from app.models.product import Product
from app.models.warehouse import Warehouse
from app.schemas.product import ProductCreate, ProductUpdate, ProductResponse

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


@router.post("/", response_model=ProductResponse)
def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_manager)
):

    warehouse = db.query(Warehouse).filter(
        Warehouse.id == product.warehouse_id
    ).first()

    if warehouse is None:
        raise HTTPException(
            status_code=404,
            detail="Warehouse not found"
        )

    sku_exists = db.query(Product).filter(
        Product.sku == product.sku
    ).first()

    if sku_exists:
        raise HTTPException(
            status_code=400,
            detail="SKU already exists"
        )

    new_product = Product(
        product_name=product.product_name,
        sku=product.sku,
        stock_quantity=product.stock_quantity,
        unit_price=product.unit_price,
        warehouse_id=product.warehouse_id
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product


@router.get("/", response_model=list[ProductResponse])
def get_products(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_manager)
):

    return db.query(Product).all()


@router.put("/{product_id}", response_model=ProductResponse)
def update_product(
    product_id: int,
    product: ProductUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_manager)
):

    db_product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if db_product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    db_product.product_name = product.product_name
    db_product.stock_quantity = product.stock_quantity
    db_product.unit_price = product.unit_price

    db.commit()
    db.refresh(db_product)

    return db_product


