from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import String, LargeBinary, TIMESTAMP, func, INTEGER, ForeignKey, Boolean
from typing import List
from datetime import datetime

class Base(DeclarativeBase):
    pass

class Product(Base):
    __tablename__ = "product"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    brand: Mapped[str] = mapped_column(String(100), nullable=False)
    category: Mapped[str] = mapped_column(String(100), nullable=True)
    description: Mapped[str] = mapped_column(String(100), server_default="None", nullable=False)
    cost_price: Mapped[int] = mapped_column(INTEGER, nullable=True)
    sell_price: Mapped[int] = mapped_column(INTEGER, nullable=True)
    MSRP: Mapped[int] = mapped_column(INTEGER, nullable=True)
    discount_allowed: Mapped[bool] = mapped_column(Boolean)
    re_order_point: Mapped[int] = mapped_column(INTEGER, nullable=False)
    weight: Mapped[int] = mapped_column(INTEGER, default=0, nullable=True)
    qty: Mapped[int] = mapped_column(INTEGER, nullable=False)
    vendor_id: Mapped[int] = mapped_column(INTEGER, nullable=True)
    EAN: Mapped[str] = mapped_column(String, nullable=False, unique=True)
    SKU: Mapped[str] = mapped_column(String, nullable=True, unique=True)
    created_at: Mapped[datetime] = mapped_column(TIMESTAMP, server_default=func.now(), nullable=False)
    modified_at: Mapped[datetime] = mapped_column(TIMESTAMP, server_default=func.now(), nullable=False)

    images: Mapped[List["ProductImage"]] = relationship(
        back_populates="product",
        passive_deletes=True,
    )



class ProductImage(Base):
    __tablename__ = "product_image"

    id: Mapped[int] = mapped_column(primary_key=True)
    image_url: Mapped[str] = mapped_column(String(400), nullable=True)
    created_at: Mapped[datetime] = mapped_column(TIMESTAMP, server_default=func.now(), nullable=False)

    product_id: Mapped[int] = mapped_column(
        ForeignKey("product.id", ondelete="CASCADE"),
        nullable=False,
    )

    product: Mapped["Product"] = relationship(
        back_populates="images"
    )


    def __repr__(self):
        return f"product_image(id= {self.id}, product_id= {self.product_id}, image_url= {self.image_url}, created_at= {self.created_at})"

