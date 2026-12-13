# Tareas — `SDD-2026-025`

- [x] Inventario de privilegios de `anon`/`authenticated`, dueños y funciones `SECURITY DEFINER` en Supabase.
- [x] Confirmar que ningún código usa la API REST de Supabase.
- [x] Escribir `database/migrations/20261122000200_s1_cerrar_acceso_anonimo_supabase.sql`.
- [x] `npm test` en `database/` (PGlite, 18 migraciones).
- [x] Aplicar `20261122000100_s2_s5_cierre_brechas` en Supabase.
- [x] Aplicar `20261122000200_s1_cerrar_acceso_anonimo_supabase` en Supabase.
- [x] Verificar privilegios, lectura del backend y asesor de seguridad.
- [x] Actualizar `database/README.md` y `docs/requirements/estado-real-rf-2026-11-22.md`.
- [ ] RLS y `tenant_id` en las 12 tablas antiguas (Fase 3 del plan de producción).
- [ ] `search_path` fijo en funciones del sistema (aviso WARN del asesor).
- [ ] Commit (solo con confirmación del líder).
