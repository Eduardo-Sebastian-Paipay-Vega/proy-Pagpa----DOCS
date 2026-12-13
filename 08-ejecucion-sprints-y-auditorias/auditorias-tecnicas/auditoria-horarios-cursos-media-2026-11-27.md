# Auditoría e Integración Operativa: Docente – Cursos – Salones – Horarios – Portal Web – Media Storage

**Identificador:** `SDD-2026-057` *(Ref. solicitud `SDD-2026-053`)*  
**Fecha:** 27 de noviembre de 2026  
**Alcance:** PostgreSQL 16 (`database/migrations/`), Cloudflare D1/Worker (`backend/src/worker/`), Express (`backend/src/routes/`), Next.js 16 (`frontend/`).

---

## 1. Fase 0: Resumen de Auditoría Previa

1. **Gestión de Cursos y Carga Académica (`RF-07`, `RF-17`, `RF-18`, `RF-36`):**
   - `backend/src/routes/curriculum.routes.ts` y `worker/routes/curriculum.ts` ya exponían `GET /courses` y `POST /teaching-loads`, pero carecían de pantalla de administración dedicada para crear/editar cursos y competencias CNEB (`horas_semanales`, `grado`, `orden`, `activo`), eliminar asignaciones en `carga_lectiva` y visualizar en tiempo real las horas semanales por docente.
   - En Squad 3 (`calificaciones.service.ts` y `useGradebookWorkspace.ts`), el selector de cursos mostraba todos los cursos sin filtrar por el nivel del salón seleccionado ni por `carga_lectiva` asignada.
2. **Horarios Escolares y Conteo de Horas (`RF-32`–`RF-35`):**
   - Existía `asistencias_docentes` en `database/migrations/20261122000100_s2_s5_cierre_brechas.sql`, pero `kiosco-staff.service.ts` lanzaba `501 TEACHER_SHIFTS_ENDPOINT_MISSING` y no existían tablas `bloques_horarios` ni `horarios_clase`, ni vistas `/intranet/horarios` o `/institucional/horarios`.
3. **Plana Docente y Subida Real de Imágenes (`Storage`):**
   - Solo `credentials.routes.ts` (`credential-storage.service.ts`) validaba firma binaria JPG/PNG/WebP hacia Supabase Storage / R2. `MyProfilePanel.tsx`, `UsersDirectoryPanel.tsx` y `PortalDifusionPanel.tsx` carecían de subida real de imágenes (pedían URL manual o no permitían foto), y no existía tabla `perfiles_docentes` ni vista pública `/institucional/plana-docente`.

---

## 2. Fase 1: Arquitectura e Implementación Dual

### 2.1 Base de Datos (`20261127000300_horarios_plana_docente_storage.sql` + D1)
- Extensión de `cursos` (`grado`, `horas_semanales`, `orden`).
- Nuevas tablas con `tenant_id NOT NULL`, índices multi-tenant y políticas RLS `AS RESTRICTIVE`:
  - `bloques_horarios`: definición de bloques lectivos y recreos por `nivel` y `turno`.
  - `horarios_clase`: matriz semanal (`dia_semana 1..5`, `bloque_id`, `seccion_id`, `curso_id`, `docente_id`, `aula_fisica`, `publicado`) con restricciones únicas `uq_horarios_seccion_slot` y `uq_horarios_docente_slot` (`409 SCHEDULE_CONFLICT`).
  - `perfiles_docentes`: `especialidad`, `grado_academico`, `biografia_corta`, `foto_url`, `visible_en_portal`.
  - `archivos_media`: trazabilidad de archivos subidos (`avatars`, `teachers`, `news`, `credentials`).
- RLS en `asistencias_docentes` y regeneración D1 (`database/d1/migrations/` + `docs/bd/db-schema.json` con `83` tablas).

### 2.2 Backend Dual (Express + Cloudflare Worker)
- **`/api/v1/curriculum/*`:** CRUD completo de cursos (`GET`, `POST`, `PATCH /courses`, competencias `PATCH`/`DELETE`), asignación N:M en `carga_lectiva` con bloqueo de doble titular y `DELETE /teaching-loads/:id`.
- **`/api/v1/schedules/*`:** `GET/POST/PATCH /blocks`, `POST /blocks/seed-defaults`, `GET/POST/PATCH/DELETE /` con detección de cruces `409 SCHEDULE_CONFLICT` (salón y docente) y `POST /publish` para visibilidad en portal público.
- **`/api/v1/attendance/teacher-shifts`:** `GET/POST/PATCH` conectado a `asistencias_docentes` + `resumenPlanillaHoraria` (horas programadas semanales/jornada vs. ejecutadas, tardanzas, permisos y faltas; **sin cálculo salarial ni nómina financiera**, respetando `limites_y_alcance_proyecto.md`).
- **`/api/v1/users/:id/teacher-profile`, `/api/v1/public/teachers`, `/api/v1/public/schedules`:** gestión y publicación segura de Plana Docente y Horarios Públicos (sin DNI ni datos de contacto).
- **`/api/v1/media/upload` y `/api/v1/public/media/:tenantId/:categoria/:fileName`:** subida centralizada (límite `3 MB`, validación binaria JPG/PNG/WebP, nombres UUID, almacenamiento en Supabase/R2 con respaldo local `.local-media/`).

### 2.3 Frontend (Intranet + Portal Público)
- **Intranet:**
  - `/intranet/administracion/cursos` (`CurriculumCoursesMatrixPanel.tsx`): CRUD de cursos/competencias CNEB y Matriz N:M con contador de horas semanales en tiempo real.
  - `/intranet/horarios` (`HorariosEscolaresPanel.tsx`): Constructor semanal con detección `409`, *Mi Horario* docente (impresión/CSV) y horario de salón para alumnos/apoderados.
  - `JornadaDocentePanel.tsx`: conectado a `/attendance/teacher-shifts` con tabla **Planilla Horaria y Conteo de Horas Pedagógicas** exportable a CSV/Excel.
  - `useGradebookWorkspace.ts` + `calificaciones.service.ts`: filtrado automático de cursos según `nivel` del salón y `carga_lectiva`.
  - `ImageUploadDropzone` + `AvatarImage` integrados en `MyProfilePanel.tsx`, `UsersDirectoryPanel.tsx` y `PortalDifusionPanel.tsx`.
- **Portal Web Público:**
  - `/institucional/horarios` (`HorariosPublicView.tsx`) y `/institucional/plana-docente` (`PlanaDocenteView.tsx`), enlazados en `Navbar.tsx`, `Footer.tsx`, `sitemap.ts` y `tests/seo/seo.test.mjs`.

---

## 3. Fase 2: Resultados Reales de Verificación

| Suite / Comando | Resultado Real Observado |
| :--- | :--- |
| `node packages/contracts/scripts/check-inventory.mjs` | **OK** (`49 paths y 61 operaciones preservados`) |
| `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend` | **OK** (`0 error(es), 0 aviso(s)`) |
| `cd database && npm test` (incluye `horarios-cursos-media-e2e.test.mjs`) | **OK** (`83/83` pruebas aprobadas, `0` fallos, `0` omitidas) |
| `cd backend && npm run lint && npm run build && npm run worker:check && npm test` (incluye `horarios-cursos-media.test.cjs`) | **OK** (`0` errores lint/TS/worker, `26/26` pruebas aprobadas) |
| `cd frontend && npm run lint && npm run build` | **OK** (`0` errores lint/TS, `79/79` rutas compiladas) |
| `node --test tests/seo/seo.test.mjs` | **OK** (`13/13` pruebas aprobadas, `0` fallos) |
