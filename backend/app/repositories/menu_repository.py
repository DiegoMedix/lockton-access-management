from typing import List, Optional
from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from app.models.menu import Menu
from app.models.user_menu import UserMenu


class MenuRepository:
    """Acceso a datos para menús y asignaciones usuario-menú."""

    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, menu_id: int) -> Optional[Menu]:
        return self.db.scalar(select(Menu).where(Menu.id == menu_id))

    def get_by_route(self, route: str) -> Optional[Menu]:
        return self.db.scalar(select(Menu).where(Menu.route == route))

    def list_all(self) -> List[Menu]:
        return list(self.db.scalars(select(Menu).order_by(Menu.id.asc())).all())

    def list_by_user_id(self, user_id: int, active_only: bool = True) -> List[Menu]:
        stmt = (
            select(Menu)
            .join(UserMenu, UserMenu.menu_id == Menu.id)
            .where(UserMenu.user_id == user_id)
            .order_by(Menu.id.asc())
        )
        if active_only:
            stmt = stmt.where(Menu.is_active == True)  # noqa: E712
        return list(self.db.scalars(stmt).all())

    def get_assignment(self, user_id: int, menu_id: int) -> Optional[UserMenu]:
        stmt = select(UserMenu).where(UserMenu.user_id == user_id, UserMenu.menu_id == menu_id)
        return self.db.scalar(stmt)

    def create_menu(self, menu: Menu) -> Menu:
        self.db.add(menu)
        self.db.commit()
        self.db.refresh(menu)
        return menu

    def update_menu(self, menu: Menu) -> Menu:
        self.db.commit()
        self.db.refresh(menu)
        return menu

    def replace_user_menus(self, user_id: int, menu_ids: List[int], assigned_by: Optional[int]) -> List[Menu]:
        self.db.execute(delete(UserMenu).where(UserMenu.user_id == user_id))
        for menu_id in menu_ids:
            self.db.add(UserMenu(user_id=user_id, menu_id=menu_id, assigned_by=assigned_by))
        self.db.commit()
        return self.list_by_user_id(user_id, active_only=False)

    def remove_user_menu(self, user_id: int, menu_id: int) -> bool:
        result = self.db.execute(
            delete(UserMenu).where(UserMenu.user_id == user_id, UserMenu.menu_id == menu_id)
        )
        self.db.commit()
        return (result.rowcount or 0) > 0
