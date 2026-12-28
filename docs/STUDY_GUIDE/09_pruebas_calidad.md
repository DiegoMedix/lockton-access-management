# Módulo 9 — Pruebas y Control de Calidad

## 1. Suite Pytest (`backend/tests/`)
- `conftest.py`: Usa SQLite en memoria (`StaticPool`), reinicia `login_rate_limiter.reset()` y ejecuta `seed_initial_data(db)` en cada test.
- `test_api.py` (**10/10 pruebas aprobadas**):
  1. `test_login_success_username_and_email`
  2. `test_login_wrong_password` (`401`)
  3. `test_unauthenticated_access_rejected` (`401`)
  4. `test_standard_user_cannot_access_admin_endpoints` (`403`)
  5. `test_admin_create_user_and_reject_duplicates` (`201`, `409`)
  6. `test_inactive_user_rejected_on_login` (`403`)
  7. `test_assign_and_remove_menus_and_prevent_duplicates` (`200`, `204`)
  8. `test_validation_error_returns_422` (`422`)
  9. `test_password_policy_min_8_chars_and_bcrypt_hash` (`422`, `201`, `$2b$`)
  10. `test_login_rate_limiting_and_recovery` (`401`, `429` + `Retry-After`, `200`)

## 2. Validación en SQL Server real y Frontend
- Se ejecutaron pruebas en vivo contra `http://localhost:8000` conectado a `lockton-sqlserver`.
- `npm run build` (`tsc -b && vite build`) verificado sin errores.
- **Limitación de cobertura**: No hay pruebas unitarias de React (Jest/Vitest) ni pruebas E2E automatizadas con Playwright en el repositorio; la validación UI se realizó mediante build de producción y prueba manual/navegador.
