# Lista de Tareas — `SDD-2026-008`

## Checklist de Ejecución

- [x] **T1 (Paso 1–2):** Módulo `squad_1_core`, RFs del Bloque 2B y archivos reales verificados; `SPEC.md` redactado.
- [x] **T2 (Paso 3):** `PLAN.md` y `TASKS.md` definidos con dependencias y estrategia de reversión.
- [x] **T3 (Paso 4):** Crear `school-audit.types.ts`, `school-audit.mock.ts` y `school-audit.service.ts`.
- [x] **T4 (Paso 4):** Crear `Squad1ConfigDemoSimulator.tsx`, `SchoolConfigPanel.tsx`, `GradingScalesPanel.tsx`, `NotificationsCenterPanel.tsx` y `AuditChainPanel.tsx`.
- [x] **T5 (Paso 4):** Crear las 4 rutas granulares (`/intranet/configuracion/anio-escolar`, `/intranet/configuracion/escalas`, `/intranet/notificaciones`, `/intranet/auditoria`) y actualizar `CoreModuleView.tsx` (0 imports de PrimeReact) e `IntranetShell.tsx`.
- [x] **T6 (Paso 5–7):** Ejecutar `audit_primereact.py`, `npx tsc --noEmit` y `npm run lint`; completar `TESTING.md`, `IMPLEMENTACION.md`, `CHANGELOG.md` y `TRAZABILIDAD.md`.

---

## Desglose Técnico de Tareas

| ID | Tarea | Archivo(s) objetivo | Estado |
|---|---|---|---|
| `TASK-01` | Definir tipos, mocks UNSCH y servicio adaptador para Año Escolar, Escalas CNEB, Avisos y Auditoría SHA-256 | `frontend/modules/squads/squad_1_core/{types,mocks,services}/school-audit.*` | Completado |
| `TASK-02` | Implementar `SchoolConfigPanel.tsx` (Pantalla 17) y `GradingScalesPanel.tsx` (Pantalla 18) | `frontend/modules/squads/squad_1_core/components/{SchoolConfigPanel,GradingScalesPanel}.tsx` | Completado |
| `TASK-03` | Implementar `NotificationsCenterPanel.tsx` (Pantalla 19), `AuditChainPanel.tsx` (Pantalla 20) y `Squad1ConfigDemoSimulator.tsx` | `frontend/modules/squads/squad_1_core/components/{NotificationsCenterPanel,AuditChainPanel,Squad1ConfigDemoSimulator}.tsx` | Completado |
| `TASK-04` | Crear las 4 rutas App Router, limpiar `CoreModuleView.tsx` y validar `tsc` + `lint` | `frontend/app/(intranet)/intranet/**`, `CoreModuleView.tsx` | Completado |
