# Verificación — SDD-2026-037

Fecha: 2026-11-26. Equipo local Windows, Node 24.11.1. Resultados observados:

| Comando / prueba | Resultado |
|---|---|
| `backend/npm run lint` | 0 errores, 2 avisos preexistentes (`users.routes.ts`). |
| `backend/npm run build` | Aprobado. |
| `backend/npm test` después de ambas correcciones | 18/18 aprobadas. |
| `../PROYECTO_TESTS` con `node --test --experimental-test-coverage` | 14/14 aprobadas; cobertura instrumentada: 16,94 % líneas, 69,82 % ramas, 15,64 % funciones. |
| `database/npm test` | 36/36 aprobadas en PGlite. |
| `frontend/npm run lint` y `npm run build` | 0 errores de lint, 1 aviso; build aprobado (68 páginas), con avisos de fuente y Tailwind. |
| `backend/squad_3_calificaciones/npm run check` | Aprobado. |
| M8 compilado con `tsc`, SQL copiado a `dist/migrations`, `node --test dist/test/*.test.js` | 16/16 aprobadas. |
| Playwright, Next local y Express aislado en puerto 3001 | 8/8 aprobadas en escritorio y móvil. |
| `backend/npm run test:integration` | No aprobado: faltan `INTEGRATION_DATABASE_URL` y bundle OpenAPI; Docker daemon local no disponible. |
| `backend/squad_3_calificaciones/npm test` (`tsx`) | No cargó las pruebas: `node:os.userInfo()` devolvió `ERR_SYSTEM_ERROR/ENOMEM`; se validó el método compilado. |

La suite externa ejecutó sus 14 pruebas y comprobó, dentro de uno de esos casos, las 36 pruebas originales de datos. No se usó una base institucional. La cifra de cobertura describe solo los archivos instrumentados durante esa suite; no representa al repositorio completo.

## Integración en `dev` (base `31e283e`, 2026-11-26)

| Comando / prueba | Resultado observado |
|---|---|
| `backend/npm run lint` | 0 errores, 2 avisos en `users.routes.ts`. |
| `backend/npm run build` y `npm run worker:check` | Aprobados. |
| `backend/npm test` | 23/23 aprobadas. |
| `database/npm test` | 74/74 aprobadas. |
| `node --test --test-concurrency=1 tests/auditoria/...` | 14/14 aprobadas. |
| `frontend/npm run lint` | 0 errores, 2 avisos en `app/layout.tsx` y `kiosco-staff.service.ts`. |
| `frontend/npm run build` | Aprobado; 72 páginas estáticas generadas. |

En Windows, dos suites D1 existentes fallaron inicialmente porque esbuild intentaba importar archivos del repositorio desde una carpeta temporal en otra unidad. Se cambió la entrada de esbuild a `stdin` con `resolveDir` del backend; las suites afectadas y luego la suite completa de base de datos aprobaron. Los avisos de lint corresponden a archivos no modificados por este cambio.
