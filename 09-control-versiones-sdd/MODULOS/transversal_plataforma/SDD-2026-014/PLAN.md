# Plan — `SDD-2026-014`

## Dependencias
- Línea base `20261022000000_baseline_consolidado.sql`: `expedientes_*`, `asistencias_alumnos`, `matriculas`.
- Núcleo:
  - `20261022010300_s2_nucleo_estructura_academica.sql`: `carga_lectiva` y FK compuestas;
  - `20261022010400_s1_nucleo_auditoria.sql`: `fn_registrar_auditoria`;
  - `20261022010500_s1_rls_y_permisos.sql`: patrón RLS, `ALTER DEFAULT PRIVILEGES` a `sms_app`, patrón `vm_*` + vista filtrada.
- Backend `portal.routes.ts`: GET/POST `/announcements` y `/news` con `requireRoles(['SUPERADMIN','DIRECTIVO','SECRETARIA','COORDINADOR_ACADEMICO'])`.

## Riesgos
| Riesgo | Mitigación |
|---|---|
| Añadir `tenant_id NOT NULL` rompe los `INSERT` del backend en `expedientes_movimientos` | Backfill desde el expediente + `DEFAULT app_tenant_id()`; el backend opera dentro de `withTenant` |
| `vm_asistencia_mensual` queda legible por `sms_app` (privilegios por defecto) | `REVOKE ALL` + vista `security_barrier` filtrada por tenant |
| `FORCE ROW LEVEL SECURITY` afecta al dueño de la tabla | Solo se aplica a la tabla nueva; `sms_app` no es dueño (prueba "sms_app no es dueño de nada") |
| La API rechaza el formulario con un 400 genérico | La validación del cliente replica el zod del backend |

## Pruebas previstas
- `database`: `npm test` (PGlite aplica todas las migraciones y valida RLS).
- `backend`: `npm run build`.
- `frontend`: `npx tsc --noEmit`, `npm run lint`, auditor PrimeReact y recorrido en el navegador.

## Reversión
Ver `IMPLEMENTACION.md`.
