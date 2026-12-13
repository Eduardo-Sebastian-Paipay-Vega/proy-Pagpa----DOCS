# Especificación del Cambio — `SDD-2026-019`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-019` |
| **Versión objetivo / asociada** | `Sin liberar / v0.1.0` (`PATCH`) |
| **Módulo real** | `squad_1_core` (`frontend/modules/squads/squad_1_core/`, `frontend/modules/intranet/`) |
| **Squad / Responsable** | Squad 1 / Agente (Claude Code) a pedido del líder |
| **RF / RNF / CU vinculados** | `RF-04` (RBAC y perfil activo), `RF-73` (matriz de roles y permisos) |
| **Rama Git de trabajo** | `sebas` |
| **Fecha de creación** | `2026-11-22` |
| **Estado** | `Verificado` |
| **Registro urgente posterior** | `No` |
| **Origen** | Fase F2 de [`docs/planeación/plan-implementacion-rbac-sidebar.md`](../../../../07-ui-ux-y-portal/planeacion-pantallas-y-sidebar/plan-implementacion-rbac-sidebar.md) (hallazgos H2 y H3) |

## 2. Problema o Necesidad

El frontend tenía su propio catálogo de permisos (`OFFICIAL_CORE_PERMISSIONS` en `navigation.types.ts`) que no coincidía con `permisos_core`: incluía códigos inexistentes (`users:write`, `roles:assign`, `school:write`, `notifications:read`, `enrollment:read`, `enrollment:write`, `grades:write`, `documents:issue`) y omitía reales (`profile:update-own`, `users:manage`, `users:unmask`, `users:assign-roles`, `roles:manage`, `school:manage`, `audit:export`, `grades:edit`). Como `CorePermissionCode` admitía `| string`, TypeScript no detectaba errores como `config:manage` (defecto corregido en `SDD-2026-018`). La matriz RBAC simulada de la pantalla *Roles y permisos* mostraba asignaciones que la BD no tiene.

## 3. Objetivo y Alcance

- **Objetivo:** una sola lista cerrada de los 20 permisos reales, con tipos que impidan usar un código inventado.
- **Dentro del alcance:**
  - `OFFICIAL_CORE_PERMISSIONS` y `CorePermissionCode` (sin `| string`) en `squad_1_core/types/auth.types.ts`, junto a `OFFICIAL_ROLES`; `navigation.types.ts` los reexporta.
  - Helper `hasPermission(user, code: CorePermissionCode)` y su uso en los 7 puntos de `squad_1_core` que hacían `user.permissions.includes(…)`.
  - `hub.mock.ts`: `grades:write` → `grades:edit`; se eliminan `students:manage` y `documents:issue` (esos ítems se protegen por rol; todos incluyen SUPERADMIN en `allowedRoles`, así que la visibilidad no cambia). `HubMenuLink.permissions`/`roles` tipados.
  - `admin-users.mock.ts`: catálogo de 20 permisos y matriz de los 12 roles idénticos al seed `rol_permisos_core`.
  - `auth.mock.ts`: códigos inexistentes reemplazados por su equivalente real (`users:write` → `users:manage`, `roles:assign` → `users:assign-roles`, `grades:write` → `grades:edit`).
  - `PermissionCatalogItem.codigo` y `RolePermissionMatrixItem.permisos` tipados con `CorePermissionCode`.
- **Fuera del alcance:** que cada usuario QA de `auth.mock.ts` reciba exactamente los permisos del seed y su prueba unitaria (F4); `CoreUser.permissions` sigue siendo `string[]` porque viene del contrato OpenAPI; publicar el enum en `packages/contracts` (opcional en el plan).

## 4. Criterios de aceptación

1. `grep` de los códigos inexistentes en `frontend/modules`, `app`, `components` y `lib` = 0; los códigos usados son exactamente los 20 del seed.
2. `tsc` rechaza `hasPermission(user, 'config:manage')`.
3. `npm run lint` sin errores y `npm run build` correcto.
4. La pantalla *Roles y permisos* (simulación) muestra 12 roles · 20 permisos y DOCENTE con los 6 del seed.
