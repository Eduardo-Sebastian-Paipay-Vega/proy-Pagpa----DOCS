# Lista de Tareas — `SDD-2026-001`

## Checklist de Ejecución

- [x] **T1 (Paso 1–2):** Módulo, RF/CU y archivos reales verificados; `SPEC.md` redactado.
- [x] **T2 (Paso 3):** `PLAN.md` y `TASKS.md` definidos con dependencias y estrategia de reversión.
- [x] **T3 (Paso 4):** Tokens semánticos `shadcn/ui` y primitivas en `frontend/components/ui/` creados.
- [x] **T4 (Paso 4):** Implementación de `auth.types.ts`, `auth.mock.ts`, `auth.service.ts`, `LoginDemoSimulator.tsx`, `LoginView.tsx`, actualización de `SessionProvider.tsx` y `login/page.tsx`.
- [x] **T5 (Paso 5):** Verificaciones y pruebas reales ejecutadas (`npm run lint`, `npm run build`, `audit_primereact.py`); `TESTING.md` completado.
- [x] **T6 (Paso 6):** `IMPLEMENTACION.md` completado con rutas exactas, decisiones y commit Git.
- [x] **T7 (Paso 7):** Actualizados `SDD_VERSIONES/CHANGELOG.md`, `SDD_VERSIONES/TRAZABILIDAD.md`, `SDD_VERSIONES/VERSIONES.md` y `SDD_VERSIONES/MODULOS/squad_1_core/README.md`.

---

## Desglose Técnico de Tareas

| ID | Tarea | Archivo(s) objetivo | Estado |
|---|---|---|---|
| `TASK-01` | Configurar variables CSS y tokens Tailwind para `shadcn/ui` respetando paleta UNSCH | `frontend/app/globals.css`, `frontend/tailwind.config.ts` | Completado |
| `TASK-02` | Crear las 11 primitivas `shadcn/ui` requeridas | `frontend/components/ui/*.tsx` | Completado |
| `TASK-03` | Definir tipos estrictos con los 12 roles oficiales y contratos ADR-005 | `frontend/modules/squads/squad_1_core/types/auth.types.ts` | Completado |
| `TASK-04` | Crear catálogo de mocks UNSCH para los 12 roles y estados borde | `frontend/modules/squads/squad_1_core/mocks/auth.mock.ts` | Completado |
| `TASK-05` | Implementar adaptador `auth.service.ts` y extender `SessionProvider.tsx` sin romper API real | `frontend/modules/squads/squad_1_core/services/auth.service.ts`, `SessionProvider.tsx` | Completado |
| `TASK-06` | Construir `LoginDemoSimulator.tsx` (solo `development`) y `LoginView.tsx` Split-Screen | `frontend/modules/squads/squad_1_core/components/{LoginDemoSimulator,LoginView}.tsx` | Completado |
| `TASK-07` | Conectar ruta `/login` y ejecutar `npm run lint` + `npm run build` | `frontend/app/(intranet)/login/page.tsx` | Completado |
