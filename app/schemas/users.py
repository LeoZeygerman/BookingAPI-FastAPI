from datetime import datetime
from enum import Enum
from pydantic import BaseModel, Field, EmailStr


class BookingsForUser(BaseModel):
    id: int
    resource_id: int
    start_time: datetime
    end_time: datetime
    status: str


class ReviewsForUser(BaseModel):
    id: int
    resource_id: int
    booking_id: int
    rating: int
    comment: str | None
    created_at: datetime


class UserRole(str, Enum):
    ADMIN = 'admin'
    CLIENT = 'client'


class CreateUser(BaseModel):
    name: str=Field(min_length=2, max_length=100)
    email: EmailStr=Field(max_length=255)
    role: UserRole = UserRole.CLIENT
    admin_code: str | None = None


class ResponseUser(BaseModel):
    id: int
    name: str
    email: str
    role: str
    created_at: datetime
    user_bookings: list[BookingsForUser]
    users_reviews: list[ReviewsForUser]


class UpdateUser(BaseModel):
    name: str | None=Field(min_length=2, max_length=100)
    email: EmailStr | None=Field(max_length=255)