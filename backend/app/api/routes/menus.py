from typing import List
from fastapi import APIRouter, Depends, Request, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user, require_admin
from app.database.connection import get_db
from app.models.user import User
from app.schemas.menu import MenuCreate, MenuOut, MenuUpdate
from app.services.menu_service import MenuService

router = APIRouter(prefix="/api/menus", tags=["Menús"])


@router.get(
    "",
    response_model=List[MenuOut],
    summary="Consultar catálogo de menús",
    description="Retorna el catálogo completo de menús registrados. Requiere usuario autenticado.",
    responses={
        200: {"description": "Catálogo de menús."},
        401: {"description": "No autenticado."},
        403: {"description": "Usuario inactivo."},
        500: {"description": "Error interno del servidor."},
    },
)
def list_menus(
    _: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> List[MenuOut]:
    menus = MenuService(db).list_menus()
    return [MenuOut.model_validate(m) for m in menus]


@router.post(
    "",
    response_model=MenuOut,
    status_code=status.HTTP_201_CREATED,
    summary="Crear menú",
    description="Crea una nueva opción de menú en el catálogo. Requiere rol ADMIN.",
    responses={
        201: {"description": "Menú creado exitosamente."},
        401: {"description": "No autenticado."},
        403: {"description": "Acceso denegado. Se requiere rol ADMIN."},
        409: {"description": "Ya existe un menú con esa ruta."},
        422: {"description": "Error de validación."},
        500: {"description": "Error interno del servidor."},
    },
)
def create_menu(
    payload: MenuCreate,
    request: Request,
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db),
) -> MenuOut:
    ip_address = request.client.host if request.client else None
    created = MenuService(db).create_menu(payload, actor_id=admin_user.id, ip_address=ip_address)
    return MenuOut.model_validate(created)


@router.put(
    "/{menu_id}",
    response_model=MenuOut,
    summary="Actualizar menú",
    description="Actualiza los datos de un menú existente. Requiere rol ADMIN.",
    responses={
        200: {"description": "Menú actualizado."},
        401: {"description": "No autenticado."},
        403: {"description": "Acceso denegado. Se requiere rol ADMIN."},
        404: {"description": "Menú no encontrado."},
        409: {"description": "Ya existe un menú con esa ruta."},
        422: {"description": "Error de validación."},
        500: {"description": "Error interno del servidor."},
    },
)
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
