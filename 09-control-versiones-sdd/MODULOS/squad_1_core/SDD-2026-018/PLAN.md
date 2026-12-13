# Plan — `SDD-2026-018`

## Dependencias

- Ninguna de código. Se apoya en el seed `rol_permisos_core` y en `backend/src/routes/school.routes.ts` como fuente de verdad.

## Pasos

1. Sustituir en cada panel la comprobación única por una función `canWrite(roles)` = `school:manage` ∧ algún rol del usuario en la lista de la ruta.
2. Asignar cada bloque de edición a su flag (`canEditInstitution`, `canManageSites`, `canManageYears`, `canManagePeriods`, `canManageNonSchoolDays`, `canManageSections`, `canCreateScales`, `canApproveScales`).
3. Corregir `hub.mock.ts` y los mocks QA de `auth.mock.ts`.
4. Verificar en el navegador con el simulador QA y ejecutar lint y build.

## Riesgos

| Riesgo | Mitigación |
|---|---|
| El backend cambia los roles de una ruta y la interfaz queda desalineada | Comentario en los paneles que apunta a `school.routes.ts`; F2 propone centralizar permisos |
| Si F3 adopta el rol activo, la comprobación por unión de roles quedará más permisiva que el backend | Revisar estos flags en F5 |

## Reversión

`git revert` del commit de este expediente; no hay migraciones ni datos.
