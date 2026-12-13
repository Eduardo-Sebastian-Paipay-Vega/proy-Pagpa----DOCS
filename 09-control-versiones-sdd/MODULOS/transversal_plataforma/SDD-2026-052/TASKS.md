# Lista de Tareas — `SDD-2026-052`

## Checklist de Ejecución

- [x] **T1 (Paso 1):** Expediente inicial `SPEC.md`, `PLAN.md`, `TASKS.md` creado en `SDD_VERSIONES/MODULOS/transversal_plataforma/SDD-2026-052/`.
- [x] **T2 (Paso 2):** Migración PostgreSQL `20261127000200_rls_privacidad_docente_indices.sql` + regeneración D1 verificada.
- [x] **T3 (Paso 3):** Contexto RLS transaccional en Express (`database.ts` + `auth.middleware.ts`), `privacy-scope.ts` y blindaje + enlace `RF-07` en Express y Worker.
- [x] **T4 (Paso 4):** Actualización UI en `SchoolConfigPanel.tsx` y verificación de selectores docentes.
- [x] **T5 (Paso 5):** Suite `privacidad-rls-aislamiento.test.mjs` (6 escenarios + `EXPLAIN ANALYZE`) y E2E Playwright `privacidad-4-visiones.spec.mjs` en verde.
- [x] **T6 (Paso 6):** Ejecución de todas las suites, generación de `docs/AUDITORIA_PRIVACIDAD_RLS_PERFORMANCE_2026-11-27.md` y cierre documental `SDD-2026-052`.

## Desglose Técnico de Tareas

| ID | Tarea | Archivo(s) objetivo | Estado |
|---|---|---|---|
| `TASK-01` | Migración RLS `AS RESTRICTIVE` + índices compuestos + `pg-schema-to-d1.mjs` | `database/migrations/20261127000200_rls_privacidad_docente_indices.sql`, `database/d1/migrations/**` | Completada |
| `TASK-02` | `withTenant` con `AsyncLocalStorage` (`app.current_*`) + `privacy-scope.ts` dual | `backend/src/config/database.ts`, `backend/src/core/privacy-scope.ts`, `backend/src/worker/core/privacy-scope.ts` | Completada |
| `TASK-03` | Enlace Salón–Maestro (`RF-07`) y blindaje de rutas Express + Worker | `backend/src/routes/*.routes.ts`, `backend/src/worker/routes/*.ts` | Completada |
| `TASK-04` | UI enlace Salón–Maestro en `/intranet/administracion/anio-escolar` | `frontend/modules/squads/squad_1_core/**` | Completada |
| `TASK-05` | Suite Zero-Leakage + `EXPLAIN ANALYZE` + E2E Playwright + Reporte + Cierre SDD | `database/tests/privacidad-rls-aislamiento.test.mjs`, `frontend/e2e/privacidad-4-visiones.spec.mjs`, `docs/AUDITORIA_PRIVACIDAD_RLS_PERFORMANCE_2026-11-27.md`, `SDD_VERSIONES/**` | Completada |
