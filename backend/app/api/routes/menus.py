from typing import List
from fastapi import APIRouter, Depends, Request, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user, require_admin
from app.database.connection import get_db
from app.models.user import User
from app.schemas.menu import MenuCreate, MenuOut, MenuUpdate
from app.services.menu_service import MenuService

router = APIRouter(prefix="/api/menus", tags=["Menús"])


@router.get("", response_model=List[MenuOut], summary="Consultar catálogo de menús")
def list_menus(
    _: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> List[MenuOut]:
    menus = MenuService(db).list_menus()
    return [MenuOut.model_validate(m) for m in menus]


@router.post("", response_model=MenuOut, status_code=status.HTTP_201_CREATED, summary="Crear menú")
def create_menu(
    payload: MenuCreate,
    request: Request,
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db),
) -> MenuOut:
    ip_address = request.client.host if request.client else None
    created = MenuService(db).create_menu(payload, actor_id=admin_user.id, ip_address=ip_address)
    return MenuOut.model_validate(created)


@router.put("/{menu_id}", response_model=MenuOut, summary="Actualizar menú")
def update_menu(
    menu_id: int,
    payload: MenuUpdate,
    request: Request,
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db),
) -> MenuOut:
    ip_address = request.client.host if request.client else None
    updated = MenuService(db).update_menu(menu_id, payload, actor_id=admin_user.id, ip_address=ip_address)
    return MenuOut.model_validate(updated)
