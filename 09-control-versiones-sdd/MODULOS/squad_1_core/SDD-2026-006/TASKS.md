# Lista de Tareas — `SDD-2026-006`

## Checklist de Ejecución

- [x] **T1 (Paso 1–2):** Módulo `squad_1_core`, `RF-02`, `RF-04`, `RF-76` y archivos reales verificados; `SPEC.md` redactado.
- [x] **T2 (Paso 3):** `PLAN.md` y `TASKS.md` definidos con dependencias y estrategia de reversión.
- [x] **T3 (Paso 4):** Crear primitivas `avatar.tsx`, `dropdown-menu.tsx` y `sheet.tsx` en `frontend/components/ui/`.
- [x] **T4 (Paso 4):** Crear `navigation.types.ts` y `hub.mock.ts` en `frontend/modules/intranet/`.
- [x] **T5 (Paso 4):** Construir `IntranetShell.tsx`, `IntranetHubView.tsx` e `IntranetHubDemoSimulator.tsx`, y conectar `app/(intranet)/layout.tsx` e `IntranetHub.tsx`.
- [x] **T6 (Paso 5–6):** Ejecutar `audit_primereact.py`, `npx tsc --noEmit` y `npm run lint`; completar `TESTING.md` e `IMPLEMENTACION.md`.
- [x] **T7 (Paso 7):** Actualizar `SDD_VERSIONES/CHANGELOG.md`, `SDD_VERSIONES/TRAZABILIDAD.md`, `SDD_VERSIONES/VERSIONES.md` y `SDD_VERSIONES/MODULOS/squad_1_core/README.md`.

---

## Desglose Técnico de Tareas

| ID | Tarea | Archivo(s) objetivo | Estado |
|---|---|---|---|
| `TASK-01` | Crear primitivas `avatar`, `dropdown-menu` y `sheet` | `frontend/components/ui/{avatar,dropdown-menu,sheet}.tsx` | Completado |
| `TASK-02` | Definir mapa de navegación de los 5 Squads y 20 permisos `permisos_core` | `frontend/modules/intranet/types/navigation.types.ts` | Completado |
| `TASK-03` | Crear KPIs contextuales por los 12 roles oficiales y notificaciones mock | `frontend/modules/intranet/mocks/hub.mock.ts` | Completado |
| `TASK-04` | Implementar `IntranetShell.tsx`, `IntranetHubView.tsx` e `IntranetHubDemoSimulator.tsx` | `frontend/modules/intranet/components/*.tsx` | Completado |
| `TASK-05` | Actualizar `app/(intranet)/layout.tsx` e `IntranetHub.tsx` + validar `tsc` y `lint` | `frontend/app/(intranet)/layout.tsx`, `frontend/modules/intranet/components/IntranetHub.tsx` | Completado |
