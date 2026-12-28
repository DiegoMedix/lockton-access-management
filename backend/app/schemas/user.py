from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict, EmailStr, Field


class RoleOut(BaseModel):
    id: int
    name: str
    description: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)


class UserCreate(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=150)
    username: str = Field(..., min_length=3, max_length=80, pattern=r"^[a-zA-Z0-9_.-]+$")
    email: EmailStr
    password: str = Field(..., min_length=8, max_length=128, description="Contraseña de al menos 8 caracteres")
    role_name: str = Field(default="USER", pattern=r"^(ADMIN|USER)$")
    is_active: bool = True


class UserUpdate(BaseModel):
    full_name: Optional[str] = Field(default=None, min_length=2, max_length=150)
    username: Optional[str] = Field(default=None, min_length=3, max_length=80, pattern=r"^[a-zA-Z0-9_.-]+$")
    email: Optional[EmailStr] = None
    password: Optional[str] = Field(default=None, min_length=8, max_length=128, description="Nueva contraseña (mínimo 8 caracteres)")
    role_name: Optional[str] = Field(default=None, pattern=r"^(ADMIN|USER)$")


class UserStatusUpdate(BaseModel):
    is_active: bool


class UserOut(BaseModel):
    id: int
    full_name: str
    username: str
    email: str
    is_active: bool
    role: RoleOut
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
