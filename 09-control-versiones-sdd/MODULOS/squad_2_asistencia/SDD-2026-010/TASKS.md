# Lista de Tareas — `SDD-2026-010`

## Checklist de Ejecución

- [x] **T1 (Paso 1–2):** Módulo `squad_2_asistencia` y endpoints de `attendance.routes.ts` auditados; `SPEC.md` redactado.
- [x] **T2 (Paso 3):** `PLAN.md` y `TASKS.md` definidos.
- [x] **T3 (Paso 4):** Crear `kiosco-staff.types.ts`, `kiosk-offline-queue.ts`, `kiosco-staff.mock.ts` y `kiosco-staff.service.ts`.
- [x] **T4 (Paso 4):** Crear `Squad2KioscoDemoSimulator.tsx`, `KioscoPorteriaView.tsx`, `CarnesQrPanel.tsx`, `PracticantesSsuPanel.tsx` y `JornadaDocentePanel.tsx`.
- [x] **T5 (Paso 4):** Crear las 5 rutas (`/kiosco`, `/intranet/asistencia/carnes`, `/intranet/practicantes/horas`, `/intranet/practicantes/fichas`, `/intranet/docentes/jornada`) y actualizar `AsistenciaModuleView.tsx`, `hub.mock.ts` e `IntranetShell.tsx`.
- [x] **T6 (Paso 5–7):** Ejecutar `audit_primereact.py`, `npx tsc --noEmit` y `npm run lint`; completar `TESTING.md`, `IMPLEMENTACION.md`, `CHANGELOG.md` y `TRAZABILIDAD.md`.

---

## Desglose Técnico de Tareas

| ID | Tarea | Archivo(s) objetivo | Estado |
|---|---|---|---|
| `TASK-01` | Definir contratos, cola `IndexedDB` + fallback `localStorage`, mocks UNSCH y servicio adaptador | `frontend/modules/squads/squad_2_asistencia/{types,utils,mocks,services}/*` | Completado |
| `TASK-02` | Implementar `KioscoPorteriaView.tsx` y `CarnesQrPanel.tsx` (Pantalla 26) | `frontend/modules/squads/squad_2_asistencia/components/{KioscoPorteriaView,CarnesQrPanel}.tsx` | Completado |
| `TASK-03` | Implementar `PracticantesSsuPanel.tsx` (Pantalla 27), `JornadaDocentePanel.tsx` (Pantalla 28) y `Squad2KioscoDemoSimulator.tsx` | `frontend/modules/squads/squad_2_asistencia/components/{PracticantesSsuPanel,JornadaDocentePanel,Squad2KioscoDemoSimulator}.tsx` | Completado |
| `TASK-04` | Crear 5 rutas App Router, limpiar `AsistenciaModuleView.tsx` y verificar `tsc` + `lint` | `frontend/app/**`, `AsistenciaModuleView.tsx` | Completado |
