# Tareas — `SDD-2026-019`

- [x] Catálogo de 20 permisos reales y `CorePermissionCode` sin `| string` en `auth.types.ts`.
- [x] Reexportar desde `navigation.types.ts`.
- [x] Helper `hasPermission` aplicado en `CoreModuleView`, `AuditChainPanel`, `NotificationsCenterPanel`, `SchoolConfigPanel` y `GradingScalesPanel` (7 llamadas).
- [x] `hub.mock.ts`: mapear `grades:write`, eliminar `students:manage` y `documents:issue`; tipar `HubMenuLink`.
- [x] `admin-users.mock.ts`: catálogo y matriz idénticos al seed.
- [x] `auth.mock.ts`: reemplazar códigos inexistentes.
- [x] Tipar `PermissionCatalogItem`, `RolePermissionMatrixItem` y el borrador de `RolesRbacPanel`.
- [x] `tsc`, `npm run lint`, `npm run build` y revisión en navegador.
- [ ] Permisos exactos del seed por usuario QA en `auth.mock.ts` y prueba unitaria (F4).
