# Pruebas — `SDD-2026-029`

Resultados observados el 2026-11-23 en la rama `sebas` (base `95ed8276`, sin commit).

| Prueba | Comando | Resultado |
|---|---|---|
| Datos simulados existentes | conteo sobre `noticias` en Supabase | 0 noticias; nada que limpiar |
| Build backend | `npm run build` (backend) | OK |
| Pruebas backend | `npm test` (backend) | 16 de 16 |
| Tipos frontend | `npx tsc --noEmit -p .` | OK |
| Lint frontend | `npm run lint` | 0 errores, 1 aviso previo (fuente personalizada) |
| Build frontend | `npm run build` | OK |
| Auditor PrimeReact | `audit_primereact.py frontend` | 0 errores, 0 avisos |
| Escáner anti-mock | `scan-mocks.mjs .` | 84 hallazgos, sin cambio (el escáner no detectaba esta simulación del backend) |

## No ejecutado

- La petición HTTP real con `compartirFacebook = true` (esperado `501`): el backend local necesita Redis.
