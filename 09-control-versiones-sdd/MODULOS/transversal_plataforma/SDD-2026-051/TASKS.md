# Lista de Tareas — `SDD-2026-051`

## Checklist de Ejecución

- [x] **T1 (Paso 1–2):** Módulo, RF/CU y archivos reales verificados; `SPEC.md` redactado.
- [x] **T2 (Paso 3):** `PLAN.md` y `TASKS.md` definidos con dependencias y estrategia de reversión (`3170092c`).
- [x] **T3 (Paso 4):** Migración PostgreSQL y paridad D1 (`provision-institution.ts`) completadas.
- [x] **T4 (Paso 4):** Implementación Backend Dual (Express + Worker) y Loop Frontend (50 rutas, Squads 1–5) completada.
- [x] **T5 (Paso 5):** Verificaciones y pruebas reales ejecutadas; `TESTING.md` completado.
- [x] **T6 (Paso 6):** `IMPLEMENTACION.md` completado con rutas exactas, decisiones y referencia Git.
- [x] **T7 (Paso 7):** Actualizados `CHANGELOG.md`, `TRAZABILIDAD.md`, `VERSIONES.md`, `README.md` de módulo, `MATRIZ_VISIONES_POR_RUTA.md` y `AUDITORIA_FUNCIONAL_LOOP_2026-11-27.md`.

## Desglose Técnico de Tareas

| ID | Tarea | Archivo(s) objetivo | Estado |
|---|---|---|---|
| `TASK-01` | Migración RBAC `rol_permisos_core` y `fn_registrar_ficha_apoderado` + paridad D1 | `database/migrations/20261127000100_...sql`, `backend/src/worker/db/privileged/provision-institution.ts` | Completada |
| `TASK-02` | `personaId`, `rolePermissions` y `X-Active-Role` en Express, Worker y `SessionProvider` | `backend/src/services/auth.service.ts`, `backend/src/middlewares/auth.middleware.ts`, `backend/src/worker/auth/*`, `frontend/modules/squads/squad_1_core/SessionProvider.tsx` | Completada |
| `TASK-03` | RLS aplicativo + cierre de brechas `H-01`..`H-06` en Express y Worker | `backend/src/routes/*.routes.ts`, `backend/src/worker/routes/*.ts` | Completada |
| `TASK-04` | Loop Frontend 50 rutas (Squads 1–5) + selector Nivel Educativo en `/activar-apoderado` | `frontend/modules/intranet/**`, `frontend/modules/squads/squad_{1..5}_*/**` | Completada |
| `TASK-05` | Pruebas reales, `audit_primereact.py`, `lint`, `build` y cierre documental | `docs/*.md`, `SDD_VERSIONES/**` | Completada |
