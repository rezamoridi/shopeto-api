from core.db import Session
from app.models import Product
from sqlalchemy import or_




def find_duplicate_by_sku_or_ean(db: Session, sku: str, ean: str) -> Product | None:
    return (
        db.query(Product)
        .filter(
            or_(
                Product.SKU == sku,
                Product.EAN == ean,
            )
        )
        .first()
    )


def find_product_by_ids(db: Session, product_id_type: str, product_id_value: str | int) -> Product | None:
    product_id_type = product_id_type.lower()
    if product_id_type == "id":
        return db.query(Product).filter(Product.id == product_id_value).first()
    elif product_id_type == "sku":
        return db.query(Product).filter(Product.SKU == product_id_value).first()
    elif product_id_type == "ean":
        return db.query(Product).filter(Product.EAN == product_id_value).first()
    else:
        return None