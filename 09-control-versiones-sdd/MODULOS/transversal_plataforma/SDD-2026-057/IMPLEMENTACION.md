# Implementación — `SDD-2026-057` *(Ref. `SDD-2026-053`)*

## Archivos Creados y Modificados

- **Base de Datos y Esquema:**
  - `database/migrations/20261127000300_horarios_plana_docente_storage.sql`
  - `database/d1/migrations/core/*`, `database/d1/migrations/audit/*` (regenerados vía `pg-schema-to-d1.mjs`)
  - `docs/bd/db-schema.json` (`83` tablas)
  - `.gitignore` (`.local-media/`)
- **Backend Express + Cloudflare Worker:**
  - `backend/src/routes/{curriculum,schedules,media,portal,users,attendance}.routes.ts`
  - `backend/src/services/media-storage.service.ts`
  - `backend/src/worker/routes/{curriculum,schedules,media,portal,users,attendance}.ts`
  - `backend/src/worker/services/media-storage.ts`
  - `backend/src/app.ts`, `backend/src/worker/index.ts`
- **Frontend Intranet y Portal:**
  - `frontend/components/ui/{avatar.tsx,image-upload-dropzone.tsx}`
  - `frontend/modules/squads/squad_1_core/{types/admin-users.types.ts,services/admin-users.service.ts,components/MyProfilePanel.tsx,components/UsersDirectoryPanel.tsx,components/CurriculumCoursesMatrixPanel.tsx}`
  - `frontend/app/(intranet)/intranet/administracion/cursos/page.tsx`
  - `frontend/modules/squads/squad_2_asistencia/{types/kiosco-staff.types.ts,services/kiosco-staff.service.ts,components/JornadaDocentePanel.tsx,components/HorariosEscolaresPanel.tsx}`
  - `frontend/app/(intranet)/intranet/horarios/page.tsx`
  - `frontend/modules/squads/squad_3_calificaciones/{types/calificaciones.types.ts,services/calificaciones.service.ts,hooks/useGradebookWorkspace.ts}`
  - `frontend/modules/squads/squad_5_secretaria/components/PortalDifusionPanel.tsx`
  - `frontend/modules/intranet/{config/navigation.config.ts,config/sidebar.config.ts,components/IntranetShell.tsx}`
  - `frontend/modules/landing/{views/HorariosPublicView.tsx,views/PlanaDocenteView.tsx,components/Navbar.tsx,components/Footer.tsx}`
  - `frontend/app/(landing)/institucional/{horarios,plana-docente}/page.tsx`, `frontend/app/sitemap.ts`
- **Pruebas y Documentación:**
  - `database/tests/horarios-cursos-media-e2e.test.mjs`, `backend/tests/horarios-cursos-media.test.cjs`, `tests/seo/seo.test.mjs`
  - `docs/MATRIZ_VISIONES_POR_RUTA.md`, `docs/AUDITORIA_HORARIOS_CURSOS_MEDIA_2026-11-27.md`
