# Lista de Tareas — `SDD-2026-009`

## Checklist de Ejecución

- [x] **T1 (Paso 1–2):** Módulo `squad_2_asistencia`, endpoints de `academics.routes.ts`, `curriculum.routes.ts` y `attendance.routes.ts` auditados; `SPEC.md` redactado.
- [x] **T2 (Paso 3):** `PLAN.md` y `TASKS.md` definidos.
- [x] **T3 (Paso 4):** Crear `matricula-aula.types.ts`, `matricula-aula.mock.ts` y `matricula-aula.service.ts`.
- [x] **T4 (Paso 4):** Crear `Squad2AulaDemoSimulator.tsx`, `MatriculaPadronPanel.tsx` (Pantalla 24) y `AsistenciaAulaPanel.tsx` (Pantalla 25).
- [x] **T5 (Paso 4):** Crear las 4 rutas App Router (`/intranet/matricula`, `/intranet/matricula/nominas`, `/intranet/asistencia/aula`, `/intranet/asistencia/justificaciones`) y actualizar `AsistenciaModuleView.tsx`, `hub.mock.ts` e `IntranetShell.tsx`.
- [x] **T6 (Paso 5–7):** Ejecutar `audit_primereact.py`, `npx tsc --noEmit` y `npm run lint`; completar `TESTING.md`, `IMPLEMENTACION.md`, `CHANGELOG.md` y `TRAZABILIDAD.md`.

---

## Desglose Técnico de Tareas

| ID | Tarea | Archivo(s) objetivo | Estado |
|---|---|---|---|
| `TASK-01` | Definir contratos, mocks de 15 estudiantes GPA-UNSCH y servicio adaptador dual | `frontend/modules/squads/squad_2_asistencia/{types,mocks,services}/matricula-aula.*` | Completado |
| `TASK-02` | Implementar `MatriculaPadronPanel.tsx` (Pantalla 24) y `Squad2AulaDemoSimulator.tsx` | `frontend/modules/squads/squad_2_asistencia/components/{MatriculaPadronPanel,Squad2AulaDemoSimulator}.tsx` | Completado |
| `TASK-03` | Implementar `AsistenciaAulaPanel.tsx` (Pantalla 25) | `frontend/modules/squads/squad_2_asistencia/components/AsistenciaAulaPanel.tsx` | Completado |
| `TASK-04` | Crear 4 rutas granulares, integrar pestañas en `AsistenciaModuleView.tsx` y verificar `tsc` + `lint` | `frontend/app/(intranet)/intranet/**`, `AsistenciaModuleView.tsx` | Completado |
