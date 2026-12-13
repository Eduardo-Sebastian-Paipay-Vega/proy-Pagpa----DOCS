# Lista de Tareas — `SDD-2026-018`

## Checklist de Ejecución

- [x] Paso 1: módulo y archivos identificados
- [x] Paso 2: `SPEC.md`
- [x] Paso 3: `PLAN.md` y `TASKS.md`
- [x] Paso 4: implementación sobre los archivos originales
- [x] Paso 5: verificación registrada en `TESTING.md`
- [x] Paso 6: `IMPLEMENTACION.md`
- [x] Paso 7: CHANGELOG, TRAZABILIDAD, VERSIONES y README del módulo

## Desglose Técnico de Tareas

| ID | Tarea | Archivo(s) objetivo | Estado |
|---|---|---|---|
| T1 | Merge de `dev` y resolución de 6 conflictos | Vistas S2/S3, `SDD_VERSIONES/*` | Hecho (`6303a8f`) |
| T2 | Renumerar expediente transversal a `SDD-2026-017` | `SDD_VERSIONES/MODULOS/transversal_plataforma/SDD-2026-017/` | Hecho |
| T3 | Sincronización offline por lotes sin pérdida | `kiosco-staff.service.ts`, `kiosk-offline-queue.ts`, `KioscoPorteriaView.tsx` | Hecho (`6f213c7`) |
| T4 | Reubicar suite E2E y script `test:e2e` | `frontend/playwright.config.mjs`, `frontend/e2e/` | Hecho |
| T5 | `expectedStatuses` en k6 | `tests/k6/load-test-16-criterios.js` | Hecho |
| T6 | Reclasificar matriz de RF | `docs/requirements/matriz-rf-arquitectura.md` | Hecho |
| T7 | Ajustar estados del informe final | `docs/INFORME_FINAL_16_CRITERIOS.md` | Hecho |
| T8 | Endpoints faltantes, PDF, OpenAPI S2–S5, rate limiting público | Varios | Pendiente (fuera de alcance) |
