# Plan — `SDD-2026-024`

## Estrategia

1. **Navegación (H-21):** mover `INTRANET_NAVIGATION_GROUPS`, `ALL_INTRANET_NAV_ITEMS` y `getAuthorizedNavItemsForRole` sin cambios a `modules/intranet/config/navigation.config.ts`; actualizar `IntranetShell`, `IntranetHubView` y `sidebar.config.ts`.
2. **Sesión:** exponer `isSimulatedSession` en `useCoreSession()` (estado paralelo al `isSimulatedRef` existente; solo `true` tras `applySimulatedSession`, que ya está limitado a `next dev`).
3. **KPIs y período (H-13):** mostrarlos solo con `isSimulatedSession`; en sesión real, aviso en lugar de cifras. No se conectan a `/analytics/*` porque elegir qué indicador corresponde a cada rol y de qué endpoint sale es una regla de negocio no definida, y varios KPIs (sesiones concurrentes, disponibilidad de Redis) no tienen fuente.

## Riesgos

- El hub queda sin indicadores en sesión real hasta que se definan.

## Pruebas previstas

`tsc`, lint, build, auditor PrimeReact, scanner y prueba en navegador con sesión simulada.

## Reversión

`git revert <commit_SDD-2026-024>`.
