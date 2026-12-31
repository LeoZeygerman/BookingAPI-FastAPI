from datetime import datetime
from decimal import Decimal
from sqlalchemy import DateTime, ForeignKey, Numeric, func
from app.models.base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.resources import ResourcesOrm
from app.models.reviews import ReviewsOrm
from app.models.users import UsersOrm


class BookingsOrm(Base):
    __tablename__ = 'bookings'

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    resource_id: Mapped[int] = mapped_column(ForeignKey('resources.id'))
    start_time: Mapped[datetime]
    end_time: Mapped[datetime]
    status: Mapped[str]
    total_price: Mapped[Decimal] = mapped_column(
        Numeric(10, 2)
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    user: Mapped['UsersOrm']=relationship(
        foreign_keys='user_id',
        back_populates='users_bookings'
    )

    resource: Mapped['ResourcesOrm']=relationship(
        foreign_keys='resource_id',
        back_populates='resources_bookings'
    )

    review: Mapped['ReviewsOrm']=relationship(
        foreign_keys='ReviewsOrm.booking_id',
        back_populates='booking'
    )