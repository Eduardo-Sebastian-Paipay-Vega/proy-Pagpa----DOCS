# Plan — `SDD-2026-019`

## Dependencias

- `SDD-2026-018` (F1), ya en `sebas`.
- Fuente de verdad: `database/migrations/20261023190000_s1_rbac_y_cola.sql` (`permisos_core` y `rol_permisos_core`); es la única migración que define permisos.

## Pasos

1. Mover el catálogo a `auth.types.ts` con los 20 códigos del seed y quitar `| string`.
2. Agregar `hasPermission` y reemplazar los `permissions.includes` literales.
3. Mapear o eliminar los códigos inexistentes en `hub.mock.ts`, `admin-users.mock.ts` y `auth.mock.ts`.
4. Compilar con `tsc` y corregir los tipos que aparezcan (`RolesRbacPanel.tsx`).
5. Verificar en navegador la matriz RBAC simulada; `npm run lint` y `npm run build`.

## Riesgos

| Riesgo | Mitigación |
|---|---|
| Un ítem del menú desaparece para SUPERADMIN al vaciar `requiredPermissions` | Comprobado: los 15 ítems afectados tienen SUPERADMIN en `allowedRoles` |
| Otro squad usa un código antiguo | `grep` en todo `frontend/` = 0; `tsc` lo detectaría en las firmas tipadas |
| El seed cambia en una migración futura | El comentario de `OFFICIAL_CORE_PERMISSIONS` apunta a la migración; F4 añade una prueba |

## Reversión

`git revert` del commit de este expediente; no hay migraciones ni datos.
