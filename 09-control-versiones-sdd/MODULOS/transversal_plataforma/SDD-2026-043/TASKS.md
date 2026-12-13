# Lista de Tareas — `SDD-2026-043`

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
| `TASK-01` | Identidad SEO, `buildPublicMetadata`, JSON-LD | `frontend/lib/seo/{site.ts,json-ld.tsx}` | Hecho |
| `TASK-02` | Separar 8 páginas cliente en vistas + páginas servidor con metadatos | `frontend/modules/landing/views/*`, `frontend/app/(landing)/*/page.tsx` | Hecho |
| `TASK-03` | `metadataBase`, OG/Twitter, iconos | `frontend/app/layout.tsx`, `frontend/app/(landing)/page.tsx` | Hecho |
| `TASK-04` | `robots.ts`, `sitemap.ts`, `manifest.ts` | `frontend/app/*.ts` | Hecho |
| `TASK-05` | Fetch de API en servidor y mapper compartido | `frontend/lib/server/api-fetch.ts`, `frontend/modules/landing/services/*` | Hecho |
| `TASK-06` | Noticias SSR, 404 real, `NewsArticle` | `frontend/app/(landing)/noticias/**` | Hecho |
| `TASK-07` | 301 `www` → apex | `frontend/worker/index.ts` | Hecho |
| `TASK-08` | Verificación (lint, tsc, builds, HTML, Worker) | — | Hecho |
