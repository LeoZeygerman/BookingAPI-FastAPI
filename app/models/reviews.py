from datetime import datetime
from sqlalchemy import DateTime, ForeignKey, func
from app.models.base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.bookings import BookingsOrm
from app.models.resources import ResourcesOrm
from app.models.users import UsersOrm


class ReviewsOrm(Base):
    __tablename__ = 'reviews'

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    resource_id: Mapped[int] = mapped_column(ForeignKey('resources.id'))
    booking_id: Mapped[int] = mapped_column(ForeignKey('bookings.id'), unique=True)
    rating: Mapped[int]
    comment: Mapped[str] = mapped_column(nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    user: Mapped['UsersOrm']=relationship(
        foreign_keys='user_id',
        back_populates='users_reviews'
    )

    booking: Mapped['BookingsOrm']=relationship(
        foreign_keys='booking_id',
        back_populates='review'
    )

    resource: Mapped['ResourcesOrm']=relationship(
        foreign_keys='resource_id',
        back_populates='reviews'
    )