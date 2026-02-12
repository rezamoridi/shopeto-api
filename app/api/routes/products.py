from typing import Literal

from fastapi import APIRouter, Depends, status, HTTPException, Query, Path

from sqlalchemy import or_
from sqlalchemy.exc import IntegrityError

import cruds

from core.db import Session, get_db

from app.models import Product
import schemas

from loguru import logger


router = APIRouter(
    prefix="/product"
)



@router.get("/read/all", status_code=200)
def get_products(limit: int = 100, offset: int = 0, db: Session = Depends(get_db)):
    return db.query(Product).offset(offset).limit(limit).all()



@router.post("/create", status_code=status.HTTP_201_CREATED)
def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    new_product = Product(
        brand=product.brand,
        category=product.category,
        description=product.description,
        cost_price=product.cost_price,
        sell_price=product.sell_price,
        MSRP=product.MSRP,
        discount_allowed=product.discount_allowed,
        re_order_point=product.re_order_point,
        weight=product.weight,
        qty=product.qty,
        vendor_id=product.vendor_id,
        EAN=product.EAN,
        SKU=product.SKU,
    )
    existing = cruds.find_duplicate_by_sku_or_ean(db, product.SKU, product.EAN)

    logger.info("Attempting to create product with SKU: {sku} and EAN: {ean}", sku=product.SKU, ean=product.EAN)
    if existing:
        if existing.EAN == product.EAN and existing.SKU == product.SKU:
            logger.error(F"Attempted product with duplicate EAN: {product.EAN} and SKU: {product.SKU}")
            raise HTTPException(409, "Both EAN and SKU already exist")
        if existing.EAN == product.EAN:
            logger.error(F"Attempted to create product with duplicate EAN: {product.EAN}")
            raise HTTPException(409, "EAN already exists")
        if existing.SKU == product.SKU:
            logger.error(F"Attempted to create product with duplicate SKU: {product.SKU}")
            raise HTTPException(409, "SKU already exists")

    db.add(new_product)

    try:
        db.commit()
        db.refresh(new_product)
        logger.info("Product created successfully with ID: {id}", id=new_product.id)
    except IntegrityError as e:
        db.rollback()
        logger.error("Failed to create product due to integrity error: {error}", error=str(e), exc_info=True)
        raise HTTPException(status_code=400, detail=e)
    
    return new_product




@router.put("/update/{product_id}")
def update_product(
    product_in: schemas.ProductUpdate,
    product_id: int = Path(..., gt=0),
    db: Session = Depends(get_db),
):
    product = db.query(Product).filter(Product.id == product_id).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    for field, value in product_in.model_dump(exclude_unset=True).items():
        setattr(product, field, value)

    try:
        db.commit()
        db.refresh(product)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail="SKU already exists",
        )

    return product




@router.delete("/delete/{id_type}/{value}", status_code=status.HTTP_200_OK)
def delete_product_by_id_type(
    id_type: Literal['sku', 'ean', 'id'] = Path(...),
    value: int = Path(..., ge=1), 
    db: Session = Depends(get_db)
):
    db_product = cruds.find_product_by_ids(db, id_type, value)
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")

    db.delete(db_product)
    db.commit()
    return {"message": "product deleted successfully"}



@router.get("/read/{id_type}/{value}", status_code=status.HTTP_200_OK)
def get_product_by_id_type(
    id_type: Literal['sku', 'ean', 'id'] = Path(...),
    value: str = Path(..., min_length=1),
    db: Session = Depends(get_db),
):
    """
    Get a product by SKU, EAN, or ID.
    """
    if id_type == "sku":
        product = db.query(Product).filter(Product.SKU == value).first()
    elif id_type == "ean":
        product = db.query(Product).filter(Product.EAN == value).first()
    elif id_type == "id":
        product = db.query(Product).filter(Product.id == int(value)).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    return product