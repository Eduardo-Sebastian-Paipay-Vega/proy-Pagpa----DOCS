# Plan Técnico de Implementación — `SDD-2026-052`

## 1. Estrategia Técnica

- **Base de Datos PostgreSQL 16 + D1 (ADR-003 / ADR-004):**
  - Migración `20261127000200_rls_privacidad_docente_indices.sql` con helpers de sesión (`app_tenant_id()`, `app_persona_id()`, `app_active_role()`) compatibles con `app.tenant_id` y `app.current_tenant_id`.
  - Predicados `SECURITY DEFINER` (`SET search_path = public, pg_temp`, propiedad del rol migrador, `GRANT EXECUTE TO sms_app`) para evitar recursión infinita entre políticas RLS y mantener `0` objetos propios en `sms_app`.
  - Políticas `AS RESTRICTIVE` (`p_<table>_privacidad_rol`) combinadas con `AND` sobre `p_<table>_tenant` en `grados_secciones`, `carga_lectiva`, `matriculas`, `asistencias_alumnos`, `evaluaciones`, `calificaciones`, `conclusiones_descriptivas`, `actividades_evaluativas`, `apoderados_estudiantes`, `carnes_escolares`, `documentos_emitidos` y `solicitudes_certificado`.
  - Índices compuestos `IF NOT EXISTS` regenerados a D1 mediante `node d1/scripts/pg-schema-to-d1.mjs`.
- **Backend Dual (Express + Cloudflare Worker):**
  - `AsyncLocalStorage` en `backend/src/config/database.ts` alimentado desde `authenticateJwt` para fijar automáticamente `app.tenant_id`, `app.current_tenant_id`, `app.user_id`, `app.current_persona_id` y `app.current_active_role` en toda transacción `withTenant`.
  - Guardas simétricas `privacy-scope.ts` en Express y Worker para rechazar (`403 ACCESS_DENIED`) intentos horizontales/verticales y filtrar consultas de listado.
  - Endpoints `GET/POST /api/v1/school/sections` y `PATCH /api/v1/school/sections/:id` (más enriquecimiento de `/years/:id/sections`) para crear/editar salones con Tutor y `carga_lectiva`.
- **Frontend (`shadcn/ui`, `lucide-react`, cero PrimeReact):**
  - Extender `SchoolConfigPanel.tsx` con tabla de ocupación real, columna Tutor y Docentes por Área, y diálogo de configuración de enlace docente (`RF-07`).

## 2. Dependencias e Impacto Cruzado

- **Depende de:** `20261022010300_s2_nucleo_estructura_academica.sql`, `20261022010500_s1_rls_y_permisos.sql`, `20261122000300_s1_tenant_rls_tablas_heredadas.sql`, `20261127000100_s1_s2_rbac_y_ficha_apoderado.sql`.
- **Impacta a:** `database/d1/migrations/`, todos los routers autenticados de Express y Worker, caché `TenantCacheService` en `analytics` y `SchoolConfigPanel.tsx`.

## 3. Riesgos y Mitigación

| Riesgo | Probabilidad / Impacto | Mitigación |
|---|---|---|
| Recursión RLS entre `grados_secciones`, `carga_lectiva` y `matriculas` | Media / Alta | Encapsular lookups en funciones `SECURITY DEFINER` con `SET search_path = public, pg_temp` |
| Ruptura de tests históricos que solo fijan `app.tenant_id` | Media / Alta | `fn_rls_es_contexto_institucional()` permite contexto sin `app.current_active_role` (aislado siempre por `tenant_id`) y falla cerrado ante cualquier rol explícito |
| Fuga en `TenantCacheService` entre roles/docentes | Alta / Alta | Incluir `scopeKey` (`inst` vs `doc:<userId>`) en `cacheKey` de `analytics` |

## 4. Plan de Pruebas Previsto

- `node --test database/tests/migraciones.test.mjs database/tests/worker-parity-suite.test.mjs database/tests/d1-tenant-isolation.test.mjs database/tests/pg-to-d1.test.mjs database/tests/privacidad-rls-aislamiento.test.mjs`
- `node packages/contracts/scripts/check-inventory.mjs`
- `cd backend && npm test && npm run build && npm run worker:check`
- `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend`
- `cd frontend && npm run lint && npm run build && npx playwright test`

## 5. Estrategia de Reversión en Git

- **Commit base antes del cambio:** `3170092c` (sobre `dev`, preservando cambios previos del usuario).
- **Reversión no destructiva:** `git restore --source 3170092c -- <ruta_archivo>` para archivos modificados o migración compensatoria `DROP POLICY IF EXISTS` en caso de rollback en BD.
