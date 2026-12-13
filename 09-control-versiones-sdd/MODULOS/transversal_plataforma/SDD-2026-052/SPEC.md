# Especificación del Cambio — `SDD-2026-052`

> Blindaje de privacidad en capa de datos (PostgreSQL 16 RLS + paridad Cloudflare Worker/D1), enlace explícito Salón–Maestro (`RF-07`), optimización de índices (`EXPLAIN ANALYZE`) y Suite Zero-Leakage de las 4 Visiones. Continúa la secuencia acumulativa de `SDD_VERSIONES/CHANGELOG.md`.

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-052` |
| **Versión objetivo / asociada** | `v1.12.0-security-rls` (`MINOR`) |
| **Módulo real** | `transversal_plataforma` (Squads 1–5 + Base de Datos + Worker D1) |
| **Squad / Responsable** | Transversal / Arquitecto de Seguridad BD, Performance DBA y QA de Privacidad |
| **RF / RNF / CU vinculados** | `RF-04`, `RF-06`, `RF-07`, `RF-15`, `RF-18`, `RF-21`, `RF-36`, `RF-38`, `RF-47`, `RF-56`, `RF-59`, `RF-65`, `RF-67`, `RF-75` |
| **Rama Git de trabajo** | `dev` |
| **Fecha de creación** | `2026-11-27` |
| **Estado** | `Verificado` |
| **Registro urgente posterior** | `No` |

---

## 2. Problema o Necesidad (Por qué se modifica)

La auditoría previa de Fase 0 sobre el esquema PostgreSQL, las rutas Express/Worker y el frontend evidenció 4 brechas críticas de seguridad de datos y rendimiento:
1. **RLS limitado únicamente a `tenant_id`:** Las políticas `p_<table>_tenant` en `20261022010500_s1_rls_y_permisos.sql` y `20261122000300_s1_tenant_rls_tablas_heredadas.sql` solo aíslan instituciones (`tenant_id = app_tenant_id()`), sin contexto transaccional `app.current_persona_id` ni `app.current_active_role`, ni políticas `AS RESTRICTIVE` por visión (`Administración`, `Profesor`, `Apoderado`, `Estudiante`).
2. **Filtración horizontal docente en API:** Endpoints de `academics`, `attendance`, `grades`, `curriculum` y `analytics` (incluyendo caché global en `TenantCacheService`) permiten a un `DOCENTE`, `DOCENTE_CONTRATADO` o `TUTOR_AULA` consultar o mutar secciones, cursos y estudiantes no asignados.
3. **Flujo incompleto de enlace Salón–Maestro (`RF-07`):** `POST /api/v1/school/years/:id/sections` y `SchoolConfigPanel.tsx` no permiten asignar ni editar simultáneamente el **Tutor de Salón** (`grados_secciones.tutor_id`) y los **Docentes por Área Curricular** (`carga_lectiva`).
4. **Falta de índices compuestos específicos y suite automatizada Zero-Leakage:** Se requieren índices compuestos para consultas de planilla, asistencia, documentos, apoderados, carga lectiva y auditoría, verificados con `EXPLAIN (ANALYZE, BUFFERS)` (`< 15 ms`), junto con pruebas automatizadas de penetración/privacidad y E2E Playwright para las 4 visiones.

---

## 3. Objetivo y Alcance (Qué cambiará)

- **Objetivo:** Blindar el aislamiento horizontal y vertical de las 4 visiones directamente en PostgreSQL 16 (políticas `AS RESTRICTIVE` + `SECURITY DEFINER`), replicar exactamente las mismas reglas en Express y Cloudflare Worker/D1, completar la gestión de enlace Salón–Maestro (`RF-07`) en API y UI, optimizar las consultas críticas con índices compuestos y demostrar cero filtración mediante pruebas automatizadas y reporte técnico.
- **Dentro del alcance:**
  - Migración aditiva `database/migrations/20261127000200_rls_privacidad_docente_indices.sql` y regeneración D1 (`pg-schema-to-d1.mjs`).
  - Propagación transaccional de `app.current_tenant_id`, `app.current_persona_id` y `app.current_active_role` en `backend/src/config/database.ts` y `auth.middleware.ts`.
  - Módulo simétrico de guardas `privacy-scope.ts` en Express y Worker + blindaje de rutas (`school`, `academics`, `curriculum`, `attendance`, `grades`, `analytics`, `documents`, `credentials`).
  - Actualización de `SchoolConfigPanel.tsx` para creación/edición de salones con enlace Tutor + Docentes por Área Curricular (`carga_lectiva`).
  - Suite `database/tests/privacidad-rls-aislamiento.test.mjs`, E2E Playwright `frontend/e2e/privacidad-4-visiones.spec.mjs` y reporte `docs/AUDITORIA_PRIVACIDAD_RLS_PERFORMANCE_2026-11-27.md`.
- **Fuera del alcance:**
  - Modificación de los 7 archivos OpenAPI versionados en `packages/contracts/openapi/paths/` que rompan `operation-inventory.json`.
  - Alteración de migraciones SQL históricas ya aplicadas o reversión de cambios previos del usuario en `KioscoPorteriaView.tsx` / `.claude/launch.json`.

---

## 4. Archivos Reales Afectados

| Capa | Ruta real del archivo | Tipo de cambio |
|---|---|---|
| Base de Datos | `database/migrations/20261127000200_rls_privacidad_docente_indices.sql`, `database/d1/migrations/{core,audit}/*` | Crear / Regenerar |
| Pruebas BD | `database/tests/privacidad-rls-aislamiento.test.mjs` | Crear |
| Backend Express | `backend/src/config/database.ts`, `backend/src/middlewares/auth.middleware.ts`, `backend/src/core/privacy-scope.ts`, `backend/src/routes/{school,academics,curriculum,attendance,grades,analytics,documents,credentials}.routes.ts` | Crear / Modificar |
| Backend Worker | `backend/src/worker/core/privacy-scope.ts`, `backend/src/worker/routes/{school,academics,curriculum,attendance,grades,analytics,documents,credentials}.ts` | Crear / Modificar |
| Frontend | `frontend/modules/squads/squad_1_core/{types/school-audit.types.ts,services/school-audit.service.ts,components/SchoolConfigPanel.tsx}`, `frontend/e2e/privacidad-4-visiones.spec.mjs` | Modificar / Crear |
| Documentación | `docs/AUDITORIA_PRIVACIDAD_RLS_PERFORMANCE_2026-11-27.md`, `SDD_VERSIONES/**` | Crear / Actualizar |

---

## 5. Requisitos y Criterios de Aceptación

1. **CA-01 (RF-07):** Desde `/intranet/administracion/anio-escolar` y `/api/v1/school/sections` se pueden crear/editar salones asignando Tutor de Salón y Docentes por Área Curricular (`carga_lectiva`) con validación de conflictos y auditoría en `logs_auditoria`.
2. **CA-02 (PostgreSQL RLS + D1):** Las políticas `AS RESTRICTIVE` en PostgreSQL y las guardas en Express/Worker aíslan estrictamente a `DOCENTE`/`DOCENTE_CONTRATADO`/`TUTOR_AULA` (solo sus secciones/cursos), `APODERADO` (solo hijos vinculados con consentimiento Ley N.° 29733 vigente) y `ESTUDIANTE` (solo registros propios y notas `publicada = true`), respetando `X-Active-Role`.
3. **CA-03 (Performance):** Las consultas críticas evaluadas con `EXPLAIN (ANALYZE, BUFFERS)` usan índices (`Index Scan` / `Bitmap Index Scan`) y responden en `< 15 ms`.
4. **CA-04 (Verificación Total):** Los 6 escenarios de `privacidad-rls-aislamiento.test.mjs`, todas las suites de `database/`, `packages/contracts`, `backend/`, `audit_primereact.py`, `frontend lint/build` y Playwright E2E pasan con `0 errores`.
