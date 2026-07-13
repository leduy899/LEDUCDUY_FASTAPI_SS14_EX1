from fastapi import FastAPI
from SS14.BTTH1.app.database import engine
from SS14.BTTH1.app.models import product as models
from SS14.BTTH1.app.routers import product as product_router

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Product Management API")

app.include_router(product_router.router)

@app.get("/")
def root():
    return {"message": "Chào mừng đến với API Quản lý Sản phẩm!"}