from sqlalchemy import Boolean, Column, Integer, String

from app.database import Base


class Warehouse(Base):
    __tablename__ = "warehouses"

    id = Column(Integer, primary_key=True, index=True)
    warehouse_name = Column(String, nullable=False)
    location = Column(String, nullable=False)
    manager_name = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)