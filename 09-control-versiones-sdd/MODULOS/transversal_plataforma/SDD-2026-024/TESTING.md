# Pruebas — `SDD-2026-024`

Resultados observados el 2026-11-22 en la rama `sebas` (base `f9f7d89b`, sin commit).

| Prueba | Comando / método | Resultado |
|---|---|---|
| Tipos | `npx tsc --noEmit -p .` (frontend) | OK, sin errores |
| Lint | `npm run lint` (frontend) | 0 errores, 1 aviso previo (`app/layout.tsx`) |
| Build | `npm run build` (frontend) | OK |
| PrimeReact Guardian | `audit_primereact.py frontend` | 0 errores, 0 avisos |
| Scanner | `scan-mocks.mjs .` | 84 hallazgos. Los 6 críticos son falsos positivos: el propio `scan-mocks.mjs` (copias en `.agents/` y `.claude/`) y `modules/shared/mock-mode.ts`, que es el interruptor que limita el modo simulación a `next dev` |
| Navegador | `next dev`, sesión simulada SUPERADMIN | `/intranet` muestra el menú lateral (desde `navigation.config.ts`), los KPIs y el período de ejemplo, como se espera en simulación |

## No ejecutado

- Hub con sesión real: requiere backend en marcha y una BD aislada, que no hay en este equipo. La rama real se verificó solo por lectura del código y por `tsc`.
