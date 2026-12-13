# Tareas — `SDD-2026-014`

- [x] Auditoría previa: referencias a `backend/squad_3_calificaciones/` y `hola pericola/`, último timestamp de migración, patrón RLS y auditoría.
- [x] Decisión: no borrar `backend/squad_3_calificaciones/` ni `hola pericola/` (tienen referencias) → queda para confirmación del responsable.
- [x] Migración `20261122000100_s2_s5_cierre_brechas.sql`.
- [x] `types/portal-difusion.types.ts`, `services/portal-difusion.service.ts`, `components/PortalDifusionPanel.tsx`.
- [x] Ruta `app/(intranet)/intranet/secretaria/portal/page.tsx` y export en `modules/squads/index.ts`.
- [x] Pestaña "Portal web" en `SQUAD5_ROUTES` y entrada `squad5-portal` en `hub.mock.ts`.
- [x] Comprobación de rutas antiguas y de los `href` del hub.
- [x] Verificación: `database npm test`, backend build, `tsc`, lint, auditor y navegador.
- [ ] Endpoints de asistencia docente y lectura de `v_asistencia_mensual` (pendiente; otro expediente).
- [ ] Aplicar la migración en Supabase (pendiente; requiere autorización).
