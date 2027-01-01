from enum import Enum
from pydantic import BaseModel, Field, EmailStr


class UserRole(str, Enum):
    ADMIN = 'admin'
    CLIENT = 'client'


class CreateUser(BaseModel):
    name: str=Field(min_length=2, max_length=100)
    email: EmailStr=Field(max_length=255)
    role: UserRole.CLIENT
    admin_code: str | None = None
    