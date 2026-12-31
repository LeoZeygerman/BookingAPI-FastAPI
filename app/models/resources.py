from datetime import datetime
from sqlalchemy import DateTime, Numeric, String, func
from app.models.base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship


class ResourcesOrm(Base):
    __tablename__ = 'resources'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    resource_type: Mapped[str]
    capacity: Mapped[int]
    price_per_hour: Mapped[Numeric]
    is_active: Mapped[bool] = mapped_column(default=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )