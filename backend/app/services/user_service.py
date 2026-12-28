from typing import List, Optional
from fastapi import status
from sqlalchemy.orm import Session

from app.core.exceptions import AppException
from app.core.security import hash_password
from app.models.user import User
from app.repositories.audit_repository import AuditRepository
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate, UserUpdate


class UserService:
    """Lógica de negocio para administración de usuarios."""

    def __init__(self, db: Session):
        self.user_repo = UserRepository(db)
        self.audit_repo = AuditRepository(db)

    def list_users(self, skip: int = 0, limit: int = 100) -> List[User]:
        return self.user_repo.list_all(skip=skip, limit=limit)

    def get_user(self, user_id: int) -> User:
        user = self.user_repo.get_by_id(user_id)
        if not user:
            raise AppException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado.")
        return user

    def create_user(self, payload: UserCreate, actor_id: Optional[int], ip_address: Optional[str] = None) -> User:
        if self.user_repo.get_by_username(payload.username):
            raise AppException(status_code=status.HTTP_409_CONFLICT, detail="El nombre de usuario ya está registrado.")
        if self.user_repo.get_by_email(payload.email):
            raise AppException(status_code=status.HTTP_409_CONFLICT, detail="El correo electrónico ya está registrado.")

        role = self.user_repo.get_role_by_name(payload.role_name)
        if not role:
            raise AppException(status_code=status.HTTP_400_BAD_REQUEST, detail="Rol no válido.")

        user = User(
            full_name=payload.full_name.strip(),
            username=payload.username.strip(),
            email=payload.email.lower().strip(),
            password_hash=hash_password(payload.password),
            role_id=role.id,
            is_active=payload.is_active,
        )
        created = self.user_repo.create(user)

        self.audit_repo.create(
            user_id=actor_id,
            action="CREATE_USER",
            entity="users",
            entity_id=created.id,
            description=f"Usuario creado: {created.username} (rol {role.name})",
            ip_address=ip_address,
        )
        return created

    def update_user(
        self, user_id: int, payload: UserUpdate, actor_id: Optional[int], ip_address: Optional[str] = None
    ) -> User:
        user = self.get_user(user_id)

        if payload.username and payload.username != user.username:
            if self.user_repo.get_by_username(payload.username):
                raise AppException(status_code=status.HTTP_409_CONFLICT, detail="El nombre de usuario ya está en uso.")
            user.username = payload.username.strip()

        if payload.email and payload.email.lower() != user.email:
            if self.user_repo.get_by_email(payload.email.lower()):
                raise AppException(status_code=status.HTTP_409_CONFLICT, detail="El correo electrónico ya está en uso.")
            user.email = payload.email.lower().strip()

        if payload.full_name is not None:
            user.full_name = payload.full_name.strip()

        if payload.password:
            user.password_hash = hash_password(payload.password)

        if payload.role_name is not None:
            role = self.user_repo.get_role_by_name(payload.role_name)
            if not role:
                raise AppException(status_code=status.HTTP_400_BAD_REQUEST, detail="Rol no válido.")
            user.role_id = role.id

        updated = self.user_repo.update(user)
        self.audit_repo.create(
            user_id=actor_id,
            action="UPDATE_USER",
            entity="users",
            entity_id=updated.id,
            description=f"Usuario actualizado: {updated.username}",
            ip_address=ip_address,
        )
        return updated

    def set_status(
        self, user_id: int, is_active: bool, actor_id: Optional[int], ip_address: Optional[str] = None
    ) -> User:
        user = self.get_user(user_id)
        user.is_active = is_active
        updated = self.user_repo.update(user)

        state_label = "activado" if is_active else "desactivado"
        self.audit_repo.create(
            user_id=actor_id,
            action="UPDATE_USER_STATUS",
            entity="users",
            entity_id=updated.id,
            description=f"Usuario {updated.username} {state_label}",
            ip_address=ip_address,
        )
        return updated
