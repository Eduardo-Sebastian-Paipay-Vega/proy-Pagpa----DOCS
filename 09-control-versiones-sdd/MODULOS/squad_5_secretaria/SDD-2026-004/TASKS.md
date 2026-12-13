# Lista de Tareas — `SDD-2026-004`

## Checklist de Ejecución

- [x] **T1 (Paso 1–2):** Módulo `squad_5_secretaria`, `RF-86 / CU-TRA-01` y archivos reales verificados; `SPEC.md` redactado.
- [x] **T2 (Paso 3):** `PLAN.md` y `TASKS.md` definidos con dependencias y estrategia de reversión.
- [x] **T3 (Paso 4):** Crear `mesa-partes.types.ts`, `mesa-partes.mock.ts` y `mesa-partes.service.ts`.
- [x] **T4 (Paso 4):** Crear `MesaPartesDemoSimulator.tsx`, `PublicMesaPartesView.tsx`, `frontend/app/(landing)/tramites/consulta/page.tsx` y enlace discreto en `contacto/page.tsx`.
- [x] **T5 (Paso 5):** Ejecutar `npx tsc --noEmit`, `npm run lint` y `audit_primereact.py`; registrar resultados en `TESTING.md`.
- [x] **T6 (Paso 6):** Completar `IMPLEMENTACION.md`.
- [x] **T7 (Paso 7):** Actualizar `SDD_VERSIONES/CHANGELOG.md`, `SDD_VERSIONES/TRAZABILIDAD.md`, `SDD_VERSIONES/VERSIONES.md` y `SDD_VERSIONES/MODULOS/squad_5_secretaria/README.md`.

---

## Desglose Técnico de Tareas

| ID | Tarea | Archivo(s) objetivo | Estado |
|---|---|---|---|
| `TASK-01` | Definir tipos de Mesa de Partes Virtual (`RF-86`) | `frontend/modules/squads/squad_5_secretaria/types/mesa-partes.types.ts` | Completado |
| `TASK-02` | Crear catálogo de expedientes mock (`EXP-2026-00042`, `EXP-2026-00089`, `EXP-2026-00095`) | `frontend/modules/squads/squad_5_secretaria/mocks/mesa-partes.mock.ts` | Completado |
| `TASK-03` | Implementar servicio adaptador dual (`submit` y `track/:codigo`) | `frontend/modules/squads/squad_5_secretaria/services/mesa-partes.service.ts` | Completado |
| `TASK-04` | Construir `MesaPartesDemoSimulator.tsx` y `PublicMesaPartesView.tsx` | `frontend/modules/squads/squad_5_secretaria/components/{MesaPartesDemoSimulator,PublicMesaPartesView}.tsx` | Completado |
| `TASK-05` | Crear ruta `/tramites/consulta` y enlace en `/contacto` + validar `tsc` y `lint` | `frontend/app/(landing)/tramites/consulta/page.tsx`, `frontend/app/(landing)/contacto/page.tsx` | Completado |
