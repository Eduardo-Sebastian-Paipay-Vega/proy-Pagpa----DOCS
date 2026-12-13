# Catálogo Completo de Rutas, Endpoints y Errores — Planteles de Aplicación Guamán Poma de Ayala — UNSCH

Fuente única de verdad generada desde `docs/arquitectura/routes-map.json`. Última actualización: **2026-12-13**.

---

## 1. Arquitectura de Servicios y Flujo

```mermaid
flowchart LR
    subgraph FE["Frontend"]
        FE_PUB["Portal Público (landing)"]
        FE_APP["Sistema Interno (RBAC)"]
        FE_SYS["Pantallas de Error y Estado"]
    end
    subgraph BE["Backend y Tiempo Real"]
        BE_API["API REST (Express)"]
    end
    subgraph DB["Persistencia"]
        DB_1[("Cloudflare D1")]
    end
    FE --> BE
    BE --> DB
```

---

## 2. Rutas del Frontend

### 2.1. Portal Público / Landing
| Ruta URL | Módulo | RF | Roles RBAC | Estado | Archivo | Propósito |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| `/` | portal-publico | — | publico | IMPLEMENTED | `frontend/app/(landing)/page.tsx` | Inicio del portal público |
| `/niveles` | portal-publico | — | publico | IMPLEMENTED | `frontend/app/(landing)/niveles/page.tsx` | Página pública /niveles |
| `/admision` | portal-publico | — | publico | IMPLEMENTED | `frontend/app/(landing)/admision/page.tsx` | Página pública /admision |
| `/servicios` | portal-publico | — | publico | IMPLEMENTED | `frontend/app/(landing)/servicios/page.tsx` | Página pública /servicios |
| `/por-que-elegirnos` | portal-publico | — | publico | IMPLEMENTED | `frontend/app/(landing)/por-que-elegirnos/page.tsx` | Página pública /por-que-elegirnos |
| `/noticias` | portal-publico | — | publico | IMPLEMENTED | `frontend/app/(landing)/noticias/page.tsx` | Página pública /noticias |
| `/proyecto` | portal-publico | RF-71 | publico | IMPLEMENTED | `frontend/app/(landing)/proyecto/page.tsx` | Página pública /proyecto (visión general del proyecto digital IS-480) |
| `/proyecto/intranet` | portal-publico | RF-71 | publico | IMPLEMENTED | `frontend/app/(landing)/proyecto/intranet/page.tsx` | Página pública /proyecto/intranet (desarrollo de la intranet escolar) |
| `/proyecto/app-asistencias` | portal-publico | RF-71 | publico | IMPLEMENTED | `frontend/app/(landing)/proyecto/app-asistencias/page.tsx` | Página pública /proyecto/app-asistencias (hoja de ruta Fase 3) |
| `/proyecto/equipo` | portal-publico | RF-71 | publico | IMPLEMENTED | `frontend/app/(landing)/proyecto/equipo/page.tsx` | Página pública /proyecto/equipo (5 squads SSU IS-480) |
| `/testimonios` | portal-publico | — | publico | IMPLEMENTED | `frontend/app/(landing)/testimonios/page.tsx` | Página pública /testimonios |
| `/contacto` | portal-publico | — | publico | IMPLEMENTED | `frontend/app/(landing)/contacto/page.tsx` | Página pública /contacto |
| `/noticias/[slug]` | portal-publico | — | publico | IMPLEMENTED | `frontend/app/(landing)/noticias/[slug]/page.tsx` | Detalle de noticia (SSR, indexable; 404 real si el slug no existe — SDD-2026-043) |
| `/tramites/consulta` | portal-publico | — | publico | IMPLEMENTED | `frontend/app/(landing)/tramites/consulta/page.tsx` | Consulta de trámite de Mesa de Partes. Pública pero noindex + no-referrer (SDD-2026-042) |
| `/verificar` | portal-publico | RF-60 | publico | IMPLEMENTED | `frontend/app/(landing)/verificar/page.tsx` | Verificador público de documentos. Pública pero noindex + no-referrer (SDD-2026-042) |
| `/verificar/[token]` | portal-publico | RF-60 | publico | IMPLEMENTED | `frontend/app/(landing)/verificar/[token]/page.tsx` | Resultado de verificación por token QR. Pública pero noindex + no-referrer (SDD-2026-042) |
| `/verificar/credencial/[codigo]` | portal-publico | RF-60 | publico | IMPLEMENTED | `frontend/app/(landing)/verificar/credencial/[codigo]/page.tsx` | Verificación de credencial. Pública pero noindex + no-referrer (SDD-2026-042) |
| `/institucional/horarios` | portal-publico | — | publico | IMPLEMENTED | `frontend/app/(landing)/institucional/horarios/page.tsx` | — |
| `/institucional/plana-docente` | portal-publico | — | publico | IMPLEMENTED | `frontend/app/(landing)/institucional/plana-docente/page.tsx` | — |

