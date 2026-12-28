from datetime import datetime, timezone
from typing import List, Optional

from sqlalchemy import Boolean, DateTime, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


class Menu(Base):
    """Opción de menú / funcionalidad del sistema."""

    __tablename__ = "menus"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    route: Mapped[str] = mapped_column(String(150), unique=True, nullable=False, index=True)
    icon: Mapped[str] = mapped_column(String(80), default="LayoutDashboard", nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False
    )

    user_menus: Mapped[List["UserMenu"]] = relationship(
        "UserMenu", back_populates="menu", cascade="all, delete-orphan"
    )
