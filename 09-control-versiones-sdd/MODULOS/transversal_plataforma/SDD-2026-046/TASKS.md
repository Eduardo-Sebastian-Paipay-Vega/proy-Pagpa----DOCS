# Lista de Tareas — `SDD-2026-046`

## Checklist de Ejecución

- [x] **T1 (Paso 1–2):** Módulo, RF y archivos reales verificados; `SPEC.md` redactado.
- [x] **T2 (Paso 3):** `PLAN.md` y `TASKS.md` definidos con riesgos y estrategia de reversión.
- [x] **T3 (Paso 4):** Contratos / Migraciones — no aplica.
- [x] **T4 (Paso 4):** Implementación sobre archivos originales del proyecto completada.
- [x] **T5 (Paso 5):** Verificaciones y pruebas reales ejecutadas; `TESTING.md` completado.
- [x] **T6 (Paso 6):** `IMPLEMENTACION.md` completado.
- [x] **T7 (Paso 7):** Actualizados `CHANGELOG.md`, `TRAZABILIDAD.md`, `VERSIONES.md` y `MODULOS/transversal_plataforma/README.md`.

## Desglose Técnico de Tareas

| ID | Tarea | Archivo(s) objetivo | Estado |
|---|---|---|---|
| `TASK-01` | Retirar Google Fonts de la CSP | `frontend/worker/index.ts`, `frontend/public/_headers` | Hecho |
| `TASK-02` | Nombre accesible y glifo SVG en el pie | `frontend/modules/landing/components/Footer.tsx` | Hecho |
| `TASK-03` | Iconos cuadrados (`favicon.ico`, `apple-touch-icon`, 192, 512) | `frontend/public/*` | Hecho |
| `TASK-04` | Declarar iconos en metadatos y manifiesto | `frontend/app/{layout.tsx,manifest.ts}` | Hecho |
| `TASK-05` | Pruebas de iconos en la suite SEO | `tests/seo/*` | Hecho |
| `TASK-06` | Verificación (lint, tsc, worker, builds, suite, Lighthouse, auditor) | — | Hecho |
