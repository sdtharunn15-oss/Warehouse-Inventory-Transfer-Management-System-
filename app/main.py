from fastapi import FastAPI
from app.database import Base, engine

from app.models import user, warehouse, product, transfer

from app.routers import auth
from app.routers import warehouses
from app.routers import products
from app.routers import transfers
from app.routers import reports


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Warehouse Inventory Transfer Management System"
)

app.include_router(auth.router)
app.include_router(warehouses.router)
app.include_router(products.router)
app.include_router(transfers.router)
app.include_router(reports.router)
@app.get("/")
def root():
    return {"message": "Warehouse Inventory Transfer Management System"}