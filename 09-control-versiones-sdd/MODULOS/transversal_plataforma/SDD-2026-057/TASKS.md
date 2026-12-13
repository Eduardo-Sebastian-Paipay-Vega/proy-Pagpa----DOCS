# Tareas — `SDD-2026-057` *(Ref. `SDD-2026-053`)*

- [x] Fase 0: Auditoría previa de Cursos/Notas, Horarios/Jornada y Media Storage.
- [x] Fase 1.1: Migración PostgreSQL (`20261127000300_horarios_plana_docente_storage.sql`) + D1 (`83` tablas).
- [x] Fase 1.2: Backend Dual Express + Worker (`/curriculum/*`, `/schedules/*`, `/attendance/teacher-shifts`, `/users/:id/teacher-profile`, `/public/schedules`, `/public/teachers`, `/media/upload`).
- [x] Fase 1.3: Frontend Intranet (`/intranet/administracion/cursos`, `/intranet/horarios`, `JornadaDocentePanel`, filtro en Squad 3, `ImageUploadDropzone` + `AvatarImage` en Perfil/Usuarios/Portal).
- [x] Fase 1.4: Portal Público (`/institucional/horarios`, `/institucional/plana-docente`, `Navbar`, `Footer`, `sitemap.ts`).
- [x] Fase 2: Pruebas E2E (`horarios-cursos-media-e2e.test.mjs`, `horarios-cursos-media.test.cjs`), regresiones (`database`, `backend`, `frontend`, `seo`, `check-inventory`, `audit_primereact`) y cierre SDD.
