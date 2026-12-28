from typing import List, Optional
from sqlalchemy import or_, select
from sqlalchemy.orm import Session, joinedload

from app.models.role import Role
from app.models.user import User


class UserRepository:
    """Acceso a datos para usuarios y roles."""

    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, user_id: int) -> Optional[User]:
        stmt = select(User).options(joinedload(User.role)).where(User.id == user_id)
        return self.db.scalar(stmt)

    def get_by_username(self, username: str) -> Optional[User]:
        stmt = select(User).options(joinedload(User.role)).where(User.username == username)
        return self.db.scalar(stmt)

    def get_by_email(self, email: str) -> Optional[User]:
        stmt = select(User).options(joinedload(User.role)).where(User.email == email)
        return self.db.scalar(stmt)

    def get_by_identifier(self, identifier: str) -> Optional[User]:
        stmt = (
            select(User)
            .options(joinedload(User.role))
            .where(or_(User.username == identifier, User.email == identifier))
        )
        return self.db.scalar(stmt)

    def list_all(self, skip: int = 0, limit: int = 100) -> List[User]:
        stmt = select(User).options(joinedload(User.role)).order_by(User.id.asc()).offset(skip).limit(limit)
        return list(self.db.scalars(stmt).all())

    def get_role_by_name(self, name: str) -> Optional[Role]:
        stmt = select(Role).where(Role.name == name)
        return self.db.scalar(stmt)

    def create(self, user: User) -> User:
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return self.get_by_id(user.id)  # type: ignore

    def update(self, user: User) -> User:
        self.db.commit()
        self.db.refresh(user)
        return self.get_by_id(user.id)  # type: ignore
