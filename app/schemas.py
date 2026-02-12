from pydantic import BaseModel

from typing import Optional
from datetime import datetime


class ProductCreate(BaseModel):
    brand: str
    category: Optional[str] = None
    description: str = "None"

    cost_price: Optional[int] = None
    sell_price: Optional[int] = None
    MSRP: Optional[int] = None

    discount_allowed: bool = False
    re_order_point: int
    weight: Optional[int] = 0
    qty: int

    vendor_id: Optional[int] = None
    EAN: str
    SKU: Optional[str] = None



class ProductRead(BaseModel):
    id: int
    brand: str
    category: Optional[str]
    description: str
    cost_price: Optional[int]
    sell_price: Optional[int]
    MSRP: Optional[int]
    discount_allowed: bool
    re_order_point: int
    weight: Optional[int]
    qty: int
    vendor_id: Optional[int]
    EAN: str
    SKU: Optional[str]
    created_at: datetime
    modified_at: datetime

    class Config:
        from_attributes = True


    

class ProductUpdate(BaseModel):
    brand: Optional[str] = None
    category: Optional[str] = None
    description: Optional[str] = None
    cost_price: Optional[int] = None
    sell_price: Optional[int] = None
    MSRP: Optional[int] = None
    discount_allowed: Optional[bool] = None
    re_order_point: Optional[int] = None
    weight: Optional[int] = None
    qty: Optional[int] = None
    vendor_id: Optional[int] = None
    SKU: Optional[str] = None