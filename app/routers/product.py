from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from SS14.BTTH1.app.database import get_db
from SS14.BTTH1.app.schemas import product as schemas
from SS14.BTTH1.app.services import product as services

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)

@router.get("/", response_model=list[schemas.ProductResponse])
def read_products(db: Session = Depends(get_db)):
    return services.get_all_products(db)

@router.get("/{product_id}", response_model=schemas.ProductResponse)
def read_product(product_id: int, db: Session = Depends(get_db)):
    product = services.get_product_by_id(db, product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Sản phẩm không tồn tại")
    return product

@router.post("/", response_model=schemas.ProductResponse)
def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    return services.create_product(db, product)

@router.put("/{product_id}", response_model=schemas.ProductResponse)
def update_product(product_id: int, product: schemas.ProductCreate, db: Session = Depends(get_db)):
    updated_product = services.update_product(db, product_id, product)
    if updated_product is None:
        raise HTTPException(status_code=404, detail="Sản phẩm không tồn tại")
    return updated_product

@router.delete("/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    deleted_product = services.delete_product(db, product_id)
    if deleted_product is None:
        raise HTTPException(status_code=404, detail="Sản phẩm không tồn tại")
    return {"message": "Đã xóa sản phẩm thành công"}