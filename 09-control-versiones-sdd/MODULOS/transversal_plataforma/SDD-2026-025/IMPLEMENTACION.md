# Implementación — `SDD-2026-025`

## Archivos afectados

| Archivo | Cambio |
|---|---|
| `database/migrations/20261122000200_s1_cerrar_acceso_anonimo_supabase.sql` | Nuevo: retira permisos de `anon`/`authenticated` en `public` (también los futuros) y la ejecución por `PUBLIC` de 3 funciones `SECURITY DEFINER` ajenas |
| `database/README.md` | Tabla de migraciones completa (18) y nota sobre Supabase |
| `docs/requirements/estado-real-rf-2026-11-22.md` | Nuevo: estado real de los 89 RF; sección de BD actualizada tras esta fase |

## Cambios en la BD de pruebas (Supabase)

- Aplicada `20261122000100_s2_s5_cierre_brechas` (`SDD-2026-014`): `asistencias_docentes` con RLS, `tenant_id` + RLS en `expedientes_movimientos` y `expedientes_adjuntos`, `vm_asistencia_mensual` detrás de `v_asistencia_mensual`.
- Aplicada `20261122000200_s1_cerrar_acceso_anonimo_supabase`.
- Ambas registradas en `pgmigrations` en la misma transacción. Al aplicarse desde el conector de Supabase quedan también en `supabase_migrations`.

## Decisiones

- **No se eliminan objetos ajenos** (`gdpr_hard_delete`, esquemas `booking`, `chat`, etc.): solo se retira la ejecución. Borrarlos es decisión del dueño del proyecto Supabase.
- **El bloque es condicional** a la existencia de `anon`/`authenticated`, para que la migración funcione igual en Docker y PGlite.
- **`service_role` no se toca**: su clave es secreta y la usa el panel de Supabase.

## Referencias Git

Base `7bac134c` (`sebas`). Sin commit: pendiente de confirmación explícita.
