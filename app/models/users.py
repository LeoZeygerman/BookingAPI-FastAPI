from datetime import datetime
from sqlalchemy import String
from app.models.base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship


class UsersOrm(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(255), unique=True)
    role: Mapped[str]
    created_at: Mapped[datetime]