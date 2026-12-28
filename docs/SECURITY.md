# Seguridad

- **Política de contraseñas**: Longitud mínima de 8 caracteres (máximo 128) validada por Pydantic en creación y actualización de usuarios, compatible con las cuentas existentes.
- **Hash de contraseñas**: `bcrypt` con salt automático. Nunca se almacenan ni retornan contraseñas en texto plano.
- **Protección contra fuerza bruta**: `POST /api/auth/login` limita a `5` intentos por minuto por IP directa (`LOGIN_RATE_LIMIT_ATTEMPTS`, `LOGIN_RATE_LIMIT_WINDOW_SECONDS`), respondiendo `HTTP 429` con cabecera `Retry-After`. El almacenamiento en memoria aplica por instancia; para despliegues distribuidos se recomienda Redis. No se confía en `X-Forwarded-For` sin proxies confiables configurados.
- **Autenticación**: JWT (`HS256`) con expiración configurable (`ACCESS_TOKEN_EXPIRE_MINUTES`).
- **Autorización en servidor**: Los endpoints administrativos exigen `require_admin`, devolviendo `HTTP 403` si un usuario estándar intenta acceder directamente. Las peticiones sin token válido devuelven `HTTP 401`.
- **Protección de datos**: Los esquemas `UserOut` excluyen `password_hash`.
- **Consultas parametrizadas**: SQLAlchemy 2.x previene inyección SQL.
- **CORS**: Restringido a los orígenes configurados en `CORS_ORIGINS`.
