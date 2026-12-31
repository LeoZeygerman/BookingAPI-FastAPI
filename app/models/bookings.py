from datetime import datetime
from sqlalchemy import DateTime, ForeignKey, Numeric, func
from app.models.base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship


class BookingsOrm(Base):
    __tablename__ = 'bookings'

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    resource_id: Mapped[int] = mapped_column(ForeignKey('resources.id'))
    start_time: Mapped[datetime]
    end_time: Mapped[datetime]
    status: Mapped[str]
    total_price: Mapped[Numeric]
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )