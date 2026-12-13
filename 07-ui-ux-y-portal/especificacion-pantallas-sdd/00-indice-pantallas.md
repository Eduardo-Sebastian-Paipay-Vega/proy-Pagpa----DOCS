# Índice Maestro de Pantallas (Frontend-First / SDD) — school-management-system

Fuente única: `docs/frontend/screens-spec.json` · Fecha: **2026-12-13** · Módulos: **27** · Pantallas: **85**.

## Resumen por Módulo
| Módulo | Pantallas | Archivo de Especificación |
| :--- | :---: | :--- |
| **portal-publico** | 19 | `docs/frontend/modulos/portal-publico.md` |
| **autenticacion** | 1 | `docs/frontend/modulos/autenticacion.md` |
| **sistema-errores** | 13 | `docs/frontend/modulos/sistema-errores.md` |
| **activar-apoderado** | 1 | `docs/frontend/modulos/activar-apoderado.md` |
| **activar-cuenta** | 1 | `docs/frontend/modulos/activar-cuenta.md` |
| **intranet** | 1 | `docs/frontend/modulos/intranet.md` |
| **administracion** | 7 | `docs/frontend/modulos/administracion.md` |
| **analitica** | 6 | `docs/frontend/modulos/analitica.md` |
| **asistencia** | 4 | `docs/frontend/modulos/asistencia.md` |
| **auditoria** | 1 | `docs/frontend/modulos/auditoria.md` |
| **calificaciones** | 5 | `docs/frontend/modulos/calificaciones.md` |
| **citas** | 1 | `docs/frontend/modulos/citas.md` |
| **configuracion** | 2 | `docs/frontend/modulos/configuracion.md` |
| **docentes** | 1 | `docs/frontend/modulos/docentes.md` |
| **libretas** | 1 | `docs/frontend/modulos/libretas.md` |
| **matricula** | 2 | `docs/frontend/modulos/matricula.md` |
| **mis-calificaciones** | 1 | `docs/frontend/modulos/mis-calificaciones.md` |
| **notificaciones** | 1 | `docs/frontend/modulos/notificaciones.md` |
| **perfil** | 1 | `docs/frontend/modulos/perfil.md` |
| **practicantes** | 2 | `docs/frontend/modulos/practicantes.md` |
| **secretaria** | 8 | `docs/frontend/modulos/secretaria.md` |
| **usuarios** | 1 | `docs/frontend/modulos/usuarios.md` |
| **kiosco** | 1 | `docs/frontend/modulos/kiosco.md` |
| **recuperar-clave** | 1 | `docs/frontend/modulos/recuperar-clave.md` |
| **restablecer-clave** | 1 | `docs/frontend/modulos/restablecer-clave.md` |
| **horarios** | 1 | `docs/frontend/modulos/horarios.md` |
| **turnstile** | 1 | `docs/frontend/modulos/turnstile.md` |

