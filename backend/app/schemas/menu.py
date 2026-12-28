from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, ConfigDict, Field


class MenuCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    description: Optional[str] = Field(default=None, max_length=255)
    route: str = Field(..., min_length=2, max_length=150, pattern=r"^/[a-zA-Z0-9/_-]+$")
    icon: str = Field(default="LayoutDashboard", min_length=2, max_length=80)
    is_active: bool = True


class MenuUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=2, max_length=100)
    description: Optional[str] = Field(default=None, max_length=255)
    route: Optional[str] = Field(default=None, min_length=2, max_length=150, pattern=r"^/[a-zA-Z0-9/_-]+$")
    icon: Optional[str] = Field(default=None, min_length=2, max_length=80)
    is_active: Optional[bool] = None


class MenuOut(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    route: str
    icon: str
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class UserMenusUpdate(BaseModel):
    menu_ids: List[int] = Field(default_factory=list)
