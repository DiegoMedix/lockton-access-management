# Seguridad

- **Hash de contraseñas**: `bcrypt` con salt automático. Nunca se almacenan ni retornan contraseñas en texto plano.
- **Autenticación**: JWT (`HS256`) con expiración configurable (`ACCESS_TOKEN_EXPIRE_MINUTES`).
- **Autorización en servidor**: Los endpoints administrativos exigen `require_admin`, devolviendo `HTTP 403` si un usuario estándar intenta acceder directamente. Las peticiones sin token válido devuelven `HTTP 401`.
- **Protección de datos**: Los esquemas `UserOut` excluyen `password_hash`.
- **Consultas parametrizadas**: SQLAlchemy 2.x previene inyección SQL.
- **CORS**: Restringido a los orígenes configurados en `CORS_ORIGINS`.
