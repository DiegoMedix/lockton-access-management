from typing import List
from fastapi import APIRouter, Depends, Query, Request, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user, require_admin
from app.database.connection import get_db
from app.models.user import User
from app.schemas.menu import MenuOut, UserMenusUpdate
from app.schemas.user import UserCreate, UserOut, UserStatusUpdate, UserUpdate
from app.services.menu_service import MenuService
from app.services.user_service import UserService

router = APIRouter(prefix="/api/users", tags=["Usuarios"])


@router.get("", response_model=List[UserOut], summary="Listar usuarios")
def list_users(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=500),
    _: User = Depends(require_admin),
    db: Session = Depends(get_db),
) -> List[UserOut]:
    users = UserService(db).list_users(skip=skip, limit=limit)
    return [UserOut.model_validate(u) for u in users]


@router.post("", response_model=UserOut, status_code=status.HTTP_201_CREATED, summary="Crear usuario")
def create_user(
    payload: UserCreate,
    request: Request,
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db),
) -> UserOut:
    ip_address = request.client.host if request.client else None
    created = UserService(db).create_user(payload, actor_id=admin_user.id, ip_address=ip_address)
    return UserOut.model_validate(created)


@router.get("/{user_id}", response_model=UserOut, summary="Consultar usuario por ID")
def get_user(
    user_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> UserOut:
    if current_user.role.name != "ADMIN" and current_user.id != user_id:
        from fastapi import HTTPException

        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Acceso denegado.")
    user = UserService(db).get_user(user_id)
    return UserOut.model_validate(user)


@router.put("/{user_id}", response_model=UserOut, summary="Actualizar usuario")
def update_user(
    user_id: int,
    payload: UserUpdate,
    request: Request,
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db),
) -> UserOut:
    ip_address = request.client.host if request.client else None
    updated = UserService(db).update_user(user_id, payload, actor_id=admin_user.id, ip_address=ip_address)
    return UserOut.model_validate(updated)


@router.patch("/{user_id}/status", response_model=UserOut, summary="Activar o desactivar usuario")
def update_user_status(
    user_id: int,
    payload: UserStatusUpdate,
    request: Request,
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db),
) -> UserOut:
    ip_address = request.client.host if request.client else None
    updated = UserService(db).set_status(user_id, payload.is_active, actor_id=admin_user.id, ip_address=ip_address)
    return UserOut.model_validate(updated)


@router.get("/{user_id}/menus", response_model=List[MenuOut], summary="Consultar menús asignados a un usuario")
def get_user_menus(
    user_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> List[MenuOut]:
    if current_user.role.name != "ADMIN" and current_user.id != user_id:
        from fastapi import HTTPException

        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Acceso denegado.")
    menus = MenuService(db).get_user_menus(user_id)
    return [MenuOut.model_validate(m) for m in menus]


@router.put("/{user_id}/menus", response_model=List[MenuOut], summary="Asignar o actualizar menús de un usuario")
def assign_user_menus(
    user_id: int,
    payload: UserMenusUpdate,
    request: Request,
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db),
) -> List[MenuOut]:
    ip_address = request.client.host if request.client else None
    menus = MenuService(db).assign_user_menus(
        user_id=user_id,
        menu_ids=payload.menu_ids,
        actor_id=admin_user.id,
        ip_address=ip_address,
    )
    return [MenuOut.model_validate(m) for m in menus]


@router.delete(
    "/{user_id}/menus/{menu_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Retirar un menú específico de un usuario",
)
def remove_user_menu(
    user_id: int,
    menu_id: int,
    request: Request,
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db),
) -> None:
    ip_address = request.client.host if request.client else None
    MenuService(db).remove_user_menu(
        user_id=user_id,
        menu_id=menu_id,
        actor_id=admin_user.id,
        ip_address=ip_address,
    )
