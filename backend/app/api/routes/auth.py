from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user
from app.core.rate_limiter import enforce_login_rate_limit
from app.database.connection import get_db
from app.models.user import User
from app.schemas.auth import LoginRequest, LoginResponse, MeResponse
from app.services.auth_service import AuthService

router = APIRouter(prefix="/api/auth", tags=["Autenticación"])


@router.post(
    "/login",
    response_model=LoginResponse,
    summary="Iniciar sesión",
    description="Autentica al usuario mediante username o email y contraseña. Aplica límite de intentos por IP.",
    responses={
        200: {"description": "Inicio de sesión exitoso; retorna JWT, usuario y menús autorizados."},
        401: {"description": "Credenciales inválidas."},
        403: {"description": "Usuario inactivo."},
        422: {"description": "Error de validación en los datos enviados."},
        429: {"description": "Límite de intentos excedido. Incluye cabecera Retry-After."},
        500: {"description": "Error interno del servidor."},
    },
    dependencies=[Depends(enforce_login_rate_limit)],
)
def login(payload: LoginRequest, request: Request, db: Session = Depends(get_db)) -> LoginResponse:
    ip_address = request.client.host if request.client else None
    return AuthService(db).login(payload.identifier, payload.password, ip_address=ip_address)


@router.get(
    "/me",
    response_model=MeResponse,
    summary="Obtener usuario autenticado y menús",
    description="Retorna el perfil del usuario autenticado y sus menús activos asignados. Requiere JWT válido.",
    responses={
        200: {"description": "Datos del usuario autenticado y permisos actuales."},
        401: {"description": "No autenticado o token inválido/expirado."},
        403: {"description": "Usuario inactivo."},
        404: {"description": "Usuario no encontrado."},
        500: {"description": "Error interno del servidor."},
    },
)
def me(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> MeResponse:
    return AuthService(db).get_me(current_user.id)
