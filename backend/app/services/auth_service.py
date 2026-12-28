from typing import Optional
from fastapi import status
from sqlalchemy.orm import Session

from app.core.exceptions import AppException
from app.core.security import create_access_token, verify_password
from app.repositories.audit_repository import AuditRepository
from app.repositories.menu_repository import MenuRepository
from app.repositories.user_repository import UserRepository
from app.schemas.auth import LoginResponse, MeResponse
from app.schemas.menu import MenuOut
from app.schemas.user import UserOut


class AuthService:
    """Lógica de negocio para autenticación y perfil actual."""

    def __init__(self, db: Session):
        self.user_repo = UserRepository(db)
        self.menu_repo = MenuRepository(db)
        self.audit_repo = AuditRepository(db)

    def login(self, identifier: str, password: str, ip_address: Optional[str] = None) -> LoginResponse:
        user = self.user_repo.get_by_identifier(identifier.strip())
        if not user or not verify_password(password, user.password_hash):
            raise AppException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Credenciales inválidas.",
            )
        if not user.is_active:
            raise AppException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="El usuario se encuentra inactivo.",
            )

        token = create_access_token({"sub": str(user.id), "role": user.role.name})
        menus = self.menu_repo.list_by_user_id(user.id, active_only=True)

        self.audit_repo.create(
            user_id=user.id,
            action="LOGIN",
            entity="auth",
            entity_id=user.id,
            description=f"Inicio de sesión exitoso de {user.username}",
            ip_address=ip_address,
        )

        return LoginResponse(
            access_token=token,
            user=UserOut.model_validate(user),
            menus=[MenuOut.model_validate(m) for m in menus],
        )

    def get_me(self, user_id: int) -> MeResponse:
        user = self.user_repo.get_by_id(user_id)
        if not user:
            raise AppException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado.")
        menus = self.menu_repo.list_by_user_id(user.id, active_only=True)
        return MeResponse(
            user=UserOut.model_validate(user),
            menus=[MenuOut.model_validate(m) for m in menus],
        )
