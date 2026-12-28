from typing import List
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.api.dependencies import require_admin
from app.database.connection import get_db
from app.models.user import User
from app.repositories.audit_repository import AuditRepository
from app.schemas.audit import AuditLogOut

router = APIRouter(prefix="/api/audit", tags=["Auditoría"])


@router.get(
    "",
    response_model=List[AuditLogOut],
    summary="Consultar registros de auditoría (Solo ADMIN)",
    description="Lista los eventos de auditoría ordenados del más reciente al más antiguo. Requiere rol ADMIN.",
    responses={
        200: {"description": "Listado de registros de auditoría."},
        401: {"description": "No autenticado."},
        403: {"description": "Acceso denegado. Se requiere rol ADMIN."},
        422: {"description": "Parámetros de paginación inválidos."},
        500: {"description": "Error interno del servidor."},
    },
)
def list_audit_logs(
    skip: int = Query(default=0, ge=0, description="Registros a omitir"),
    limit: int = Query(default=100, ge=1, le=500, description="Límite máximo de registros"),
    _: User = Depends(require_admin),
    db: Session = Depends(get_db),
) -> List[AuditLogOut]:
    logs = AuditRepository(db).list_all(skip=skip, limit=limit)
    return [AuditLogOut.model_validate(log) for log in logs]
