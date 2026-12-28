from typing import List
from pydantic import BaseModel, Field

from app.schemas.menu import MenuOut
from app.schemas.user import UserOut


class LoginRequest(BaseModel):
    identifier: str = Field(..., min_length=2, max_length=150, description="Usuario o correo electrónico")
    password: str = Field(..., min_length=4, max_length=128)


class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserOut
    menus: List[MenuOut]


class MeResponse(BaseModel):
    user: UserOut
    menus: List[MenuOut]
