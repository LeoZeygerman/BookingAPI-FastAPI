from datetime import datetime
from sqlalchemy import DateTime, ForeignKey, func
from app.models.base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship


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