### 2.2. Autenticación y Activación
| Ruta URL | Módulo | RF | Roles RBAC | Estado | Archivo | Propósito |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| `/login` | autenticacion | RF-01 | publico | IMPLEMENTED | `frontend/app/(intranet)/login/page.tsx` | Inicio de sesión |
| `/activar-apoderado` | activar-apoderado | — | publico | IMPLEMENTED | `frontend/app/(intranet)/activar-apoderado/page.tsx` | — |
| `/activar-cuenta` | activar-cuenta | — | publico | IMPLEMENTED | `frontend/app/(intranet)/activar-cuenta/page.tsx` | — |
| `/recuperar-clave` | recuperar-clave | — | publico | IMPLEMENTED | `frontend/app/(intranet)/recuperar-clave/page.tsx` | — |
| `/restablecer-clave` | restablecer-clave | — | publico | IMPLEMENTED | `frontend/app/(intranet)/restablecer-clave/page.tsx` | — |

### 2.3. Terminales Especiales (Kiosco / Offline)
| Ruta URL | Módulo | RF | Roles RBAC | Estado | Archivo | Propósito |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| `/kiosco` | kiosco | — | — | IMPLEMENTED | `frontend/app/kiosco/page.tsx` | — |

### 2.4. Sistema Interno (por Módulo y RBAC)
| Ruta URL | Módulo | RF | Roles RBAC | Estado | Archivo | Propósito |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| `/intranet` | intranet | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/page.tsx` | — |
| `/intranet/administracion` | administracion | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/administracion/page.tsx` | — |
| `/intranet/administracion/anio-escolar` | administracion | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/administracion/anio-escolar/page.tsx` | — |
| `/intranet/administracion/apoderados` | administracion | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/administracion/apoderados/page.tsx` | — |
| `/intranet/administracion/escalas` | administracion | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/administracion/escalas/page.tsx` | — |
| `/intranet/administracion/roles` | administracion | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/administracion/roles/page.tsx` | — |
| `/intranet/administracion/usuarios` | administracion | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/administracion/usuarios/page.tsx` | — |
| `/intranet/analitica` | analitica | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/analitica/page.tsx` | — |
| `/intranet/analitica/desercion` | analitica | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/analitica/desercion/page.tsx` | — |
| `/intranet/analitica/estudiante/[id]/360` | analitica | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/analitica/estudiante/[id]/360/page.tsx` | — |
| `/intranet/analitica/impacto-ssu` | analitica | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/analitica/impacto-ssu/page.tsx` | — |
| `/intranet/analitica/mapas-calor` | analitica | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/analitica/mapas-calor/page.tsx` | — |
| `/intranet/analitica/tablero-directivo` | analitica | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/analitica/tablero-directivo/page.tsx` | — |
| `/intranet/asistencia` | asistencia | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/asistencia/page.tsx` | — |
| `/intranet/asistencia/aula` | asistencia | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/asistencia/aula/page.tsx` | — |
| `/intranet/asistencia/carnes` | asistencia | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/asistencia/carnes/page.tsx` | — |
| `/intranet/asistencia/justificaciones` | asistencia | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/asistencia/justificaciones/page.tsx` | — |
| `/intranet/auditoria` | auditoria | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/auditoria/page.tsx` | — |
| `/intranet/calificaciones` | calificaciones | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/calificaciones/page.tsx` | — |
| `/intranet/calificaciones/actividades` | calificaciones | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/calificaciones/actividades/page.tsx` | — |
| `/intranet/calificaciones/conclusiones` | calificaciones | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/calificaciones/conclusiones/page.tsx` | — |
| `/intranet/calificaciones/planilla` | calificaciones | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/calificaciones/planilla/page.tsx` | — |
| `/intranet/calificaciones/rectificaciones` | calificaciones | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/calificaciones/rectificaciones/page.tsx` | — |
| `/intranet/citas` | citas | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/citas/page.tsx` | — |
| `/intranet/configuracion/anio-escolar` | configuracion | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/configuracion/anio-escolar/page.tsx` | — |
| `/intranet/configuracion/escalas` | configuracion | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/configuracion/escalas/page.tsx` | — |
| `/intranet/docentes/jornada` | docentes | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/docentes/jornada/page.tsx` | — |
| `/intranet/libretas` | libretas | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/libretas/page.tsx` | — |
| `/intranet/matricula` | matricula | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/matricula/page.tsx` | — |
| `/intranet/matricula/nominas` | matricula | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/matricula/nominas/page.tsx` | — |
| `/intranet/mis-calificaciones` | mis-calificaciones | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/mis-calificaciones/page.tsx` | — |
| `/intranet/notificaciones` | notificaciones | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/notificaciones/page.tsx` | — |
| `/intranet/perfil` | perfil | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/perfil/page.tsx` | — |
| `/intranet/practicantes/fichas` | practicantes | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/practicantes/fichas/page.tsx` | — |
| `/intranet/practicantes/horas` | practicantes | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/practicantes/horas/page.tsx` | — |
| `/intranet/secretaria` | secretaria | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/secretaria/page.tsx` | — |
| `/intranet/secretaria/actas` | secretaria | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/secretaria/actas/page.tsx` | — |
| `/intranet/secretaria/certificados` | secretaria | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/secretaria/certificados/page.tsx` | — |
| `/intranet/secretaria/cuadro-merito` | secretaria | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/secretaria/cuadro-merito/page.tsx` | — |
| `/intranet/secretaria/libretas` | secretaria | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/secretaria/libretas/page.tsx` | — |
| `/intranet/secretaria/mesa-partes` | secretaria | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/secretaria/mesa-partes/page.tsx` | — |
| `/intranet/secretaria/portal` | secretaria | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/secretaria/portal/page.tsx` | — |
| `/intranet/secretaria/siagie` | secretaria | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/secretaria/siagie/page.tsx` | — |
| `/intranet/usuarios` | usuarios | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/usuarios/page.tsx` | — |
| `/intranet/administracion/cursos` | administracion | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/administracion/cursos/page.tsx` | — |
| `/intranet/horarios` | horarios | — | — | IMPLEMENTED | `frontend/app/(intranet)/intranet/horarios/page.tsx` | — |
| `/movil/turnstile` | turnstile | — | — | IMPLEMENTED | `frontend/app/movil/turnstile/page.tsx` | — |

### 2.5. Pantallas de Error y Estado del Sistema
| Ruta URL | Módulo | RF | Roles RBAC | Estado | Archivo | Propósito |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| `/401` | sistema-errores | — | publico | IMPLEMENTED | `frontend/app/(system)/401/page.tsx` | Sesión expirada / No autenticado |
| `/403` | sistema-errores | — | publico | IMPLEMENTED | `frontend/app/(system)/403/page.tsx` | Acceso restringido por RBAC |
| `/404` | sistema-errores | — | publico | PLANNED | — | Recurso o ruta no encontrada |
| `/500` | sistema-errores | — | publico | PLANNED | — | Error interno con traceId |
| `/503` | sistema-errores | — | publico | PLANNED | — | Mantenimiento / Servicio degradado |
| `/offline` | sistema-errores | — | publico | IMPLEMENTED | `frontend/app/(system)/offline/page.tsx` | Sin conexión de red |
| `/400` | sistema-errores | — | publico | IMPLEMENTED | `frontend/app/(system)/400/page.tsx` | — |
| `/429` | sistema-errores | — | publico | IMPLEMENTED | `frontend/app/(system)/429/page.tsx` | — |
| `/502` | sistema-errores | — | publico | IMPLEMENTED | `frontend/app/(system)/502/page.tsx` | — |
| `/504` | sistema-errores | — | publico | IMPLEMENTED | `frontend/app/(system)/504/page.tsx` | — |
| `/error-servidor` | sistema-errores | — | publico | IMPLEMENTED | `frontend/app/(system)/error-servidor/page.tsx` | — |
| `/estados-sistema` | sistema-errores | — | publico | IMPLEMENTED | `frontend/app/(system)/estados-sistema/page.tsx` | — |
| `/mantenimiento` | sistema-errores | — | publico | IMPLEMENTED | `frontend/app/(system)/mantenimiento/page.tsx` | — |

---

## 3. Endpoints Backend REST y WebSockets

| Método | Ruta API | Servicio / Router | Auth | Permisos | RF | Estado | Archivo |
| :---: | :--- | :--- | :---: | :--- | :--- | :---: | :--- |
| `GET` | `/api/v1/health` | backend / health | public | — | — | IMPLEMENTED | `backend/src/routes/health.routes.ts` |
| `GET` | `/` | backend / app.ts | jwt | — | — | IMPLEMENTED | `backend/src/app.ts` |
| `GET` | `/api/v1/academics/enrollments` | backend / academics | jwt | — | — | IMPLEMENTED | `backend/src/routes/academics.routes.ts` |
| `POST` | `/api/v1/academics/enrollments` | backend / academics | jwt | — | — | IMPLEMENTED | `backend/src/routes/academics.routes.ts` |
| `PATCH` | `/api/v1/academics/enrollments/:id/status` | backend / academics | jwt | — | — | IMPLEMENTED | `backend/src/routes/academics.routes.ts` |
| `POST` | `/api/v1/academics/enrollments/import-siagie` | backend / academics | jwt | — | — | IMPLEMENTED | `backend/src/routes/academics.routes.ts` |
| `GET` | `/api/v1/academics/enrollments/imports` | backend / academics | jwt | — | — | IMPLEMENTED | `backend/src/routes/academics.routes.ts` |
| `GET` | `/api/v1/academics/sections` | backend / academics | jwt | — | — | IMPLEMENTED | `backend/src/routes/academics.routes.ts` |
| `PATCH` | `/api/v1/academics/sections/:id/tutor` | backend / academics | jwt | — | — | IMPLEMENTED | `backend/src/routes/academics.routes.ts` |
| `GET` | `/api/v1/analytics/academic/heatmap` | backend / analytics | jwt | — | — | IMPLEMENTED | `backend/src/routes/analytics.routes.ts` |
| `GET` | `/api/v1/analytics/academic/merit-ranking` | backend / analytics | jwt | — | — | IMPLEMENTED | `backend/src/routes/analytics.routes.ts` |
| `GET` | `/api/v1/analytics/appointments` | backend / analytics | jwt | — | — | IMPLEMENTED | `backend/src/routes/analytics.routes.ts` |
| `POST` | `/api/v1/analytics/appointments` | backend / analytics | jwt | — | — | IMPLEMENTED | `backend/src/routes/analytics.routes.ts` |
| `PATCH` | `/api/v1/analytics/appointments/:id` | backend / analytics | jwt | — | — | IMPLEMENTED | `backend/src/routes/analytics.routes.ts` |
| `GET` | `/api/v1/analytics/appointments/slots` | backend / analytics | jwt | — | — | IMPLEMENTED | `backend/src/routes/analytics.routes.ts` |
| `POST` | `/api/v1/analytics/appointments/slots` | backend / analytics | jwt | — | — | IMPLEMENTED | `backend/src/routes/analytics.routes.ts` |
| `GET` | `/api/v1/analytics/attendance/daily-heatmap` | backend / analytics | jwt | — | — | IMPLEMENTED | `backend/src/routes/analytics.routes.ts` |
| `GET` | `/api/v1/analytics/attendance/risk-dropout` | backend / analytics | jwt | — | — | IMPLEMENTED | `backend/src/routes/analytics.routes.ts` |
| `GET` | `/api/v1/analytics/cache/stats` | backend / analytics | jwt | — | — | IMPLEMENTED | `backend/src/routes/analytics.routes.ts` |
| `GET` | `/api/v1/analytics/compliance/teachers` | backend / analytics | jwt | — | — | IMPLEMENTED | `backend/src/routes/analytics.routes.ts` |
| `GET` | `/api/v1/analytics/ssu/impact` | backend / analytics | jwt | — | — | IMPLEMENTED | `backend/src/routes/analytics.routes.ts` |
| `PATCH` | `/api/v1/analytics/ssu/impact/:id` | backend / analytics | jwt | — | — | IMPLEMENTED | `backend/src/routes/analytics.routes.ts` |
| `GET` | `/api/v1/analytics/student/:studentId/radar-360` | backend / analytics | jwt | — | — | IMPLEMENTED | `backend/src/routes/analytics.routes.ts` |
| `PATCH` | `/api/v1/attendance/:id/justify` | backend / attendance | jwt | — | — | IMPLEMENTED | `backend/src/routes/attendance.routes.ts` |
| `GET` | `/api/v1/attendance/internships` | backend / attendance | jwt | — | — | IMPLEMENTED | `backend/src/routes/attendance.routes.ts` |
| `PATCH` | `/api/v1/attendance/internships/:id/validate` | backend / attendance | jwt | — | — | IMPLEMENTED | `backend/src/routes/attendance.routes.ts` |
| `POST` | `/api/v1/attendance/internships/check-in` | backend / attendance | jwt | — | — | IMPLEMENTED | `backend/src/routes/attendance.routes.ts` |
| `GET` | `/api/v1/attendance/qr/:studentId` | backend / attendance | jwt | — | — | IMPLEMENTED | `backend/src/routes/attendance.routes.ts` |
| `POST` | `/api/v1/attendance/qr/issue` | backend / attendance | jwt | — | — | IMPLEMENTED | `backend/src/routes/attendance.routes.ts` |
| `GET` | `/api/v1/attendance/records` | backend / attendance | jwt | — | — | IMPLEMENTED | `backend/src/routes/attendance.routes.ts` |
| `POST` | `/api/v1/attendance/scan` | backend / attendance | jwt | — | — | IMPLEMENTED | `backend/src/routes/attendance.routes.ts` |
| `POST` | `/api/v1/attendance/sync-batch` | backend / attendance | jwt | — | — | IMPLEMENTED | `backend/src/routes/attendance.routes.ts` |
| `GET` | `/api/v1/audit/export.pdf` | backend / audit | jwt | — | — | IMPLEMENTED | `backend/src/routes/audit.routes.ts` |
| `GET` | `/api/v1/audit/logs` | backend / audit | jwt | — | — | IMPLEMENTED | `backend/src/routes/audit.routes.ts` |
| `GET` | `/api/v1/audit/verify-chain` | backend / audit | jwt | — | — | IMPLEMENTED | `backend/src/routes/audit.routes.ts` |
| `POST` | `/api/v1/auth/activate` | backend / auth | public | — | — | IMPLEMENTED | `backend/src/routes/auth.routes.ts` |
| `POST` | `/api/v1/auth/forgot-password` | backend / auth | public | — | — | IMPLEMENTED | `backend/src/routes/auth.routes.ts` |
| `POST` | `/api/v1/auth/login` | backend / auth | public | — | — | IMPLEMENTED | `backend/src/routes/auth.routes.ts` |
| `POST` | `/api/v1/auth/logout` | backend / auth | jwt | — | — | IMPLEMENTED | `backend/src/routes/auth.routes.ts` |
| `GET` | `/api/v1/auth/me` | backend / auth | jwt | — | — | IMPLEMENTED | `backend/src/routes/auth.routes.ts` |
| `POST` | `/api/v1/auth/refresh-token` | backend / auth | jwt | — | — | IMPLEMENTED | `backend/src/routes/auth.routes.ts` |
| `POST` | `/api/v1/auth/reset-password` | backend / auth | public | — | — | IMPLEMENTED | `backend/src/routes/auth.routes.ts` |
| `GET` | `/api/v1/credentials/` | backend / credentials | jwt | — | — | IMPLEMENTED | `backend/src/routes/credentials.routes.ts` |
| `POST` | `/api/v1/credentials/issue` | backend / credentials | jwt | — | — | IMPLEMENTED | `backend/src/routes/credentials.routes.ts` |
| `POST` | `/api/v1/credentials/photo` | backend / credentials | jwt | — | — | IMPLEMENTED | `backend/src/routes/credentials.routes.ts` |
| `POST` | `/api/v1/credentials/revoke` | backend / credentials | jwt | — | — | IMPLEMENTED | `backend/src/routes/credentials.routes.ts` |
| `GET` | `/api/v1/curriculum/activities` | backend / curriculum | jwt | — | — | IMPLEMENTED | `backend/src/routes/curriculum.routes.ts` |
| `POST` | `/api/v1/curriculum/activities` | backend / curriculum | jwt | — | — | IMPLEMENTED | `backend/src/routes/curriculum.routes.ts` |
| `GET` | `/api/v1/curriculum/alerts` | backend / curriculum | jwt | — | — | IMPLEMENTED | `backend/src/routes/curriculum.routes.ts` |
| `POST` | `/api/v1/curriculum/alerts/evaluate` | backend / curriculum | jwt | — | — | IMPLEMENTED | `backend/src/routes/curriculum.routes.ts` |
| `GET` | `/api/v1/curriculum/courses` | backend / curriculum | jwt | — | — | IMPLEMENTED | `backend/src/routes/curriculum.routes.ts` |
| `POST` | `/api/v1/curriculum/courses` | backend / curriculum | jwt | — | — | IMPLEMENTED | `backend/src/routes/curriculum.routes.ts` |
| `POST` | `/api/v1/curriculum/courses/:courseId/competencies` | backend / curriculum | jwt | — | — | IMPLEMENTED | `backend/src/routes/curriculum.routes.ts` |
| `GET` | `/api/v1/curriculum/deadlines` | backend / curriculum | jwt | — | — | IMPLEMENTED | `backend/src/routes/curriculum.routes.ts` |
| `POST` | `/api/v1/curriculum/deadlines` | backend / curriculum | jwt | — | — | IMPLEMENTED | `backend/src/routes/curriculum.routes.ts` |
| `GET` | `/api/v1/curriculum/study-plans` | backend / curriculum | jwt | — | — | IMPLEMENTED | `backend/src/routes/curriculum.routes.ts` |
| `POST` | `/api/v1/curriculum/study-plans` | backend / curriculum | jwt | — | — | IMPLEMENTED | `backend/src/routes/curriculum.routes.ts` |
| `GET` | `/api/v1/curriculum/teaching-loads` | backend / curriculum | jwt | — | — | IMPLEMENTED | `backend/src/routes/curriculum.routes.ts` |
| `POST` | `/api/v1/curriculum/teaching-loads` | backend / curriculum | jwt | — | — | IMPLEMENTED | `backend/src/routes/curriculum.routes.ts` |
| `GET` | `/api/v1/documents/` | backend / documents | jwt | — | — | IMPLEMENTED | `backend/src/routes/documents.routes.ts` |
| `POST` | `/api/v1/documents/issue` | backend / documents | jwt | — | — | IMPLEMENTED | `backend/src/routes/documents.routes.ts` |
| `POST` | `/api/v1/documents/requests` | backend / documents | jwt | — | — | IMPLEMENTED | `backend/src/routes/documents.routes.ts` |
| `PATCH` | `/api/v1/documents/requests/:id/resolve` | backend / documents | jwt | — | — | IMPLEMENTED | `backend/src/routes/documents.routes.ts` |
| `GET` | `/api/v1/documents/requests/list` | backend / documents | jwt | — | — | IMPLEMENTED | `backend/src/routes/documents.routes.ts` |
| `PATCH` | `/api/v1/grades/batch` | backend / grades | jwt | — | — | IMPLEMENTED | `backend/src/routes/grades.routes.ts` |
| `PUT` | `/api/v1/grades/conclusions` | backend / grades | jwt | — | — | IMPLEMENTED | `backend/src/routes/grades.routes.ts` |
| `GET` | `/api/v1/grades/conclusions/bank` | backend / grades | jwt | — | — | IMPLEMENTED | `backend/src/routes/grades.routes.ts` |
| `GET` | `/api/v1/grades/evaluations` | backend / grades | jwt | — | — | IMPLEMENTED | `backend/src/routes/grades.routes.ts` |
| `POST` | `/api/v1/grades/evaluations` | backend / grades | jwt | — | — | IMPLEMENTED | `backend/src/routes/grades.routes.ts` |
| `POST` | `/api/v1/grades/import-excel` | backend / grades | jwt | — | — | IMPLEMENTED | `backend/src/routes/grades.routes.ts` |
| `GET` | `/api/v1/grades/periods` | backend / grades | jwt | — | — | IMPLEMENTED | `backend/src/routes/grades.routes.ts` |
| `POST` | `/api/v1/grades/publish` | backend / grades | jwt | — | — | IMPLEMENTED | `backend/src/routes/grades.routes.ts` |
| `GET` | `/api/v1/grades/sheet` | backend / grades | jwt | — | — | IMPLEMENTED | `backend/src/routes/grades.routes.ts` |
| `POST` | `/api/v1/guardians/activate` | backend / guardians | public | — | — | IMPLEMENTED | `backend/src/routes/guardians.routes.ts` |
| `DELETE` | `/api/v1/guardians/consent` | backend / guardians | jwt | — | — | IMPLEMENTED | `backend/src/routes/guardians.routes.ts` |
| `GET` | `/api/v1/guardians/consent` | backend / guardians | jwt | — | — | IMPLEMENTED | `backend/src/routes/guardians.routes.ts` |
| `POST` | `/api/v1/guardians/invitations` | backend / guardians | jwt | — | — | IMPLEMENTED | `backend/src/routes/guardians.routes.ts` |
| `GET` | `/api/v1/guardians/links` | backend / guardians | jwt | — | — | IMPLEMENTED | `backend/src/routes/guardians.routes.ts` |
| `POST` | `/api/v1/guardians/links` | backend / guardians | jwt | — | — | IMPLEMENTED | `backend/src/routes/guardians.routes.ts` |
| `DELETE` | `/api/v1/guardians/links/:guardianId/:studentId` | backend / guardians | jwt | — | — | IMPLEMENTED | `backend/src/routes/guardians.routes.ts` |
| `GET` | `/api/v1/guardians/students` | backend / guardians | jwt | — | — | IMPLEMENTED | `backend/src/routes/guardians.routes.ts` |
| `GET` | `/api/v1/notifications/` | backend / notifications | jwt | — | — | IMPLEMENTED | `backend/src/routes/notifications.routes.ts` |
| `POST` | `/api/v1/notifications/` | backend / notifications | jwt | — | — | IMPLEMENTED | `backend/src/routes/notifications.routes.ts` |
| `PATCH` | `/api/v1/notifications/:id/read` | backend / notifications | jwt | — | — | IMPLEMENTED | `backend/src/routes/notifications.routes.ts` |
| `GET` | `/api/v1/notifications/preferences` | backend / notifications | jwt | — | — | IMPLEMENTED | `backend/src/routes/notifications.routes.ts` |
| `PUT` | `/api/v1/notifications/preferences/:category` | backend / notifications | jwt | — | — | IMPLEMENTED | `backend/src/routes/notifications.routes.ts` |
| `GET` | `/api/v1/notifications/unread-count` | backend / notifications | jwt | — | — | IMPLEMENTED | `backend/src/routes/notifications.routes.ts` |
| `GET` | `/api/v1/school/institution` | backend / school | jwt | — | — | IMPLEMENTED | `backend/src/routes/school.routes.ts` |
| `PATCH` | `/api/v1/school/institution` | backend / school | jwt | — | — | IMPLEMENTED | `backend/src/routes/school.routes.ts` |
| `POST` | `/api/v1/school/periods/:id/close` | backend / school | jwt | — | — | IMPLEMENTED | `backend/src/routes/school.routes.ts` |
| `POST` | `/api/v1/school/scales/:id/approve` | backend / school | jwt | — | — | IMPLEMENTED | `backend/src/routes/school.routes.ts` |
| `GET` | `/api/v1/school/sites` | backend / school | jwt | — | — | IMPLEMENTED | `backend/src/routes/school.routes.ts` |
| `POST` | `/api/v1/school/sites` | backend / school | jwt | — | — | IMPLEMENTED | `backend/src/routes/school.routes.ts` |
| `PATCH` | `/api/v1/school/sites/:id` | backend / school | jwt | — | — | IMPLEMENTED | `backend/src/routes/school.routes.ts` |
| `GET` | `/api/v1/school/years` | backend / school | jwt | — | — | IMPLEMENTED | `backend/src/routes/school.routes.ts` |
| `POST` | `/api/v1/school/years` | backend / school | jwt | — | — | IMPLEMENTED | `backend/src/routes/school.routes.ts` |
| `POST` | `/api/v1/school/years/:id/activate` | backend / school | public | — | — | IMPLEMENTED | `backend/src/routes/school.routes.ts` |
| `GET` | `/api/v1/school/years/:id/non-school-days` | backend / school | jwt | — | — | IMPLEMENTED | `backend/src/routes/school.routes.ts` |
| `POST` | `/api/v1/school/years/:id/non-school-days` | backend / school | jwt | — | — | IMPLEMENTED | `backend/src/routes/school.routes.ts` |
| `GET` | `/api/v1/school/years/:id/periods` | backend / school | jwt | — | — | IMPLEMENTED | `backend/src/routes/school.routes.ts` |
| `POST` | `/api/v1/school/years/:id/periods` | backend / school | jwt | — | — | IMPLEMENTED | `backend/src/routes/school.routes.ts` |
| `GET` | `/api/v1/school/years/:id/scales` | backend / school | jwt | — | — | IMPLEMENTED | `backend/src/routes/school.routes.ts` |
| `POST` | `/api/v1/school/years/:id/scales` | backend / school | jwt | — | — | IMPLEMENTED | `backend/src/routes/school.routes.ts` |
| `GET` | `/api/v1/school/years/:id/sections` | backend / school | jwt | — | — | IMPLEMENTED | `backend/src/routes/school.routes.ts` |
| `POST` | `/api/v1/school/years/:id/sections` | backend / school | jwt | — | — | IMPLEMENTED | `backend/src/routes/school.routes.ts` |
| `GET` | `/api/v1/users/` | backend / users | jwt | — | — | IMPLEMENTED | `backend/src/routes/users.routes.ts` |
| `POST` | `/api/v1/users/` | backend / users | jwt | — | — | IMPLEMENTED | `backend/src/routes/users.routes.ts` |
| `PATCH` | `/api/v1/users/:id` | backend / users | jwt | — | — | IMPLEMENTED | `backend/src/routes/users.routes.ts` |
| `POST` | `/api/v1/users/:id/deactivate` | backend / users | jwt | — | — | IMPLEMENTED | `backend/src/routes/users.routes.ts` |
| `POST` | `/api/v1/users/:id/document` | backend / users | jwt | — | — | IMPLEMENTED | `backend/src/routes/users.routes.ts` |
| `POST` | `/api/v1/users/:id/dynamic-roles` | backend / users | jwt | — | — | IMPLEMENTED | `backend/src/routes/users.routes.ts` |
| `POST` | `/api/v1/users/:id/invite` | backend / users | jwt | — | — | IMPLEMENTED | `backend/src/routes/users.routes.ts` |
| `POST` | `/api/v1/users/:id/reactivate` | backend / users | jwt | — | — | IMPLEMENTED | `backend/src/routes/users.routes.ts` |
| `PUT` | `/api/v1/users/:id/roles` | backend / users | jwt | — | — | IMPLEMENTED | `backend/src/routes/users.routes.ts` |
| `GET` | `/api/v1/users/dynamic-permissions` | backend / users | jwt | — | — | IMPLEMENTED | `backend/src/routes/users.routes.ts` |
| `POST` | `/api/v1/users/dynamic-permissions` | backend / users | jwt | — | — | IMPLEMENTED | `backend/src/routes/users.routes.ts` |
| `GET` | `/api/v1/users/dynamic-roles` | backend / users | jwt | — | — | IMPLEMENTED | `backend/src/routes/users.routes.ts` |
| `POST` | `/api/v1/users/dynamic-roles` | backend / users | jwt | — | — | IMPLEMENTED | `backend/src/routes/users.routes.ts` |
| `POST` | `/api/v1/users/import/commit` | backend / users | jwt | — | — | IMPLEMENTED | `backend/src/routes/users.routes.ts` |
| `POST` | `/api/v1/users/import/preview` | backend / users | jwt | — | — | IMPLEMENTED | `backend/src/routes/users.routes.ts` |
| `GET` | `/api/v1/users/me` | backend / users | jwt | — | — | IMPLEMENTED | `backend/src/routes/users.routes.ts` |
| `PATCH` | `/api/v1/users/me` | backend / users | jwt | — | — | IMPLEMENTED | `backend/src/routes/users.routes.ts` |
| `POST` | `/api/v1/users/me/change-password` | backend / users | jwt | — | — | IMPLEMENTED | `backend/src/routes/users.routes.ts` |
| `PATCH` | `/api/v1/users/me/preferences` | backend / users | jwt | — | — | IMPLEMENTED | `backend/src/routes/users.routes.ts` |
| `GET` | `/api/v1/users/permissions` | backend / users | jwt | — | — | IMPLEMENTED | `backend/src/routes/users.routes.ts` |
| `GET` | `/api/v1/users/persons` | backend / users | jwt | — | — | IMPLEMENTED | `backend/src/routes/users.routes.ts` |
| `GET` | `/api/v1/users/roles` | backend / users | jwt | — | — | IMPLEMENTED | `backend/src/routes/users.routes.ts` |
| `PUT` | `/api/v1/users/roles/:id/permissions` | backend / users | jwt | — | — | IMPLEMENTED | `backend/src/routes/users.routes.ts` |
| `POST` | `/api/v1/academics/enrollments/:id/guardian-ficha` | backend / academics | jwt | — | — | IMPLEMENTED | `backend/src/routes/academics.routes.ts` |
| `GET` | `/api/v1/academics/enrollments/me` | backend / academics | jwt | — | — | IMPLEMENTED | `backend/src/routes/academics.routes.ts` |
| `GET` | `/api/v1/analytics/students/:studentId/360` | backend / analytics | jwt | — | — | IMPLEMENTED | `backend/src/routes/analytics.routes.ts` |
| `POST` | `/api/v1/attendance/:id/request-justification` | backend / attendance | jwt | — | — | IMPLEMENTED | `backend/src/routes/attendance.routes.ts` |
| `GET` | `/api/v1/attendance/teacher-shifts` | backend / attendance | jwt | — | — | IMPLEMENTED | `backend/src/routes/attendance.routes.ts` |
| `POST` | `/api/v1/attendance/teacher-shifts` | backend / attendance | jwt | — | — | IMPLEMENTED | `backend/src/routes/attendance.routes.ts` |
| `PATCH` | `/api/v1/attendance/teacher-shifts/:id` | backend / attendance | jwt | — | — | IMPLEMENTED | `backend/src/routes/attendance.routes.ts` |
| `PATCH` | `/api/v1/curriculum/courses/:courseId` | backend / curriculum | jwt | — | — | IMPLEMENTED | `backend/src/routes/curriculum.routes.ts` |
| `DELETE` | `/api/v1/curriculum/courses/:courseId/competencies/:competencyId` | backend / curriculum | jwt | — | — | IMPLEMENTED | `backend/src/routes/curriculum.routes.ts` |
| `PATCH` | `/api/v1/curriculum/courses/:courseId/competencies/:competencyId` | backend / curriculum | jwt | — | — | IMPLEMENTED | `backend/src/routes/curriculum.routes.ts` |
| `DELETE` | `/api/v1/curriculum/teaching-loads/:id` | backend / curriculum | jwt | — | — | IMPLEMENTED | `backend/src/routes/curriculum.routes.ts` |
| `GET` | `/api/v1/schedules/` | backend / schedules | jwt | — | — | IMPLEMENTED | `backend/src/routes/schedules.routes.ts` |
| `POST` | `/api/v1/schedules/` | backend / schedules | jwt | — | — | IMPLEMENTED | `backend/src/routes/schedules.routes.ts` |
| `DELETE` | `/api/v1/schedules/:id` | backend / schedules | jwt | — | — | IMPLEMENTED | `backend/src/routes/schedules.routes.ts` |
| `PATCH` | `/api/v1/schedules/:id` | backend / schedules | jwt | — | — | IMPLEMENTED | `backend/src/routes/schedules.routes.ts` |
| `GET` | `/api/v1/schedules/blocks` | backend / schedules | jwt | — | — | IMPLEMENTED | `backend/src/routes/schedules.routes.ts` |
| `POST` | `/api/v1/schedules/blocks` | backend / schedules | jwt | — | — | IMPLEMENTED | `backend/src/routes/schedules.routes.ts` |
| `PATCH` | `/api/v1/schedules/blocks/:id` | backend / schedules | jwt | — | — | IMPLEMENTED | `backend/src/routes/schedules.routes.ts` |
| `POST` | `/api/v1/schedules/blocks/seed-defaults` | backend / schedules | jwt | — | — | IMPLEMENTED | `backend/src/routes/schedules.routes.ts` |
| `POST` | `/api/v1/schedules/publish` | backend / schedules | jwt | — | — | IMPLEMENTED | `backend/src/routes/schedules.routes.ts` |
| `GET` | `/api/v1/school/sections` | backend / school | jwt | — | — | IMPLEMENTED | `backend/src/routes/school.routes.ts` |
| `POST` | `/api/v1/school/sections` | backend / school | jwt | — | — | IMPLEMENTED | `backend/src/routes/school.routes.ts` |
| `PATCH` | `/api/v1/school/sections/:id` | backend / school | jwt | — | — | IMPLEMENTED | `backend/src/routes/school.routes.ts` |
| `PATCH` | `/api/v1/users/:id/teacher-profile` | backend / users | jwt | — | — | IMPLEMENTED | `backend/src/routes/users.routes.ts` |

### WebSockets / Tiempo Real
| Ruta WS | Servicio | Protocolo Auth | Eventos | Archivo |
| :--- | :--- | :---: | :--- | :--- |
| `/api/v1/grades/live` | backend | bearer | — | `backend/squad_3_calificaciones/src/app.ts` |

---

## 4. Contrato de Errores, Interceptores y Logs de Auditoría

- **Sobre HTTP canónico:** `{ success, data | error: { code, message }, timestamp }`
- **Correlation ID:** `X-Request-Id`
- **Control de versión cliente:** `X-Min-App-Version`
- **Sanitización PII en logs:** Omitir URLs con query strings sensibles, DNI y tokens en logs HTTP/consola.
- **Auditoría inmutable:** Registrar mutaciones críticas, lecturas de auditoría y denegaciones RBAC (ACCESS_DENIED).

### Boundaries Detectados en Frontend
- **error**: `frontend/app/(intranet)/intranet/error.tsx`
- **loading**: `frontend/app/(intranet)/intranet/loading.tsx`
- **not-found**: `frontend/app/(intranet)/intranet/not-found.tsx`
- **error**: `frontend/app/error.tsx`
- **global-error**: `frontend/app/global-error.tsx`
- **not-found**: `frontend/app/not-found.tsx`

---

## 5. Discrepancias y Hallazgos de Enrutamiento

- **AMBIGUOUS_OPENAPI_PATH:** Ambigüedad OpenAPI en PATCH /api/v1/users: rutas estáticas (me) conviven con parámetro (:id).
