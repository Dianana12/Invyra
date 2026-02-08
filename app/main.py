from fastapi import FastAPI
from app.database.config import engine, Base
from app.models import Role, User, Category, Product, Supplier, Stock, StockMovement, ProductImage, SystemConfig
from app.routers import auth_router

app = FastAPI(
    title="Invyra API",
    description="API REST para sistema de stock",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

# Incluir routers
app.include_router(auth_router)

@app.get("/")
def root():
    return {"message": "Invyra API is running"}