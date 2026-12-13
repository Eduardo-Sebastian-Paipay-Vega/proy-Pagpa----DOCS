# Implementación — `SDD-2026-019`

## Archivos afectados

| Archivo | Cambio |
|---|---|
| `frontend/modules/squads/squad_1_core/types/auth.types.ts` | `OFFICIAL_CORE_PERMISSIONS` (20 códigos del seed), `CorePermissionCode` cerrado y `hasPermission` |
| `frontend/modules/intranet/types/navigation.types.ts` | Reexporta el catálogo; se elimina la lista anterior con códigos inexistentes |
| `frontend/modules/intranet/mocks/hub.mock.ts` | `grades:write` → `grades:edit`; sin `students:manage` ni `documents:issue`; `HubMenuLink` tipado |
| `frontend/modules/squads/squad_1_core/mocks/admin-users.mock.ts` | Catálogo de 20 permisos y matriz de 12 roles = seed |
| `frontend/modules/squads/squad_1_core/mocks/auth.mock.ts` | Códigos inexistentes reemplazados por los reales |
| `frontend/modules/squads/squad_1_core/types/admin-users.types.ts` | `codigo` y `permisos` tipados con `CorePermissionCode` |
| `frontend/modules/squads/squad_1_core/components/RolesRbacPanel.tsx` | Borrador de permisos y set de protegidos tipados |
| `CoreModuleView.tsx`, `AuditChainPanel.tsx`, `NotificationsCenterPanel.tsx`, `SchoolConfigPanel.tsx`, `GradingScalesPanel.tsx` | `hasPermission(user, …)` en lugar de `user.permissions.includes(…)` |

## Decisiones

- El catálogo vive junto a `OFFICIAL_ROLES` porque ambos salen de la misma migración del Squad 1; `navigation.types.ts` lo reexporta para no romper importaciones.
- `CoreUser.permissions` sigue como `string[]`: es el tipo del contrato OpenAPI y el backend podría enviar códigos nuevos; el tipado se aplica en el punto de consulta (`hasPermission`).
- Los ítems de Matrícula y Documentos quedan protegidos solo por `allowedRoles`, como el backend (que usa `requireRoles` en esos módulos).

## Referencias Git

Base `09c4a367` (`sebas`).
