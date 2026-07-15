from sqlalchemy import Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from datetime import datetime

from app.database import Base


class Transfer(Base):
    __tablename__ = "transfers"

    id = Column(Integer, primary_key=True, index=True)

    from_warehouse = Column(Integer, ForeignKey("warehouses.id"))
    to_warehouse = Column(Integer, ForeignKey("warehouses.id"))

    product_id = Column(Integer, ForeignKey("products.id"))

    quantity = Column(Integer, nullable=False)

    transfer_date = Column(DateTime, default=datetime.utcnow)

    status = Column(String, default="Pending")

    product = relationship("Product")