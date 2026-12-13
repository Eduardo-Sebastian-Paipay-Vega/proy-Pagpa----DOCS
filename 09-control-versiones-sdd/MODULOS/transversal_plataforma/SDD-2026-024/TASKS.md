# Tareas — `SDD-2026-024`

- [x] Crear `modules/intranet/config/navigation.config.ts` con la navegación movida desde `mocks/hub.mock.ts`.
- [x] Actualizar importaciones en `IntranetShell.tsx`, `IntranetHubView.tsx` y `sidebar.config.ts`.
- [x] `SessionProvider.tsx`: `isSimulatedSession` en el contexto.
- [x] `IntranetHubView.tsx`: KPIs y período solo en sesión simulada; aviso en sesión real.
- [x] `IntranetShell.tsx`: período del encabezado solo en sesión simulada.
- [x] Verificación (`TESTING.md`).
- [ ] Prueba con sesión real (requiere backend y BD aislada).
- [ ] Definir KPIs reales por rol y el endpoint del período vigente (decisión del líder).
- [ ] Commit (solo con confirmación del líder).
