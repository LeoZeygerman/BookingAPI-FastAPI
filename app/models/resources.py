from datetime import datetime
from decimal import Decimal
from sqlalchemy import DateTime, Numeric, String, func
from app.models.base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.bookings import BookingsOrm
from app.models.reviews import ReviewsOrm


class ResourcesOrm(Base):
    __tablename__ = 'resources'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    resource_type: Mapped[str]
    capacity: Mapped[int]
    price_per_hour: Mapped[Decimal] = mapped_column(
        Numeric(10, 2)
    )
    is_active: Mapped[bool] = mapped_column(default=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    resources_bookings: Mapped[list['BookingsOrm']]=relationship(
        foreign_keys='BookingsOrm.resource_id',
        back_populates='resource'
    )

    reviews: Mapped[list['ReviewsOrm']]=relationship(
        foreign_keys='ReviewsOrm.resource_id',
        back_populates='resource'
    )