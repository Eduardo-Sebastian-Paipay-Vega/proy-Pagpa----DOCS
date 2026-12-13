# Lista de Tareas — `SDD-2026-011`

## Checklist de Ejecución
- [x] Reproducir los tres defectos con una cuenta DOCENTE real
- [x] Implementar las correcciones
- [x] Verificar en navegador y con los comandos de calidad
- [x] Registrar el expediente
- [ ] Commit (pendiente de autorización)

## Desglose Técnico de Tareas
| ID | Tarea | Archivo(s) objetivo | Estado |
|---|---|---|---|
| `TASK-01` | Endpoint `GET /grades/periods` con `grades:read` | `backend/src/routes/grades.routes.ts` | Hecho |
| `TASK-02` | Consumir `/grades/periods` en `loadPeriods` | `frontend/modules/squads/squad_3_calificaciones/services/calificaciones.service.ts` | Hecho |
| `TASK-03` | Actualizar los comentarios de referencia | `frontend/modules/squads/squad_3_calificaciones/components/MisCalificacionesPortalView.tsx`, `frontend/modules/squads/squad_3_calificaciones/hooks/useGradebookWorkspace.ts` | Hecho |
| `TASK-04` | Ancho de `Squad3PageShell` sin desborde | `frontend/modules/squads/squad_3_calificaciones/components/Squad3Shared.tsx` | Hecho |
| `TASK-05` | Bloquear la salida de celda con nota inválida | `frontend/modules/squads/squad_3_calificaciones/components/PlanillaModoExcelPanel.tsx` | Hecho |
