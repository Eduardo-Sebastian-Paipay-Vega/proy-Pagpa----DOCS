# Lista de Tareas — `SDD-2026-044`

## Checklist de Ejecución

- [x] **T1 (Paso 1–2):** Módulo, RF/CU y archivos reales verificados; `SPEC.md` redactado.
- [x] **T2 (Paso 3):** `PLAN.md` y `TASKS.md` definidos con dependencias y estrategia de reversión.
- [x] **T3 (Paso 4):** Contratos / Migraciones — no aplica.
- [x] **T4 (Paso 4):** Implementación sobre archivos originales del proyecto completada.
- [x] **T5 (Paso 5):** Verificaciones y pruebas reales ejecutadas; `TESTING.md` completado.
- [x] **T6 (Paso 6):** `IMPLEMENTACION.md` completado (commit pendiente).
- [x] **T7 (Paso 7):** Actualizados `CHANGELOG.md`, `TRAZABILIDAD.md`, `VERSIONES.md` y `MODULOS/transversal_plataforma/README.md`.

## Desglose Técnico de Tareas

| ID | Tarea | Archivo(s) objetivo | Estado |
|---|---|---|---|
| `TASK-01` | Roboto y Roboto Condensed con `next/font` (sin hoja externa) | `frontend/app/layout.tsx`, `frontend/app/globals.css` | Hecho |
| `TASK-02` | Suite de regresión SEO (12 pruebas, `node:test`) | `tests/seo/seo.test.mjs`, `tests/seo/README.md` | Hecho |
| `TASK-03` | Paso SEO en el job `frontend` de CI | `.github/workflows/ci.yml` | Hecho |
| `TASK-04` | Mapa de rutas extraído del código y anotado | `docs/arquitectura/routes-map.json` | Hecho |
| `TASK-05` | Configuración SEO con valores reales del HTML construido | `docs/seo/seo-config.json` | Hecho |
| `TASK-06` | Medición antes/después (LCP/FCP, Lighthouse, capturas) | — | Hecho |
| `TASK-07` | Verificación (lint, tsc, worker, builds, auditor, `auditar --strict`) | — | Hecho |
