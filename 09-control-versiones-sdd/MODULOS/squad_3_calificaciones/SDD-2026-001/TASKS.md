# Lista de Tareas — `SDD-2026-001`

## Checklist de Ejecución

- [x] **T1 (Paso 1–2):** Módulo, RF/CU y archivos reales verificados; `SPEC.md` redactado.
- [x] **T2 (Paso 3):** `PLAN.md` y `TASKS.md` definidos con dependencias y estrategia de reversión.
- [x] **T3 (Paso 4):** Contratos / Migraciones — no aplica (sin cambios de API ni BD).
- [x] **T4 (Paso 4):** Implementación sobre archivos originales del proyecto completada.
- [x] **T5 (Paso 5):** Verificaciones reales ejecutadas; `TESTING.md` completado.
- [x] **T6 (Paso 6):** `IMPLEMENTACION.md` completado.
- [x] **T7 (Paso 7):** Actualizados `CHANGELOG.md`, `TRAZABILIDAD.md`, `VERSIONES.md` y `MODULOS/squad_3_calificaciones/README.md`.

## Desglose Técnico de Tareas

| ID | Tarea | Archivo(s) objetivo | Estado |
|---|---|---|---|
| `TASK-01` | Primitivas shadcn/ui y tokens institucionales | `frontend/components/ui/*`, `frontend/app/globals.css`, `frontend/tailwind.config.ts`, `frontend/components.json` | Hecho |
| `TASK-02` | Contratos de dominio | `squad_3_calificaciones/types/calificaciones.types.ts` | Hecho |
| `TASK-03` | Motor CNEB y plantilla Excel/semáforo | `utils/cneb-scale.ts`, `utils/excel-template.ts` | Hecho |
| `TASK-04` | Mocks ficticios (15 estudiantes, banco, actividades, rectificaciones) | `mocks/calificaciones.mock.ts` | Hecho |
| `TASK-05` | Adaptador dual + store QA + hooks | `services/`, `state/`, `hooks/` | Hecho |
| `TASK-06` | Pantalla 29 (planilla + rectificaciones) | `components/PlanillaModoExcelPanel.tsx`, `components/RectificacionesPanel.tsx` | Hecho |
| `TASK-07` | Pantalla 30 | `components/ConclusionesMineduPanel.tsx` | Hecho |
| `TASK-08` | Pantalla 31 (docente y portal) | `components/ActividadesPlazosPanel.tsx`, `components/MisCalificacionesPortalView.tsx` | Hecho |
| `TASK-09` | Simulador QA y shell común | `components/Squad3NotasDemoSimulator.tsx`, `components/Squad3Shared.tsx` | Hecho |
| `TASK-10` | Rutas granulares, vista índice y menú del hub | `app/(intranet)/intranet/**`, `CalificacionesModuleView.tsx`, `modules/intranet/mocks/hub.mock.ts`, `IntranetHub.tsx` | Hecho |
