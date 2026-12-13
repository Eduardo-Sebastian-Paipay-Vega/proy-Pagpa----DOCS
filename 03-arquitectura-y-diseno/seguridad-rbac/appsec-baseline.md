# Baseline de Ciberseguridad (AppSec & DevSecOps)

- **Fecha de creación:** 2026-12-13
- **Protecciones detectadas:** Por configurar

## 1. Controles Obligatorios Activos
- [ ] OWASP Top 10: prevención XSS, SQLi parametrizada, CSRF, SSRF (bloqueo IPs privadas) e IDOR/BOLA.
- [ ] IAM/Auth: sesiones JWT en cookies `HttpOnly + Secure + SameSite`, contraseñas con `Argon2id` o `bcrypt` (cost ≥12).
- [ ] Autorización Server-Side: RBAC/ABAC y aislamiento `tenant_id` desde sesión en el servidor + RLS en BD.
- [ ] Validación estricta de entradas (`Zod` / `Pydantic` / `class-validator`).
- [ ] CORS restringido a orígenes explícitos + Rate Limiting + Cabeceras HTTP de seguridad.
- [ ] Gestión de secretos: cero credenciales en código y `.env*` excluido en `.gitignore`.
- [ ] Auditoría automática: `autopilot seguridad auditar --strict` + `npm audit` / `pip-audit`.
