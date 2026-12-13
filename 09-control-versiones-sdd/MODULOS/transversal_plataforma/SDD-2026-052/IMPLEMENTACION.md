# Registro de Implementación — `SDD-2026-052`

## 1. Archivos Creados y Modificados

- **Base de Datos y Pruebas (`database/`):**
  - `database/migrations/20261127000200_rls_privacidad_docente_indices.sql`: funciones `app_tenant_id()`, `app_active_role()`, `app_persona_id()`, predicados `SECURITY DEFINER` sin recursión, políticas `AS RESTRICTIVE` en 12 tablas y 9 índices compuestos.
  - `database/d1/migrations/{core,audit}/*` y `database/d1/REPORTE_CONVERSION.md`: regenerados con `pg-schema-to-d1.mjs`.
  - `database/tests/privacidad-rls-aislamiento.test.mjs`: suite automatizada de 6 escenarios Zero-Leakage (PostgreSQL RLS `sms_app` + Worker/D1) y benchmark `EXPLAIN (ANALYZE, BUFFERS)`.
- **Backend Express (`backend/src/`):**
  - `config/database.ts` y `middlewares/auth.middleware.ts`: `AsyncLocalStorage` transaccional para propagar `app.tenant_id`, `app.current_tenant_id`, `app.user_id`, `app.current_persona_id` y `app.current_active_role`.
  - `core/privacy-scope.ts`: guardas simétricas por visión (`assertTeacherHasSection`, `assertTeacherCanCourse`, `assertTeacherHasEnrollment`, `assertTeacherHasStudent`, `assertFamilyOrStudentHasStudent`, `assertFamilyOrStudentHasSection`).
  - `routes/{school,academics,curriculum,attendance,grades,analytics,credentials,documents}.routes.ts`: enlace Salón–Maestro (`RF-07`), aislamiento horizontal/vertical, segmentación de `TenantCacheService` por docente y alias `/analytics/students/:studentId/360`.
- **Backend Cloudflare Worker (`backend/src/worker/`):**
  - `core/privacy-scope.ts` y `routes/{school,academics,curriculum,attendance,grades,analytics,credentials,documents}.ts`: paridad exacta con Express sobre `TenantDb` y caché KV.
- **Frontend (`frontend/`):**
  - `modules/squads/squad_1_core/{types/school-audit.types.ts,services/school-audit.service.ts,components/SchoolConfigPanel.tsx}`: UI de enlace Salón–Maestro (`RF-07`) con Tutor y `carga_lectiva`.
  - `modules/squads/squad_3_calificaciones/services/calificaciones.service.ts`: priorización de cursos con carga lectiva activa.
  - `e2e/privacidad-4-visiones.spec.mjs`: prueba E2E Playwright en Chromium.
- **Documentación:**
  - `docs/AUDITORIA_PRIVACIDAD_RLS_PERFORMANCE_2026-11-27.md`.

## 2. Decisiones Técnicas Relevantes

- Uso de políticas `AS RESTRICTIVE` separadas por operación (`SELECT`/`INSERT`/`UPDATE`/`DELETE`) en lugar de `FOR ALL`, evitando bloquear lecturas docentes o familiares por reglas restrictivas de escritura.
- Predicados `SECURITY DEFINER` (`SET search_path = public, pg_temp`, propiedad del rol de migración) para evitar recursión infinita RLS entre `grados_secciones`, `carga_lectiva` y `matriculas`, conservando `0` objetos propiedad de `sms_app`.
- Referencia Git base: `3170092c` en rama `dev` (preservando sin alteración los cambios previos del usuario en `.claude/launch.json` y `KioscoPorteriaView.tsx`).
