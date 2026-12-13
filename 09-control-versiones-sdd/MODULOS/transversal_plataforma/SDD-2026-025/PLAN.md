# Plan — `SDD-2026-025`

## Enfoque

1. Revisar en Supabase quién posee los objetos (`postgres`), los privilegios por defecto (`postgres` y `supabase_admin` conceden a `anon`/`authenticated`) y qué funciones son `SECURITY DEFINER`.
2. Confirmar que ningún código usa la API REST de Supabase: el backend usa `pg` con `sms_runtime`; el frontend solo conoce `NEXT_PUBLIC_CORE_API_URL`.
3. Migración nueva, condicionada a que existan los roles de Supabase:
   - `REVOKE ALL` sobre tablas, secuencias y funciones de `public` para `anon` y `authenticated`;
   - `ALTER DEFAULT PRIVILEGES FOR ROLE postgres` para que los objetos futuros no los reciban;
   - `REVOKE ... FROM PUBLIC` solo en las tres funciones `SECURITY DEFINER` ajenas, sin eliminarlas.
4. Probar todas las migraciones en PGlite (`npm test` en `database/`).
5. Aplicar en Supabase, en orden, la migración pendiente y la nueva, registrando cada una en `pgmigrations` en la misma transacción.

## Dependencias

- Migraciones `20261022*` a `20261116*` ya aplicadas.
- Roles `sms_app`, `sms_runtime`, `sms_operator` existentes.

## Riesgos

| Riesgo | Mitigación |
|---|---|
| Romper un consumidor que use la API REST de Supabase | Se verificó que no hay ninguno en `backend/` ni `frontend/` |
| `sms_app` dependiera de permisos de `PUBLIC` en funciones ajenas | `grep` sin usos de `gdpr_hard_delete`, `current_tenant_id` ni `current_user_id` |
| Aplicar con un cliente distinto de `node-pg-migrate` deje `pgmigrations` desfasada | Cada aplicación inserta su fila en `pgmigrations` en la misma transacción |

## Reversión segura

- Código: `git revert` del commit que agrega la migración.
- BD: `GRANT` explícito a `anon`/`authenticated` de lo que se necesite (no se recomienda) y borrar la fila de `pgmigrations`. La migración `20261122000100` es aditiva; revertirla exige `DROP` de `asistencias_docentes`, `vm_asistencia_mensual`, `v_asistencia_mensual` y de las columnas `tenant_id` de expedientes, con confirmación del líder.
