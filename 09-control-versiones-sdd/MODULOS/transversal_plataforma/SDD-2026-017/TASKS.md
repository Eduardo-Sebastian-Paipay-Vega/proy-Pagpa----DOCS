# Lista de Tareas — `SDD-2026-017`

## Checklist de Ejecución

- [x] **T1 (Paso 1–2):** Módulo, RF/CU y archivos reales verificados; `SPEC.md` redactado.
- [x] **T2 (Paso 3):** `PLAN.md` y `TASKS.md` definidos con dependencias y estrategia de reversión.
- [x] **T3 (Paso 4):** SDDs IEEE 1016 de Squads 2, 4 y 5, ADRs y matriz RF→arquitectura actualizados.
- [x] **T4 (Paso 4):** Implementación de `TenantCacheService`, corrección de contrato `grades/batch`, pruebas unitarias, test `EXPLAIN` de BD, suite E2E Playwright y script de carga `k6`.
- [x] **T5 (Paso 5):** Verificaciones y pruebas reales ejecutadas; `TESTING.md` completado.
- [x] **T6 (Paso 6):** `IMPLEMENTACION.md` completado con rutas exactas, decisiones y referencia Git.
- [x] **T7 (Paso 7):** Actualizados `SDD_VERSIONES/CHANGELOG.md`, `SDD_VERSIONES/TRAZABILIDAD.md`, `SDD_VERSIONES/VERSIONES.md` y `SDD_VERSIONES/MODULOS/transversal_plataforma/README.md`.

---

## Desglose Técnico de Tareas

| ID | Tarea | Archivo(s) objetivo | Estado |
|---|---|---|---|
| `TASK-01` | Crear expediente SDD (`SPEC.md`, `PLAN.md`, `TASKS.md`) | `SDD_VERSIONES/MODULOS/transversal_plataforma/SDD-2026-017/*` | Completado |
| `TASK-02` | Elaborar SDDs IEEE 1016 para Squads 2, 4 y 5 y actualizar ADRs | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad {2,4,5}*/sdd_squad_{2,4,5}.md` | Completado |
| `TASK-03` | Implementar `TenantCacheService` e integrarlo en rutas de analítica, portal y notas | `backend/src/core/cache/cache.service.ts`, `backend/src/routes/{analytics,portal,grades}.routes.ts` | Completado |
| `TASK-04` | Corregir payload `celdas`/`cells` en `CalificacionesModuleView.tsx` y `grades.routes.ts` | `frontend/modules/squads/squad_3_calificaciones/CalificacionesModuleView.tsx`, `backend/src/routes/grades.routes.ts` | Completado |
| `TASK-05` | Agregar pruebas unitarias de caché, contratos y planes `EXPLAIN` de BD | `backend/tests/cache-service.test.cjs`, `database/tests/escalabilidad-explain.test.mjs` | Completado |
| `TASK-06` | Agregar suite E2E Playwright y scripts de carga `k6` | `tests/e2e/playwright.config.mjs`, `tests/e2e/sistema-escolar.spec.mjs`, `tests/k6/load-test-16-criterios.js` | Completado |
| `TASK-07` | Documentar Dominio/DNS/CDN, actualizar Matriz RF→Arquitectura, Informe Final y Guion de Presentación de los 16 Criterios | `docs/deployment/dominio-dns-cdn.md`, `docs/requirements/matriz-rf-arquitectura.md`, `docs/INFORME_FINAL_16_CRITERIOS.md`, `docs/GUION_PRESENTACION_16_CRITERIOS.md` | Completado |
| `TASK-08` | Ejecutar gates de calidad (`lint`, `build`, `test`, PrimeReact Guardian) y cerrar Paso 6 y Paso 7 de `SDD_VERSIONES` | `SDD_VERSIONES/**` | Completado |
