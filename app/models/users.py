from datetime import datetime
from sqlalchemy import DateTime, String, func
from app.models.base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.bookings import BookingsOrm
from app.models.reviews import ReviewsOrm


class UsersOrm(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(255), unique=True)
    role: Mapped[str]
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    users_bookings: Mapped[list['BookingsOrm']]=relationship(
        foreign_keys='BookingsOrm.user_id',
        back_populates='user'
    )

    users_reviews: Mapped[list['ReviewsOrm']]=relationship(
        foreign_keys='ReviewsOrm.user_id',
        back_populates='user'
    )