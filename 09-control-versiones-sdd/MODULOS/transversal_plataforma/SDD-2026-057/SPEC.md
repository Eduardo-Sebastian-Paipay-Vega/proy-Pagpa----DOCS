# Especificación del Cambio — `SDD-2026-057`

> Ref. solicitud `SDD-2026-053` (se asigna correlativo `SDD-2026-057` para preservar sin sobrescritura los expedientes `SDD-2026-053` a `SDD-2026-056` ya registrados). Integración completa del ecosistema Docente – Cursos – Salones – Horarios – Portal Web – Subida Real de Imágenes (`Storage`) en PostgreSQL 16, Cloudflare Worker/D1, Express y Next.js 16.

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-057` *(Ref. solicitud `SDD-2026-053`)* |
| **Versión objetivo / asociada** | `v1.13.0-horarios-cursos-media` (`MINOR`) |
| **Módulo real** | `transversal_plataforma` (Squads 1, 2, 3, 5 + Base de Datos + Worker D1) |
| **Squad / Responsable** | Transversal / Arquitecto Full-Stack y Coordinador de Integración Operativa |
| **RF / RNF / CU vinculados** | `RF-07`, `RF-17`, `RF-18`, `RF-26`, `RF-32`, `RF-33`, `RF-34`, `RF-35`, `RF-36`, `RF-38`, `RF-71`, `RF-84` |
| **Rama Git de trabajo** | `dev` |
| **Fecha de creación** | `2026-11-27` |
| **Estado** | `En ejecución` |
| **Registro urgente posterior** | `No` |

---

## 2. Problema o Necesidad (Por qué se modifica)

La auditoría previa de Fase 0 identificó tres brechas operativas de integración:
1. **Cursos y Carga Académica (`RF-07`, `RF-17`, `RF-18`, `RF-36`):** Aunque existen las tablas `cursos`, `competencias`, `plan_estudios` y `carga_lectiva`, faltan `PATCH /api/v1/curriculum/courses/:courseId`, gestión completa de competencias, eliminación controlada de carga lectiva, pantalla CRUD en Intranet (`/intranet/administracion/cursos`) y filtrado contextual en la Planilla Modo Excel según `nivel` y `carga_lectiva`.
2. **Horarios Escolares, Jornada Docente y Portal Público (`RF-32` al `RF-35`, `RF-71`):** No existen las tablas `bloques_horarios` ni `horarios_clase`, ni endpoints `/api/v1/schedules/*`, `/api/v1/attendance/teacher-shifts`, `/api/v1/public/schedules`, `/api/v1/public/teachers`, ni las vistas `/intranet/horarios`, `/institucional/horarios` y `/institucional/plana-docente`.
3. **Subida Real de Imágenes (`Storage`):** Solo credenciales QR (`POST /api/v1/credentials/photo`) tenía subida real; `/intranet/perfil`, `/intranet/administracion/usuarios` y `/intranet/secretaria/portal` pedían URLs manuales de texto.

---

## 3. Objetivo y Alcance (Qué cambiará)

- **Objetivo:** Integrar de punta a punta el CRUD de cursos y matriz N:M de carga académica, el motor de horarios escolares con detección de cruces (`409 SCHEDULE_CONFLICT`), la planilla horaria pedagógica docente (sin cálculos salariales), el perfil público de plana docente, y el servicio unificado de subida de imágenes (`POST /api/v1/media/upload`) en PostgreSQL 16, Cloudflare Worker/D1, Express y Next.js.
- **Fuera del alcance:** Cálculos salariales, pagos o nóminas financieras (`limites_y_alcance_proyecto.md`), modificación de contratos OpenAPI versionados en `packages/contracts/openapi/paths/` o alteración de migraciones históricas.

---

## 4. Criterios de Aceptación

1. **CA-01:** CRUD completo de cursos/competencias y matriz N:M de carga lectiva conectada a la Planilla Modo Excel (`fn_rls_docente_edita_curso`).
2. **CA-02:** Constructor y consulta de horarios por visión (Admin, Docente, Apoderado, Alumno) con bloqueo `409 SCHEDULE_CONFLICT` ante cruces de docente o sección, más publicación web en `/institucional/horarios`.
3. **CA-03:** Planilla horaria pedagógica en `/intranet/docentes/jornada` conectada a `/api/v1/attendance/teacher-shifts` (sin cálculos salariales) y Plana Docente pública en `/institucional/plana-docente`.
4. **CA-04:** Servicio unificado `POST /api/v1/media/upload` (JPEG/PNG/WebP <= 3 MB por firma binaria) integrado mediante `ImageUploadDropzone` en Perfil, Usuarios y Noticias.
5. **CA-05:** `check-inventory.mjs`, `database npm test`, `backend lint/build/worker:check/test`, `audit_primereact.py`, `frontend lint/build` y `tests/seo/seo.test.mjs` con `0 errores`.