## Matriz Completa de Pantallas
| ID | Ruta | Módulo | RF | CU | Roles | Estado | Datos |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| `SCR-001` | `/` | portal-publico | — | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-002` | `/niveles` | portal-publico | — | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-003` | `/admision` | portal-publico | — | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-004` | `/servicios` | portal-publico | — | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-005` | `/por-que-elegirnos` | portal-publico | — | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-006` | `/noticias` | portal-publico | — | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-007` | `/proyecto` | portal-publico | RF-71 | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-008` | `/proyecto/intranet` | portal-publico | RF-71 | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-009` | `/proyecto/app-asistencias` | portal-publico | RF-71 | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-010` | `/proyecto/equipo` | portal-publico | RF-71 | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-011` | `/testimonios` | portal-publico | — | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-012` | `/contacto` | portal-publico | — | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-013` | `/login` | autenticacion | RF-01 | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-014` | `/401` | sistema-errores | — | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-015` | `/403` | sistema-errores | — | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-016` | `/404` | sistema-errores | — | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-017` | `/500` | sistema-errores | — | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-018` | `/503` | sistema-errores | — | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-019` | `/offline` | sistema-errores | — | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-020` | `/400` | sistema-errores | — | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-021` | `/429` | sistema-errores | — | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-022` | `/502` | sistema-errores | — | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-023` | `/504` | sistema-errores | — | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-024` | `/activar-apoderado` | activar-apoderado | — | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-025` | `/activar-cuenta` | activar-cuenta | — | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-026` | `/error-servidor` | sistema-errores | — | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-027` | `/estados-sistema` | sistema-errores | — | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-028` | `/intranet` | intranet | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-029` | `/intranet/administracion` | administracion | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-030` | `/intranet/administracion/anio-escolar` | administracion | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-031` | `/intranet/administracion/apoderados` | administracion | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-032` | `/intranet/administracion/escalas` | administracion | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-033` | `/intranet/administracion/roles` | administracion | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-034` | `/intranet/administracion/usuarios` | administracion | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-035` | `/intranet/analitica` | analitica | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-036` | `/intranet/analitica/desercion` | analitica | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-037` | `/intranet/analitica/estudiante/[id]/360` | analitica | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-038` | `/intranet/analitica/impacto-ssu` | analitica | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-039` | `/intranet/analitica/mapas-calor` | analitica | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-040` | `/intranet/analitica/tablero-directivo` | analitica | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-041` | `/intranet/asistencia` | asistencia | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-042` | `/intranet/asistencia/aula` | asistencia | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-043` | `/intranet/asistencia/carnes` | asistencia | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-044` | `/intranet/asistencia/justificaciones` | asistencia | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-045` | `/intranet/auditoria` | auditoria | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-046` | `/intranet/calificaciones` | calificaciones | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-047` | `/intranet/calificaciones/actividades` | calificaciones | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-048` | `/intranet/calificaciones/conclusiones` | calificaciones | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-049` | `/intranet/calificaciones/planilla` | calificaciones | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-050` | `/intranet/calificaciones/rectificaciones` | calificaciones | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-051` | `/intranet/citas` | citas | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-052` | `/intranet/configuracion/anio-escolar` | configuracion | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-053` | `/intranet/configuracion/escalas` | configuracion | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-054` | `/intranet/docentes/jornada` | docentes | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-055` | `/intranet/libretas` | libretas | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-056` | `/intranet/matricula` | matricula | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-057` | `/intranet/matricula/nominas` | matricula | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-058` | `/intranet/mis-calificaciones` | mis-calificaciones | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-059` | `/intranet/notificaciones` | notificaciones | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-060` | `/intranet/perfil` | perfil | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-061` | `/intranet/practicantes/fichas` | practicantes | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-062` | `/intranet/practicantes/horas` | practicantes | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-063` | `/intranet/secretaria` | secretaria | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-064` | `/intranet/secretaria/actas` | secretaria | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-065` | `/intranet/secretaria/certificados` | secretaria | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-066` | `/intranet/secretaria/cuadro-merito` | secretaria | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-067` | `/intranet/secretaria/libretas` | secretaria | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-068` | `/intranet/secretaria/mesa-partes` | secretaria | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-069` | `/intranet/secretaria/portal` | secretaria | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-070` | `/intranet/secretaria/siagie` | secretaria | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-071` | `/intranet/usuarios` | usuarios | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-072` | `/kiosco` | kiosco | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-073` | `/mantenimiento` | sistema-errores | — | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-074` | `/noticias/[slug]` | portal-publico | — | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-075` | `/recuperar-clave` | recuperar-clave | — | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-076` | `/restablecer-clave` | restablecer-clave | — | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-077` | `/tramites/consulta` | portal-publico | — | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-078` | `/verificar` | portal-publico | RF-60 | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-079` | `/verificar/[token]` | portal-publico | RF-60 | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-080` | `/verificar/credencial/[codigo]` | portal-publico | RF-60 | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-081` | `/institucional/horarios` | portal-publico | — | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-082` | `/institucional/plana-docente` | portal-publico | — | — | publico | SPEC | FRONTEND_FIRST_STUB |
| `SCR-083` | `/intranet/administracion/cursos` | administracion | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-084` | `/intranet/horarios` | horarios | — | — | — | SPEC | FRONTEND_FIRST_STUB |
| `SCR-085` | `/movil/turnstile` | turnstile | — | — | — | SPEC | FRONTEND_FIRST_STUB |
