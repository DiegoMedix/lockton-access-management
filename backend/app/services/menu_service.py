from typing import List, Optional
from fastapi import status
from sqlalchemy.orm import Session

from app.core.exceptions import AppException
from app.models.menu import Menu
from app.repositories.audit_repository import AuditRepository
from app.repositories.menu_repository import MenuRepository
from app.repositories.user_repository import UserRepository
from app.schemas.menu import MenuCreate, MenuUpdate


class MenuService:
    """Lógica de negocio para catálogo de menús y asignaciones a usuarios."""

    def __init__(self, db: Session):
        self.menu_repo = MenuRepository(db)
        self.user_repo = UserRepository(db)
        self.audit_repo = AuditRepository(db)

    def list_menus(self) -> List[Menu]:
        return self.menu_repo.list_all()

    def create_menu(self, payload: MenuCreate, actor_id: Optional[int], ip_address: Optional[str] = None) -> Menu:
        if self.menu_repo.get_by_route(payload.route):
            raise AppException(status_code=status.HTTP_409_CONFLICT, detail="Ya existe un menú con esa ruta.")

        menu = Menu(
            name=payload.name.strip(),
            description=payload.description.strip() if payload.description else None,
            route=payload.route.strip(),
            icon=payload.icon.strip(),
            is_active=payload.is_active,
        )
        created = self.menu_repo.create_menu(menu)
        self.audit_repo.create(
            user_id=actor_id,
            action="CREATE_MENU",
            entity="menus",
            entity_id=created.id,
            description=f"Menú creado: {created.name} ({created.route})",
            ip_address=ip_address,
        )
        return created

    def update_menu(
        self, menu_id: int, payload: MenuUpdate, actor_id: Optional[int], ip_address: Optional[str] = None
    ) -> Menu:
        menu = self.menu_repo.get_by_id(menu_id)
        if not menu:
            raise AppException(status_code=status.HTTP_404_NOT_FOUND, detail="Menú no encontrado.")

        if payload.route and payload.route != menu.route:
            if self.menu_repo.get_by_route(payload.route):
                raise AppException(status_code=status.HTTP_409_CONFLICT, detail="Ya existe un menú con esa ruta.")
            menu.route = payload.route.strip()

        if payload.name is not None:
            menu.name = payload.name.strip()
        if payload.description is not None:
            menu.description = payload.description.strip()
        if payload.icon is not None:
            menu.icon = payload.icon.strip()
        if payload.is_active is not None:
            menu.is_active = payload.is_active

        updated = self.menu_repo.update_menu(menu)
        self.audit_repo.create(
            user_id=actor_id,
            action="UPDATE_MENU",
            entity="menus",
            entity_id=updated.id,
            description=f"Menú actualizado: {updated.name}",
            ip_address=ip_address,
        )
        return updated

    def get_user_menus(self, user_id: int) -> List[Menu]:
        user = self.user_repo.get_by_id(user_id)
        if not user:
            raise AppException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado.")
        return self.menu_repo.list_by_user_id(user_id, active_only=False)

    def assign_user_menus(
        self, user_id: int, menu_ids: List[int], actor_id: Optional[int], ip_address: Optional[str] = None
    ) -> List[Menu]:
        user = self.user_repo.get_by_id(user_id)
        if not user:
            raise AppException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado.")

        # Evitar duplicados manteniendo orden
        unique_ids = list(dict.fromkeys(menu_ids))
        for mid in unique_ids:
            if not self.menu_repo.get_by_id(mid):
                raise AppException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Menú {mid} no encontrado.")

        assigned = self.menu_repo.replace_user_menus(user_id=user_id, menu_ids=unique_ids, assigned_by=actor_id)
        self.audit_repo.create(
            user_id=actor_id,
            action="ASSIGN_MENUS",
            entity="user_menus",
            entity_id=user_id,
            description=f"Menús actualizados para {user.username}: IDs {unique_ids}",
            ip_address=ip_address,
        )
        return assigned

    def remove_user_menu(
        self, user_id: int, menu_id: int, actor_id: Optional[int], ip_address: Optional[str] = None
    ) -> None:
        user = self.user_repo.get_by_id(user_id)
        if not user:
            raise AppException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado.")

        removed = self.menu_repo.remove_user_menu(user_id, menu_id)
        if not removed:
            raise AppException(status_code=status.HTTP_404_NOT_FOUND, detail="Asignación de menú no encontrada.")

        self.audit_repo.create(
            user_id=actor_id,
            action="REMOVE_USER_MENU",
            entity="user_menus",
            entity_id=user_id,
            description=f"Menú {menu_id} retirado del usuario {user.username}",
            ip_address=ip_address,
        )
