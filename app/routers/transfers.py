from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_manager
from app.models.transfer import Transfer
from app.models.product import Product
from app.models.warehouse import Warehouse
from app.schemas.transfer import TransferCreate, TransferUpdate, TransferResponse

router = APIRouter(
    prefix="/transfers",
    tags=["Stock Transfers"]
)


@router.get("/", response_model=list[TransferResponse])
def get_transfers(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_manager)
):

    return db.query(Transfer).all()


@router.get("/{transfer_id}", response_model=TransferResponse)
def get_transfer(
    transfer_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_manager)
):

    transfer = db.query(Transfer).filter(
        Transfer.id == transfer_id
    ).first()

    if not transfer:
        raise HTTPException(
            status_code=404,
            detail="Transfer not found"
        )

    return transfer


@router.put("/{transfer_id}", response_model=TransferResponse)
def update_transfer(
    transfer_id: int,
    transfer: TransferUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_manager)
):

    db_transfer = db.query(Transfer).filter(
        Transfer.id == transfer_id
    ).first()

    if not db_transfer:
        raise HTTPException(
            status_code=404,
            detail="Transfer not found"
        )

    if transfer.status == "Completed":

        product = db.query(Product).filter(
            Product.id == db_transfer.product_id
        ).first()

        if product.stock_quantity < db_transfer.quantity:
            raise HTTPException(
                status_code=400,
                detail="Insufficient stock"
            )

        product.stock_quantity -= db_transfer.quantity

    db_transfer.status = transfer.status

    db.commit()
    db.refresh(db_transfer)

    return db_transfer


