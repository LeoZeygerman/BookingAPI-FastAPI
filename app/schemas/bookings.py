from datetime import datetime
from decimal import Decimal
from enum import Enum
from pydantic import BaseModel


class Status(Enum):
    PENDING = 'pending'
    CONFIRMED = 'confirmed'
    CANCELLED = 'cancelled'
    COMPLETED = 'completed'


class CreateBooking(BaseModel):
    user_id: int
    resource_id: int
    start_time: datetime
    end_time: datetime
    status: Status
    total_price: Decimal