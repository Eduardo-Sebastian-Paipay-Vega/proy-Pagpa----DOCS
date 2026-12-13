# Especificación del Cambio — `SDD-2026-025`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-025` |
| **Versión objetivo / asociada** | `Sin liberar / v0.1.0` (`PATCH`) |
| **Módulo real** | `transversal_plataforma` (`database/migrations/`, BD de pruebas en Supabase) |
| **Squad / Responsable** | Transversal (Squad 1, M12) / Agente (Claude Code) a pedido del líder |
| **RF / RNF / CU vinculados** | `RF-65`, `RF-68` (CU-AUD-01, CU-AUD-04); habilita `RF-32`–`RF-35`, `RF-48` y `RF-86` (tablas de `SDD-2026-014`) |
| **Rama Git de trabajo** | `sebas` |
| **Fecha de creación** | `2026-11-22` |
| **Estado** | `Verificado` (ver `TESTING.md`) |
| **Registro urgente posterior** | `No` |
| **Origen** | Auditoría de preparación para producción del 2026-11-22 ([`docs/requirements/estado-real-rf-2026-11-22.md`](../../../../02-ingenieria-requisitos/trazabilidad/estado-real-rf-2026-11-22.md)) — Fase 1 |

## 2. Problema o Necesidad

En la BD de Supabase usada para pruebas:

1. Los roles `anon` y `authenticated` de Supabase tenían permisos explícitos sobre todo el esquema `public`. Con la clave pública del proyecto (`/rest/v1` y GraphQL) se podía:
   - leer y escribir las 12 tablas sin RLS (`calificaciones`, `asistencias_alumnos`, `carnes_escolares`, `evaluaciones`, `expedientes_movimientos`, `expedientes_adjuntos`, entre otras);
   - leer las particiones `logs_auditoria_AAAA_MM` consultándolas directamente, porque las particiones no heredan la RLS de la tabla padre;
   - ejecutar 16 funciones `SECURITY DEFINER`, entre ellas `fn_operador_preparar_admin` y `fn_operador_configurar`.
2. Los `REVOKE ... FROM PUBLIC` de las migraciones no quitan esos permisos explícitos.
3. Había en `public` tres funciones `SECURITY DEFINER` ajenas al sistema (`gdpr_hard_delete`, `current_tenant_id`, `current_user_id`) ejecutables por cualquier rol mediante `PUBLIC`.
4. La migración `20261122000100_s2_s5_cierre_brechas` (`SDD-2026-014`) estaba en el repositorio pero no aplicada.

## 3. Objetivo y Alcance

- **Objetivo:** que nadie fuera del backend pueda leer, escribir ni ejecutar nada del sistema con la clave pública de Supabase, y que la BD de pruebas tenga todas las migraciones del repositorio.
- **Dentro del alcance:** la migración nueva `20261122000200_s1_cerrar_acceso_anonimo_supabase.sql` y la aplicación de las dos migraciones en Supabase.
- **Fuera del alcance:**
  - RLS y `tenant_id` en las 12 tablas antiguas: el rol de la aplicación (`sms_app`) aún las ve sin filtro de institución (brecha frente a ADR-003; hoy hay una sola institución).
  - `search_path` fijo en las funciones y extensiones en `public` (avisos del asesor de nivel WARN).
  - Esquemas ajenos y vacíos del proyecto Supabase (`booking`, `chat`, `geo`, `iam`, …): no se tocan.

## 4. Criterios de aceptación

1. `anon` y `authenticated` no tienen permisos sobre tablas, vistas, secuencias ni funciones del sistema en `public`.
2. Las funciones `SECURITY DEFINER` del sistema no son ejecutables por `anon`.
3. El backend (`sms_runtime`) sigue leyendo con normalidad por institución.
4. `pgmigrations` registra las 18 migraciones.
5. La migración no falla en PostgreSQL sin Supabase (pruebas PGlite de `database/`).
