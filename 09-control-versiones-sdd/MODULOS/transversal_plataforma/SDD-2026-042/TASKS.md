# Lista de Tareas — `SDD-2026-042`

## Checklist de Ejecución

- [x] **T1 (Paso 1–2):** Módulo, RF/CU y archivos reales verificados; `SPEC.md` redactado.
- [x] **T2 (Paso 3):** `PLAN.md` y `TASKS.md` definidos con dependencias y estrategia de reversión.
- [x] **T3 (Paso 4):** Contratos / Migraciones — no aplica.
- [x] **T4 (Paso 4):** Implementación sobre archivos originales del proyecto completada.
- [x] **T5 (Paso 5):** Verificaciones y pruebas reales ejecutadas; `TESTING.md` completado (CA-03 en Cloudflare pendiente).
- [x] **T6 (Paso 6):** `IMPLEMENTACION.md` completado con rutas exactas, decisiones y commit Git (commit pendiente).
- [x] **T7 (Paso 7):** Actualizados `CHANGELOG.md`, `TRAZABILIDAD.md`, `VERSIONES.md` y `MODULOS/transversal_plataforma/README.md`.

---

## Desglose Técnico de Tareas

| ID | Tarea | Archivo(s) objetivo | Estado |
|---|---|---|---|
| `TASK-01` | Reglas únicas de prefijos no indexables y con token | `frontend/lib/seo/indexing-rules.ts` | Hecho |
| `TASK-02` | Constantes `Metadata` noindex reutilizables | `frontend/lib/seo/noindex-metadata.ts` | Hecho |
| `TASK-03` | `robots` en layout intranet y `/login` (`follow`) | `frontend/app/(intranet)/layout.tsx`, `frontend/app/(intranet)/login/page.tsx` | Hecho |
| `TASK-04` | `robots` en kiosco | `frontend/app/kiosco/page.tsx` | Hecho |
| `TASK-05` | Layouts noindex + no-referrer para verificador y trámites | `frontend/app/(landing)/verificar/layout.tsx`, `frontend/app/(landing)/tramites/layout.tsx` | Hecho |
| `TASK-06` | Cabeceras `X-Robots-Tag` / `Referrer-Policy` por ruta y en `/api/v1/*` | `frontend/worker/index.ts` | Hecho |
| `TASK-07` | Verificación lint/build/worker/auditores/HTML | — | Hecho |
