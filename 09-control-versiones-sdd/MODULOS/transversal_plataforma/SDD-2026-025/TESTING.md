# Pruebas — `SDD-2026-025`

Resultados observados el 2026-11-22 en la rama `sebas` (base `7bac134c`, sin commit) y en la BD de pruebas de Supabase.

| Prueba | Comando / método | Resultado |
|---|---|---|
| Migraciones en PGlite | `npm test` en `database/` (carga las 18 migraciones de `migrations/`) | 33 pruebas, 33 correctas |
| Aplicación en Supabase | Conector de Supabase (`apply_migration`, como `postgres`) | Ambas migraciones aplicadas; `pgmigrations` pasa de 16 a 18 filas |
| Tablas accesibles por `anon`/`authenticated` | `has_table_privilege` sobre `public` | Antes: todas. Después: solo `spatial_ref_sys`, `geometry_columns` y `geography_columns` (catálogo de PostGIS, sin datos del sistema) |
| Funciones `SECURITY DEFINER` ejecutables por `anon` | `has_function_privilege` | Antes: 16 del sistema y 3 ajenas. Después: solo `st_estimatedextent` (PostGIS) |
| Privilegios de la aplicación | `has_*_privilege` para `sms_app` y `sms_operator` | Sin cambios: `sms_app` lee `matriculas`, escribe `calificaciones` y `asistencias_docentes`, ejecuta `fn_registrar_auditoria`; `sms_operator` ejecuta `fn_operador_preparar_admin` |
| Lectura del backend | Script de solo lectura con `backend/.env` (`sms_runtime`) fijando `app.tenant_id` | `matriculas` 1010, `calificaciones` 10, `logs_auditoria` 43, `v_asistencia_mensual` 27, `asistencias_docentes` 0, `expedientes_movimientos` 0. Sin tenant no ve filas (RLS activa) |
| Asesor de seguridad de Supabase | `get_advisors` (security) | Errores: de 30 a 1 (`spatial_ref_sys`, PostGIS). Desaparecen `security_definer_view` y los 16 avisos de funciones del sistema |

## No ejecutado

- Pruebas de punta a punta de las pantallas contra Supabase (Fase 4 del plan).
- `npm run build` del backend: no se tocó código del backend.
