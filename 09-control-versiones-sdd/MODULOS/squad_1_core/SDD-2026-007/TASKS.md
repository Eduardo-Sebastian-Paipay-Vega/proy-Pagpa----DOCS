# Lista de Tareas — `SDD-2026-007`

## Checklist de Ejecución

- [x] **T1 (Paso 1–2):** Módulo `squad_1_core`, RFs del Bloque 2A y archivos reales verificados; `SPEC.md` redactado.
- [x] **T2 (Paso 3):** `PLAN.md` y `TASKS.md` definidos con dependencias y estrategia de reversión.
- [x] **T3 (Paso 4):** Crear primitivas `table.tsx`, `tabs.tsx`, `select.tsx`, `switch.tsx` y `textarea.tsx` en `frontend/components/ui/`.
- [x] **T4 (Paso 4):** Crear `admin-users.types.ts`, `admin-users.mock.ts` y `admin-users.service.ts`.
- [x] **T5 (Paso 4):** Crear `Squad1AdminDemoSimulator.tsx`, `UsersDirectoryPanel.tsx`, `RolesRbacPanel.tsx`, `GuardiansManagementPanel.tsx` y `MyProfilePanel.tsx`.
- [x] **T6 (Paso 4):** Crear las 4 rutas granulares (`/intranet/administracion/usuarios`, `/intranet/administracion/roles`, `/intranet/administracion/apoderados`, `/intranet/perfil`) y actualizar `CoreModuleView.tsx` e `IntranetShell.tsx`.
- [x] **T7 (Paso 5–7):** Ejecutar `audit_primereact.py`, `npx tsc --noEmit` y `npm run lint`; completar `TESTING.md`, `IMPLEMENTACION.md`, `CHANGELOG.md` y `TRAZABILIDAD.md`.

---

## Desglose Técnico de Tareas

| ID | Tarea | Archivo(s) objetivo | Estado |
|---|---|---|---|
| `TASK-01` | Crear primitivas `table`, `tabs`, `select`, `switch`, `textarea` | `frontend/components/ui/{table,tabs,select,switch,textarea}.tsx` | Completado |
| `TASK-02` | Definir tipos, mocks UNSCH y servicio adaptador para Usuarios, Roles, Apoderados y Perfil | `frontend/modules/squads/squad_1_core/{types,mocks,services}/admin-users.*` | Completado |
| `TASK-03` | Implementar `UsersDirectoryPanel.tsx` y `RolesRbacPanel.tsx` | `frontend/modules/squads/squad_1_core/components/{UsersDirectoryPanel,RolesRbacPanel}.tsx` | Completado |
| `TASK-04` | Implementar `GuardiansManagementPanel.tsx`, `MyProfilePanel.tsx` y `Squad1AdminDemoSimulator.tsx` | `frontend/modules/squads/squad_1_core/components/{GuardiansManagementPanel,MyProfilePanel,Squad1AdminDemoSimulator}.tsx` | Completado |
| `TASK-05` | Crear las 4 rutas App Router y actualizar `CoreModuleView.tsx` + validar `tsc` y `lint` | `frontend/app/(intranet)/intranet/**`, `CoreModuleView.tsx` | Completado |
