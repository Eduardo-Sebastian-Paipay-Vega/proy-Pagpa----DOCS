# Lista de Tareas — `SDD-2026-056`

## Checklist de Ejecución

- [x] **T1 (Paso 1–2):** Módulo, RF y archivos reales verificados; `SPEC.md` redactado.
- [x] **T2 (Paso 3):** `PLAN.md` y `TASKS.md` definidos con riesgos y estrategia de reversión.
- [x] **T3 (Paso 4):** Contratos / Migraciones — no aplica.
- [x] **T4 (Paso 4):** Implementación de `LazyMotion` y `m.*`.
- [x] **T5 (Paso 5):** Verificaciones y pruebas reales ejecutadas; `TESTING.md` completado.
- [x] **T6 (Paso 6):** `IMPLEMENTACION.md` completado.
- [x] **T7 (Paso 7):** Actualizados `CHANGELOG.md`, `TRAZABILIDAD.md`, `VERSIONES.md` y `MODULOS/squad_5_secretaria/README.md`.

## Desglose Técnico de Tareas

| ID | Tarea | Archivo(s) objetivo | Estado |
|---|---|---|---|
| `TASK-01` | Proveedor `LazyMotion` con carga diferida | `LandingMotionProvider.tsx`, `landingMotionFeatures.ts`, `app/(landing)/layout.tsx` | Hecho |
| `TASK-02` | `motion.*` → `m.*` | 9 componentes + `NoticiasView.tsx` | Hecho |
| `TASK-03` | Comparar variantes síncrona y diferida | — | Hecho (se eligió la diferida) |
| `TASK-04` | Verificación | — | Hecho |
