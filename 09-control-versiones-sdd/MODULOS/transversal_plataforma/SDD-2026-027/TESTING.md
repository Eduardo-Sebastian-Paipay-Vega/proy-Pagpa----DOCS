# Pruebas — `SDD-2026-027`

Resultados observados el 2026-11-22 y el 2026-11-23 en la rama `sebas` (base `7bac134c`, sin commit).

| Prueba | Comando / método | Resultado |
|---|---|---|
| Migraciones | `npm test` (database, PGlite) | 35 de 35 correctas. 2 son nuevas: `tenant_id` por defecto con aislamiento, y rechazo de la FK compuesta entre instituciones |
| Aplicación en Supabase | `apply_migration` + fila en `pgmigrations` | OK; 19 migraciones registradas |
| Conteos con `sms_runtime` | Script de solo lectura: con la institución, sin contexto y con otra institución | Con contexto, iguales a antes: carnés 1010, asistencias 1012, evaluaciones 1, calificaciones 10. Sin contexto y con otra institución: 0 en las 8 tablas |
| Escritura con `sms_runtime` | INSERT en `asistencias_alumnos` sin `tenant_id` y con otra institución, luego `ROLLBACK` | El primero toma el `tenant_id` de la sesión; el segundo se rechaza con `42501`; 0 filas residuales |
| Asesor de seguridad de Supabase | `get_advisors security` | Sin hallazgos nuevos (los mismos de PostGIS y esquemas ajenos de la Fase 1) |
| Consulta de RF-48 | Script de solo lectura con la SQL del endpoint | 28 celdas día × sección que suman los 1012 registros. Filtro `SECUNDARIA`: 16 celdas. Rango sin datos: 0 |
| Build y pruebas backend | `npm run build`, `npm test` | OK; 16 de 16 (la ruta nueva figura en la prueba de 401 sin sesión) |
| Frontend | `npx tsc --noEmit -p .`, `npm run lint`, `npm run build` | OK; lint 0 errores, 1 aviso previo (`app/layout.tsx`) |
| PrimeReact Guardian | `audit_primereact.py frontend` | 0 errores, 0 avisos (la vista usa los componentes shadcn existentes) |
| Scanner | `scan-mocks.mjs .` | 84 hallazgos, igual que antes; los 6 críticos son los falsos positivos conocidos |
| Chaos Test | `next dev` en el puerto 3006, backend apagado, sesión simulada SUPERADMIN, API real | La cuadrícula llama a `/api/v1/analytics/attendance/daily-heatmap?desde=2026-10-25&hasta=2026-11-23` y muestra "Servicio temporalmente no disponible" con Reintentar, 0 celdas |
| Simulación | Mismo entorno, fuente "Simulación frontend" | 7 secciones × 21 días hábiles. El filtro de nivel funciona. Un rango invertido deshabilita "Consultar" con su mensaje. A 375 px la página no se desplaza en horizontal |

## No ejecutado

- **Prueba por HTTP con una sesión real:** ni la respuesta 403 de las lecturas analíticas ni el endpoint de RF-48. El backend no se levantó con credenciales.
- **Lo que sí se verificó en su lugar:**
  - la SQL del endpoint, con el rol real del backend;
  - el middleware `requirePermission`, que ya usa `grades.routes.ts`.
