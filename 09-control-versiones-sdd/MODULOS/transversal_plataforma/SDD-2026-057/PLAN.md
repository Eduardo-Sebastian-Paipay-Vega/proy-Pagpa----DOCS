# Plan de Ejecución — `SDD-2026-057`

## 1. Estrategia por Capas
1. **Base de Datos (`database/`):** Migración aditiva `20261127000300_horarios_plana_docente_storage.sql` con `cursos` extendido, `bloques_horarios`, `horarios_clase` (índices anti-cruce y políticas `AS RESTRICTIVE`), `perfiles_docentes`, `archivos_media`, RLS restrictivo en `asistencias_docentes`, regeneración D1 (`pg-schema-to-d1.mjs`) y actualización de `docs/bd/db-schema.json`.
2. **Backend Dual (`backend/src/`):** Paridad total Express + Cloudflare Worker en `curriculum`, `schedules`, `attendance` (`teacher-shifts`), `users` (`teacher-profile`), `portal` (`public/schedules`, `public/teachers`) y `media` (`POST /upload`, `GET /public/media/...`).
3. **Frontend (`frontend/`):** `AvatarImage`, `ImageUploadDropzone`, `/intranet/administracion/cursos`, `/intranet/horarios`, actualización de `JornadaDocentePanel.tsx`, `MyProfilePanel.tsx`, `UsersDirectoryPanel.tsx`, `PortalDifusionPanel.tsx`, `useGradebookWorkspace.ts`, y rutas públicas `/institucional/horarios` y `/institucional/plana-docente`.
4. **Verificación y Documentación:** Pruebas E2E en `database/tests/` y `backend/tests/`, baterías completas de regresión y actualización de `docs/MATRIZ_VISIONES_POR_RUTA.md` + `docs/AUDITORIA_HORARIOS_CURSOS_MEDIA_2026-11-27.md`.

## 2. Riesgos y Mitigación
- **Paridad Worker ↔ D1:** `d1-tenant-isolation.test.mjs` prohíbe `.DB.prepare()` directo y exige `tenant_id NOT NULL` + índice en toda tabla listada en `docs/bd/db-schema.json`. Se usará exclusivamente `TenantDb` y se validará ejecutando `database npm test`.
- **SEO CI (`tests/seo/seo.test.mjs`):** Las nuevas rutas públicas `/institucional/horarios` y `/institucional/plana-docente` deben figurar en `sitemap.ts` y contar con `buildPublicMetadata` único y `EducationalOrganization` JSON-LD.

## 3. Estrategia de Reversión en Git
- Reversión selectiva no destructiva mediante `git restore --source <commit_previo> -- <rutas>` o `git revert <commit_final>` sin reescribir historial.
