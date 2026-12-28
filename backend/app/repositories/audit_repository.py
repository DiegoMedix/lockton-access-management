from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.audit_log import AuditLog


class AuditRepository:
    """Acceso a datos para registros de auditoría."""

    def __init__(self, db: Session):
        self.db = db

    def create(
        self,
        action: str,
        entity: str,
        description: str,
        user_id: Optional[int] = None,
        entity_id: Optional[int] = None,
        ip_address: Optional[str] = None,
    ) -> AuditLog:
        log = AuditLog(
            user_id=user_id,
            action=action,
            entity=entity,
            entity_id=entity_id,
            description=description,
            ip_address=ip_address,
        )
        self.db.add(log)
        self.db.commit()
        self.db.refresh(log)
        return log

    def list_all(self, skip: int = 0, limit: int = 100) -> List[AuditLog]:
        stmt = select(AuditLog).order_by(AuditLog.created_at.desc(), AuditLog.id.desc()).offset(skip).limit(limit)
        return list(self.db.scalars(stmt).all())
