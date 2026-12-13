# Matriz de Información y Permisos por Pantalla/Ruta Interna — Intranet Escolar UNSCH

**Sistema de Gestión Escolar — Planteles de Aplicación "Guamán Poma de Ayala" (UNSCH)**  
**Servicio Social Universitario IS-480 (2026-II)**  
**Fecha de Auditoría:** 27 de noviembre de 2026  
**Alcance:** Auditoría exhaustiva de documentación técnica/funcional y código fuente de rutas internas (`frontend/app/` y `backend/src/`) desglosada en las **4 visiones de usuario del sistema**:
1. **Visión 1 — Administración:** Directivos (`DIRECTIVO`), Secretaría Académica (`SECRETARIA`), Coordinación Académica (`COORDINADOR_ACADEMICO`), Soporte/Admin TI (`SUPERADMIN`) y Personal Operativo de Control (`PORTERIA` en rutas de portería).
2. **Visión 2 — Profesor:** Docentes Titulares (`DOCENTE`), Docentes Contratados (`DOCENTE_CONTRATADO`), Tutores de Aula (`TUTOR_AULA`), Auxiliares de Educación (`AUXILIAR`) y Practicantes Preprofesionales UNSCH (`PRACTICANTE`).
3. **Visión 3 — Padre de Familia:** Apoderados registrados y vinculados (`APODERADO`).
4. **Visión 4 — Alumno:** Estudiantes matriculados (`ESTUDIANTE`).

---

## 1. Resumen Ejecutivo de la Auditoría

### 1.1 Inventario de Documentos `.md` y Fuentes de Código Auditadas

#### A. Documentación Normativa, Funcional y de Arquitectura (`D - Base 1 - 01092026/` y `docs/`)
1. [`AGENTS.md`](../00-gobernanza-y-alcance/directivas-agentes-y-squads.md) — Directivas del repositorio, distribución de 89 RF en 5 Squads y protocolo SDD.
2. [`.agents/rules/orden_lectura_obligatorio.md`](../00-gobernanza-y-alcance/orden-lectura-obligatorio.md) y [`.agents/skills/guia-lectura-proyecto/SKILL.md`](../00-gobernanza-y-alcance/guia-navegacion-proyecto.md) — Secuencia canónica de lectura en 5 fases.
3. [`D - Base 1 - 01092026/Fase 2/limites_y_alcance_proyecto.md`](../00-gobernanza-y-alcance/limites-y-alcance-proyecto.md) — Alcance institucional (11 exclusiones explícitas, sin pasarela de pagos ni API directa MINEDU/RENIEC).
4. [`D - Base 1 - 01092026/Fase 2/Requisitos Funcionales/requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) — Catálogo maestro de 89 Requisitos Funcionales (`RF-01` al `RF-89`).
5. [`D - Base 1 - 01092026/Fase 2/Casos de uso/README.md`](../02-ingenieria-requisitos/casos-de-uso/readme.md) — Índice maestro de 89 Casos de Uso distribuidos por Squad.
6. [`D - Base 1 - 01092026/Fase 2/stack_tecnologico_proyecto.md`](../03-arquitectura-y-diseno/stack-tecnologico-proyecto.md) y [`D - Base 1 - 01092026/Fase 2/Arquitectura/arquitectura_sistema.md`](../03-arquitectura-y-diseno/arquitectura-sistema.md) — Stack Next.js 16 + Express/TypeScript + PostgreSQL 16 + Redis 7 + IndexedDB.
7. [`docs/requirements/matriz-rf-arquitectura.md`](../02-ingenieria-requisitos/trazabilidad/matriz-rf-arquitectura.md) — Trazabilidad completa `RF-01`..`RF-89` → Frontend, Backend y Tablas PostgreSQL.
8. [`docs/requirements/estado-real-rf-2026-11-22.md`](../02-ingenieria-requisitos/trazabilidad/estado-real-rf-2026-11-22.md) — Auditoría funcional de estado real por requisito (Cumple / Parcial / No implementado).
9. [`docs/architecture/00-auditoria-inicial.md`](../03-arquitectura-y-diseno/arquitectura-aplicada/00-auditoria-inicial.md), [`01-mapa-modular.md`](../03-arquitectura-y-diseno/arquitectura-aplicada/01-mapa-modular.md), [`03-frontend.md`](../03-arquitectura-y-diseno/arquitectura-aplicada/03-frontend.md) y [`04-backend.md`](../03-arquitectura-y-diseno/arquitectura-aplicada/04-backend.md) — Mapa modular y arquitectura feature-first.
10. [`docs/seguridad/matriz_rbac.md`](../03-arquitectura-y-diseno/seguridad-rbac/matriz-rbac.md) — Matriz oficial RBAC de 12 roles (`rol_usuario_enum`), 14 permisos granulares (`permisos_core`), rutas Next.js y endpoints Express.
11. [`docs/planeación/plan-implementacion-rbac-sidebar.md`](planeacion-pantallas-y-sidebar/plan-implementacion-rbac-sidebar.md) — Plan de implementación RBAC y arquitectura del Sidebar de 37 ítems.
12. [`docs/planeación/plan.md`](planeacion-pantallas-y-sidebar/plan.md) — Especificación detallada de pantallas (P01 a P37), estados de sistema y contratos de interfaz.
13. [`docs/bd/DICCIONARIO_BD.md`](../04-base-de-datos/diccionario-bd.md) y [`database/init/01_esquema_consolidado.sql`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/database/init/01_esquema_consolidado.sql) — Esquema PostgreSQL 16 con RLS por `tenant_id`, triggers de cadena hash SHA-256 y vistas materializadas.
14. [`SDD_VERSIONES/MAPA_MODULOS.md`](../09-control-versiones-sdd/MAPA_MODULOS.md) y [`SDD_VERSIONES/VERSIONES.md`](../09-control-versiones-sdd/VERSIONES.md) — Registro histórico de expedientes `SDD-2026-001` al `SDD-2026-033`.

#### B. Archivos Clave de Ruteo, Guards y Controladores Auditados en Código
- **Shell, Sesión y Guards Frontend:**
  - [`frontend/app/(intranet)/layout.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/layout.tsx)
  - [`frontend/modules/intranet/components/IntranetShell.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/intranet/components/IntranetShell.tsx)
  - [`frontend/modules/intranet/config/navigation.config.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/intranet/config/navigation.config.ts)
  - [`frontend/modules/intranet/config/sidebar.config.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/intranet/config/sidebar.config.ts)
  - [`frontend/modules/squads/squad_1_core/SessionProvider.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_1_core/SessionProvider.tsx)
- **Middlewares y Rutas Backend (`/api/v1/*`):**
  - [`backend/src/app.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/app.ts)
  - [`backend/src/middlewares/auth.middleware.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/middlewares/auth.middleware.ts) y [`backend/src/middlewares/rbac.middleware.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/middlewares/rbac.middleware.ts)
  - [`backend/src/routes/auth.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/auth.routes.ts), [`users.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/users.routes.ts), [`school.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/school.routes.ts), [`guardians.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/guardians.routes.ts), [`notifications.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/notifications.routes.ts), [`audit.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/audit.routes.ts), [`academics.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/academics.routes.ts), [`attendance.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/attendance.routes.ts), [`credentials.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/credentials.routes.ts), [`curriculum.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/curriculum.routes.ts), [`grades.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/grades.routes.ts), [`analytics.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/analytics.routes.ts), [`documents.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/documents.routes.ts) y [`portal.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/portal.routes.ts).

---

### 1.2 Mapa Resumen de Rutas Internas Totales Agrupadas por Módulo / Squad

En el árbol real de `frontend/app/` existen **50 rutas vinculadas a la intranet y operación interna** (46 pantallas operativas con `page.tsx` propio y 4 rutas alias de redirección permanente `permanentRedirect`):

| # | Ruta Exacta | Nombre de Pantalla / Componente Principal | Módulo / Squad Responsable | Clasificación de Ruta |
| :--- | :--- | :--- | :--- | :--- |
| **01** | `/login` | Acceso Unificado Multirrol (`LoginView`) | M1 — Squad 1 (Core y Seguridad) | Acceso / Autenticación |
| **02** | `/recuperar-clave` | Solicitud de Recuperación de Contraseña (`SelfServiceView`) | M1 — Squad 1 (Core y Seguridad) | Autoservicio de Seguridad |
| **03** | `/restablecer-clave` | Restablecimiento de Contraseña con OTP (`SelfServiceView`) | M1 — Squad 1 (Core y Seguridad) | Autoservicio de Seguridad |
| **04** | `/activar-cuenta` | Activación de Cuenta de Personal Invitado (`SelfServiceView`) | M2 — Squad 1 (Core y Seguridad) | Autoservicio de Personal |
| **05** | `/activar-apoderado` | Activación de Vínculo Familiar y Consentimiento Ley 29733 (`SelfServiceView`) | M2 — Squad 1 (Core y Seguridad) | Autoservicio Familiar |
| **06** | `/intranet` | Hub Central de Intranet Multirrol (`IntranetHubView`) | Transversal / M1 — Squad 1 | Intranet Autenticada |
| **07** | `/intranet/perfil` | Mi Perfil Institucional y Seguridad (`MyProfilePanel`) | M2 — Squad 1 (Core y Seguridad) | Intranet Autenticada |
| **08** | `/intranet/notificaciones` | Centro de Notificaciones y Preferencias (`NotificationsCenterPanel`) | M2 — Squad 1 (Core y Seguridad) | Intranet Autenticada |
| **09** | `/intranet/administracion` | Consola Integrada de Administración, Seguridad y Configuración (`CoreModuleView`) | M1, M2, M3, M12 — Squad 1 | Intranet Autenticada |
| **10** | `/intranet/administracion/usuarios` | Directorio Institucional de Usuarios (`UsersDirectoryPanel`) | M2 — Squad 1 (Core y Seguridad) | Intranet Autenticada |
| **11** | `/intranet/administracion/roles` | Matriz de Roles y Permisos RBAC (`RolesRbacPanel`) | M1, M2 — Squad 1 (Core y Seguridad) | Intranet Autenticada |
| **12** | `/intranet/administracion/apoderados` | Gestión de Vínculos Familiares y Apoderados (`GuardiansManagementPanel`) | M2 — Squad 1 (Core y Seguridad) | Intranet Autenticada |
| **13** | `/intranet/administracion/anio-escolar` | Configuración de Año Lectivo, Periodos y Calendario (`SchoolConfigPanel`) | M3 — Squad 1 (Core y Seguridad) | Intranet Autenticada |
| **14** | `/intranet/administracion/escalas` | Escalas CNEB, Reglas de Redondeo y Membrete Oficial (`GradingScalesPanel`) | M3 — Squad 1 (Core y Seguridad) | Intranet Autenticada |
| **15** | `/intranet/auditoria` | Auditoría Inmutable SHA-256 y Cumplimiento Ley 29733 (`AuditChainPanel`) | M12 — Squad 1 (Core y Seguridad) | Intranet Autenticada |
| **16** | `/intranet/usuarios` | Redirección Legacy a `/intranet/administracion` | M2 — Squad 1 (Core y Seguridad) | Alias / Redirect 308 |
| **17** | `/intranet/configuracion/anio-escolar` | Redirección Legacy a `/intranet/administracion/anio-escolar` | M3 — Squad 1 (Core y Seguridad) | Alias / Redirect 308 |
| **18** | `/intranet/configuracion/escalas` | Redirección Legacy a `/intranet/administracion/escalas` | M3 — Squad 1 (Core y Seguridad) | Alias / Redirect 308 |
| **19** | `/intranet/asistencia` | Resumen Operativo de Matrícula y Asistencia (`AsistenciaModuleView`) | M4, M5, M6, M7 — Squad 2 | Intranet Autenticada |
| **20** | `/intranet/matricula` | Padrón de Matrícula, Vacantes, Traslados y Retiros (`MatriculaPadronPanel`) | M4 — Squad 2 (Matrícula y Asistencia) | Intranet Autenticada |
| **21** | `/intranet/matricula/nominas` | Nóminas Oficiales por Sección e Importación Masiva (`MatriculaPadronPanel`) | M4 — Squad 2 (Matrícula y Asistencia) | Intranet Autenticada |
| **22** | `/intranet/asistencia/aula` | Toma Diaria de Asistencia en Aula y Alertas por Faltas (`AsistenciaAulaPanel`) | M5 — Squad 2 (Matrícula y Asistencia) | Intranet Autenticada |
| **23** | `/intranet/asistencia/justificaciones` | Bandeja de Justificaciones de Inasistencia y Tardanza (`AsistenciaAulaPanel`) | M5 — Squad 2 (Matrícula y Asistencia) | Intranet Autenticada |
| **24** | `/intranet/asistencia/carnes` | Centro de Credenciales y Carnés Escolares QR (`CarnesQrPanel`) | M5 — Squad 2 (Matrícula y Asistencia) | Intranet Autenticada |
| **25** | `/kiosco` | Terminal Táctil Kiosco de Portería Offline-First (`KioscoPorteriaView`) | M5 — Squad 2 (Matrícula y Asistencia) | Terminal Standalone Autenticado |
| **26** | `/intranet/practicantes/horas` | Control de Horas y Acreditación SSU IS-480 (`PracticantesSsuPanel`) | M6 — Squad 2 (Matrícula y Asistencia) | Intranet Autenticada |
| **27** | `/intranet/practicantes/fichas` | Fichas de Observación Pedagógica de Practicantes (`PracticantesSsuPanel`) | M6 — Squad 2 (Matrícula y Asistencia) | Intranet Autenticada |
| **28** | `/intranet/docentes/jornada` | Asistencia y Cumplimiento de Jornada Laboral Docente (`JornadaDocentePanel`) | M7 — Squad 2 (Matrícula y Asistencia) | Intranet Autenticada |
| **29** | `/intranet/calificaciones` | Resumen General de Evaluación y Modo Excel (`CalificacionesModuleView`) | M8 — Squad 3 (Calificaciones) | Intranet Autenticada |
| **30** | `/intranet/calificaciones/planilla` | Planilla Docente "Modo Excel" con Debounce 400 ms (`PlanillaModoExcelPanel`) | M8 — Squad 3 (Calificaciones) | Intranet Autenticada |
| **31** | `/intranet/calificaciones/conclusiones` | Conclusiones Descriptivas MINEDU y Banco de Frases (`ConclusionesMineduPanel`) | M8 — Squad 3 (Calificaciones) | Intranet Autenticada |
| **32** | `/intranet/calificaciones/actividades` | Calendario de Tareas/Exámenes, Entregas y Plazos (`ActividadesPlazosPanel`) | M8 — Squad 3 (Calificaciones) | Intranet Autenticada |
| **33** | `/intranet/calificaciones/rectificaciones` | Rectificación Extraordinaria de Notas sobre Actas Cerradas (`RectificacionesPanel`) | M8 — Squad 3 (Calificaciones) | Intranet Autenticada |
| **34** | `/intranet/mis-calificaciones` | Portal Familiar/Estudiantil de Boleta de Notas y Actividades (`MisCalificacionesPortalView`) | M8 — Squad 3 (Calificaciones) | Intranet Autenticada |
| **35** | `/intranet/analitica` | Resumen de Analítica, Cuadro de Mérito y Accesos (`AnaliticaModuleView`) | M9, M10 — Squad 4 (Analítica) | Intranet Autenticada |
| **36** | `/intranet/analitica/mapas-calor` | Mapas de Calor Académico y de Asistencia Diaria con Drill-Down (`MapasCalorPanel`) | M9 — Squad 4 (Analítica) | Intranet Autenticada |
| **37** | `/intranet/analitica/tablero-directivo` | Tablero Directivo Multilente, Cumplimiento Docente y Diagnóstico (`TableroDirectivoPanel`) | M10 — Squad 4 (Analítica) | Intranet Autenticada |
| **38** | `/intranet/analitica/desercion` | Monitor de Alertas Tempranas de Deserción y Repitencia (`TableroDirectivoPanel`) | M10 — Squad 4 (Analítica) | Intranet Autenticada |
| **39** | `/intranet/analitica/estudiante/[id]/360` | Ficha Integral y Radiografía Escolar 360° con Radar Pentagonal (`FichaEstudiante360View`) | M10 — Squad 4 (Analítica) | Intranet Contextual Dinámica |
| **40** | `/intranet/analitica/impacto-ssu` | Panel de Impacto y Acreditación de Horas SSU IS-480 (`ImpactoSsuCitasPanel`) | M10 — Squad 4 (Analítica) | Intranet Autenticada |
| **41** | `/intranet/citas` | Agenda de Citas Docente-Apoderado y Actas de Tutoría (`ImpactoSsuCitasPanel`) | M10 — Squad 4 (Analítica) | Intranet Autenticada |
| **42** | `/intranet/secretaria` | Resumen de Secretaría Digital y Últimas Emisiones (`SecretariaModuleView`) | M11 — Squad 5 (Secretaría y Portal) | Intranet Autenticada |
| **43** | `/intranet/secretaria/libretas` | Emisión Individual/Masiva de Libretas con Sello SHA-256 (`EmisionOficialPanel`) | M11 — Squad 5 (Secretaría y Portal) | Intranet Autenticada |
| **44** | `/intranet/secretaria/actas` | Emisión de Actas Finales y Reportes Consolidados (`EmisionOficialPanel`) | M11 — Squad 5 (Secretaría y Portal) | Intranet Autenticada |
| **45** | `/intranet/secretaria/cuadro-merito` | Cuadro de Mérito Oficial, Podio de Honor y Exportación CSV (`EmisionOficialPanel`) | M11 — Squad 5 (Secretaría y Portal) | Intranet Autenticada |
| **46** | `/intranet/secretaria/mesa-partes` | Bandeja Interna de Mesa de Partes y Derivación (`TramitesSiagiePanel`) | M11 — Squad 5 (Secretaría y Portal) | Intranet Autenticada |
| **47** | `/intranet/secretaria/certificados` | Solicitudes, Revisión y Emisión Sellada de Certificados (`TramitesSiagiePanel`) | M11 — Squad 5 (Secretaría y Portal) | Intranet Autenticada |
| **48** | `/intranet/secretaria/siagie` | Pipeline de Normalización y Exportación Homologada SIAGIE (`TramitesSiagiePanel`) | M11 — Squad 5 (Secretaría y Portal) | Intranet Autenticada |
| **49** | `/intranet/secretaria/portal` | Gestión Editorial de Comunicados y Noticias del Portal (`PortalDifusionPanel`) | M13 — Squad 5 (Secretaría y Portal) | Intranet Autenticada |
| **50** | `/intranet/libretas` | Redirección Legacy a `/intranet/secretaria/libretas` | M11 — Squad 5 (Secretaría y Portal) | Alias / Redirect 308 |

---

### 1.3 Matriz Resumen de Acceso Global (Ruta vs. las 4 Visiones)

**Leyenda de niveles de acceso:**
- **Acceso Total:** Consulta, creación, edición, aprobación, cierre o exportación completa (según sub-rol administrativo o titularidad).
- **Acceso Parcial:** Acceso condicionado a sub-roles de la visión o limitado a creación/edición sobre su propio ámbito (secciones asignadas, hijos vinculados).
- **Solo Lectura:** Visualización y/o descarga de información sin permisos de mutación (`POST`/`PATCH`/`DELETE`).
- **Sin Acceso:** Bloqueado por `IntranetShell` (`403 Forbidden`) y/o rechazado por `requireRoles`/`requirePermission` en el backend.

| # | Ruta Interna | Visión 1: Administración (`DIRECTIVO`, `SECRETARIA`, `COORDINADOR_ACADEMICO`, `SUPERADMIN`, `PORTERIA`) | Visión 2: Profesor (`DOCENTE`, `DOCENTE_CONTRATADO`, `TUTOR_AULA`, `AUXILIAR`, `PRACTICANTE`) | Visión 3: Padre de Familia (`APODERADO`) | Visión 4: Alumno (`ESTUDIANTE`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | `/login` | **Acceso Total** (Login + Selector Multirrol) | **Acceso Total** (Login + Selector Multirrol) | **Acceso Total** (Login) | **Acceso Total** (Login) |
| **02** | `/recuperar-clave` | **Acceso Total** (Autoservicio OTP) | **Acceso Total** (Autoservicio OTP) | **Acceso Total** (Autoservicio OTP) | **Acceso Total** (Autoservicio OTP) |
| **03** | `/restablecer-clave` | **Acceso Total** (Cambio con token) | **Acceso Total** (Cambio con token) | **Acceso Total** (Cambio con token) | **Acceso Total** (Cambio con token) |
| **04** | `/activar-cuenta` | **Acceso Total** (Alta de personal invitado) | **Acceso Total** (Alta de docente/auxiliar/practicante) | **Sin Acceso** (Usa `/activar-apoderado`) | **Sin Acceso** |
| **05** | `/activar-apoderado` | **Sin Acceso** (Flujo exclusivo de apoderados) | **Sin Acceso** | **Acceso Total** (Token + Consentimiento Ley 29733) | **Sin Acceso** |
| **06** | `/intranet` | **Acceso Total** (Hub + 4 KPIs por rol + accesos) | **Acceso Total** (Hub + 4 KPIs por rol + accesos) | **Solo Lectura** (Hub + 4 KPIs familiares + accesos) | **Solo Lectura** (Hub + 4 KPIs propios + accesos) |
| **07** | `/intranet/perfil` | **Acceso Parcial** (Edita contacto/clave; identidad solo lectura) | **Acceso Parcial** (Edita contacto/clave; identidad solo lectura) | **Acceso Parcial** (Edita contacto/clave + ve hijos vinculados) | **Acceso Parcial** (Edita contacto/clave; identidad solo lectura) |
| **08** | `/intranet/notificaciones` | **Acceso Total** (Bandeja propia + preferencias de canal) | **Acceso Total** (Bandeja propia + preferencias de canal) | **Acceso Total** (Bandeja de alertas de hijos + preferencias) | **Acceso Total** (Bandeja propia + preferencias de canal) |
| **09** | `/intranet/administracion` | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`) | **Sin Acceso** (403) | **Sin Acceso** (403) | **Sin Acceso** (403) |
| **10** | `/intranet/administracion/usuarios` | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`) | **Sin Acceso** (403) | **Sin Acceso** (403) | **Sin Acceso** (403) |
| **11** | `/intranet/administracion/roles` | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO`; `DIRECTIVO` solo lectura en UI) | **Sin Acceso** (403) | **Sin Acceso** (403) | **Sin Acceso** (403) |
| **12** | `/intranet/administracion/apoderados` | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`) | **Sin Acceso** (403) | **Sin Acceso** (403) | **Sin Acceso** (403) |
| **13** | `/intranet/administracion/anio-escolar` | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO`; `COORDINADOR_ACADEMICO` solo lectura) | **Sin Acceso** (403) | **Sin Acceso** (403) | **Sin Acceso** (403) |
| **14** | `/intranet/administracion/escalas` | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO`; `COORDINADOR_ACADEMICO` solo lectura) | **Sin Acceso** (403) | **Sin Acceso** (403) | **Sin Acceso** (403) |
| **15** | `/intranet/auditoria` | **Solo Lectura / Verificación** (`SUPERADMIN`, `DIRECTIVO`) | **Sin Acceso** (403) | **Sin Acceso** (403) | **Sin Acceso** (403) |
| **16** | `/intranet/usuarios` | **Redirección 308** → `/intranet/administracion` | **Redirección 308** (Termina en 403) | **Redirección 308** (Termina en 403) | **Redirección 308** (Termina en 403) |
| **17** | `/intranet/configuracion/anio-escolar` | **Redirección 308** → `/intranet/administracion/anio-escolar` | **Redirección 308** (Termina en 403) | **Redirección 308** (Termina en 403) | **Redirección 308** (Termina en 403) |
| **18** | `/intranet/configuracion/escalas` | **Redirección 308** → `/intranet/administracion/escalas` | **Redirección 308** (Termina en 403) | **Redirección 308** (Termina en 403) | **Redirección 308** (Termina en 403) |
| **19** | `/intranet/asistencia` | **Acceso Total** (Todos los roles de Administración y `PORTERIA`) | **Acceso Parcial** (`DOCENTE`, `DOCENTE_CONTRATADO`, `TUTOR_AULA`, `AUXILIAR`, `PRACTICANTE`) | **Solo Lectura** (En UI permitido, pero sin filtro por hijo en panel resumen) | **Solo Lectura** (En UI permitido, sin filtro propio en panel resumen) |
| **20** | `/intranet/matricula` | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`; `COORDINADOR_ACADEMICO` solo lectura) | **Sin Acceso** (403) | **Sin Acceso** (403) | **Sin Acceso** (403) |
| **21** | `/intranet/matricula/nominas` | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`, `COORDINADOR_ACADEMICO`) | **Solo Lectura** (`DOCENTE`, `DOCENTE_CONTRATADO`, `TUTOR_AULA`) | **Sin Acceso** (403) | **Sin Acceso** (403) |
| **22** | `/intranet/asistencia/aula` | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO` solo consulta en API) | **Acceso Total** (`DOCENTE`, `DOCENTE_CONTRATADO`, `TUTOR_AULA`, `AUXILIAR`; `PRACTICANTE` bloqueado en API) | **Sin Acceso** (403) | **Sin Acceso** (403) |
| **23** | `/intranet/asistencia/justificaciones` | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`; `COORDINADOR_ACADEMICO` solo lectura en API) | **Acceso Total** (`TUTOR_AULA`, `AUXILIAR`) | **Acceso Parcial / Brecha** (Habilitado en UI pero bloqueado `403` en `PATCH /attendance/:id/justify`) | **Sin Acceso** (403) |
| **24** | `/intranet/asistencia/carnes` | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`) | **Acceso Parcial** (`AUXILIAR` acceso total; `TUTOR_AULA` bloqueado `403` por API `/credentials`) | **Sin Acceso Real** (Visible en Sidebar pero API `/credentials` devuelve `403`) | **Sin Acceso Real** (Visible en Sidebar pero API `/credentials` devuelve `403`) |
| **25** | `/kiosco` | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO`, `PORTERIA`; `SECRETARIA` bloqueada en API scan) | **Acceso Parcial** (`AUXILIAR` total; `DOCENTE` permitido en API pero sin link en Sidebar) | **Sin Acceso** (403) | **Sin Acceso** (403) |
| **26** | `/intranet/practicantes/horas` | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`) | **Acceso Parcial** (`DOCENTE`, `TUTOR_AULA` validan; `PRACTICANTE` registra horas) | **Sin Acceso** (403) | **Sin Acceso** (403) |
| **27** | `/intranet/practicantes/fichas` | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`) | **Acceso Parcial** (`DOCENTE`, `TUTOR_AULA` evalúan; `PRACTICANTE` consulta) | **Sin Acceso** (403) | **Sin Acceso** (403) |
| **28** | `/intranet/docentes/jornada` | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`, `SECRETARIA`) | **Solo Lectura / Marca en Portería** (Sin acceso a la ruta `/intranet/docentes/jornada`) | **Sin Acceso** (403) | **Sin Acceso** (403) |
| **29** | `/intranet/calificaciones` | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`, `SECRETARIA`) | **Acceso Parcial** (`DOCENTE`, `DOCENTE_CONTRATADO`, `TUTOR_AULA`, `AUXILIAR`, `PRACTICANTE`) | **Solo Lectura** (Redirige conceptualmente a `/intranet/mis-calificaciones`) | **Solo Lectura** (Redirige conceptualmente a `/intranet/mis-calificaciones`) |
| **30** | `/intranet/calificaciones/planilla` | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO` configuran y cierran) | **Acceso Parcial** (`DOCENTE`, `DOCENTE_CONTRATADO`, `TUTOR_AULA` editan notas; `PRACTICANTE` solo lectura) | **Sin Acceso** (403) | **Sin Acceso** (403) |
| **31** | `/intranet/calificaciones/conclusiones` | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`) | **Acceso Total** (`DOCENTE`, `DOCENTE_CONTRATADO`, `TUTOR_AULA`) | **Sin Acceso** (403) | **Sin Acceso** (403) |
| **32** | `/intranet/calificaciones/actividades` | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`) | **Acceso Parcial** (`DOCENTE`, `DOCENTE_CONTRATADO`, `TUTOR_AULA` crean; `PRACTICANTE` solo lectura) | **Sin Acceso** (403) | **Sin Acceso** (403) |
| **33** | `/intranet/calificaciones/rectificaciones` | **Solo Lectura / No Disponible** (`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`) | **Solo Lectura / No Disponible** (`DOCENTE`) | **Sin Acceso** (403) | **Sin Acceso** (403) |
| **34** | `/intranet/mis-calificaciones` | **Restringido en UI** (Muestra tarjeta "Vista Exclusiva de Familia") | **Restringido en UI** (Muestra tarjeta "Vista Exclusiva de Familia") | **Solo Lectura** (Boleta CNEB publicada + próximas actividades de hijos vinculados) | **Solo Lectura / Brecha** (Aviso "Consulta no disponible para cuenta de estudiante") |
| **35** | `/intranet/analitica` | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`; `SECRETARIA` falla 403 en API) | **Solo Lectura** (`DOCENTE`, `DOCENTE_CONTRATADO`; `TUTOR_AULA` falla 403 en API por falta de `reports:read`) | **Sin Acceso Real** (Visible en Sidebar pero API exige `reports:read` → 403) | **Sin Acceso** (403) |
| **36** | `/intranet/analitica/mapas-calor` | **Solo Lectura / Drill-Down** (`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`) | **Solo Lectura / Drill-Down** (`DOCENTE`, `DOCENTE_CONTRATADO`; `TUTOR_AULA` bloqueado en API) | **Sin Acceso** (403) | **Sin Acceso** (403) |
| **37** | `/intranet/analitica/tablero-directivo` | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO` + Reporte Diagnóstico) | **Sin Acceso en Sidebar** (Si entra por componente, tiene lente `docente`) | **Sin Acceso** (403) | **Sin Acceso** (403) |
| **38** | `/intranet/analitica/desercion` | **Solo Lectura / Acción 360°** (`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`) | **Solo Lectura / Acción 360°** (`TUTOR_AULA`, `AUXILIAR` permitidos en UI pero API exige `reports:read`) | **Sin Acceso** (403) | **Sin Acceso** (403) |
| **39** | `/intranet/analitica/estudiante/[id]/360` | **Solo Lectura / Impresión PDF** (`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`) | **Solo Lectura / Impresión PDF** (`DOCENTE`, `DOCENTE_CONTRATADO` con `reports:read`) | **Sin Acceso** (403 por `reports:read`) | **Sin Acceso** (403 por `reports:read`) |
| **40** | `/intranet/analitica/impacto-ssu` | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO` editan horas; `COORDINADOR_ACADEMICO` solo lectura) | **Solo Lectura** (`PRACTICANTE` permitido en UI pero bloqueado `403` en API por `reports:read`) | **Sin Acceso** (403) | **Sin Acceso** (403) |
| **41** | `/intranet/citas` | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO` publican franjas y registran actas; `COORDINADOR_ACADEMICO` consulta) | **Acceso Total** (`DOCENTE`, `DOCENTE_CONTRATADO`, `TUTOR_AULA` publican franjas y registran actas) | **Acceso Parcial** (Consulta franjas libres, reserva entrevista y cancela) | **Sin Acceso** (403) |
| **42** | `/intranet/secretaria` | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`, `COORDINADOR_ACADEMICO`) | **Solo Lectura** (`DOCENTE`, `TUTOR_AULA`) | **Solo Lectura** (`APODERADO` ve repositorio global por falta de filtro RLS) | **Solo Lectura** (`ESTUDIANTE` ve repositorio global por falta de filtro RLS) |
| **43** | `/intranet/secretaria/libretas` | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA` emiten; `COORDINADOR_ACADEMICO` consulta) | **Solo Lectura** (`TUTOR_AULA` consulta; botón emitir da 403 en API) | **Solo Lectura** (`APODERADO` consulta; botón emitir no oculto en UI pero da 403 en API) | **Solo Lectura** (`ESTUDIANTE` consulta; botón emitir da 403 en API) |
| **44** | `/intranet/secretaria/actas` | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA` emiten; `COORDINADOR_ACADEMICO` consulta) | **Sin Acceso** (403) | **Sin Acceso** (403) | **Sin Acceso** (403) |
| **45** | `/intranet/secretaria/cuadro-merito` | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`, `COORDINADOR_ACADEMICO`) | **Solo Lectura / Exportación CSV** (`DOCENTE`, `TUTOR_AULA`; requiere `reports:read` en API) | **Sin Acceso** (403) | **Sin Acceso** (403) |
| **46** | `/intranet/secretaria/mesa-partes` | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`, `COORDINADOR_ACADEMICO`) | **Sin Acceso** (403) | **Sin Acceso** (403 — usa `/tramites/consulta` público) | **Sin Acceso** (403) |
| **47** | `/intranet/secretaria/certificados` | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA` aprueban y emiten) | **Sin Acceso** (403) | **Acceso Parcial** (`APODERADO` registra solicitud; botones de aprobar no ocultos en UI pero dan 403 en API) | **Acceso Parcial** (`ESTUDIANTE` registra solicitud; aprobación da 403 en API) |
| **48** | `/intranet/secretaria/siagie` | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA` generan lotes `.xls`/`.csv`) | **Sin Acceso** (403) | **Sin Acceso** (403) | **Sin Acceso** (403) |
| **49** | `/intranet/secretaria/portal` | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`, `COORDINADOR_ACADEMICO` publican comunicados y noticias) | **Sin Acceso** (403 en Sidebar) | **Sin Acceso** (403 en Sidebar) | **Sin Acceso** (403 en Sidebar) |
| **50** | `/intranet/libretas` | **Redirección 308** → `/intranet/secretaria/libretas` | **Redirección 308** → `/intranet/secretaria/libretas` | **Redirección 308** → `/intranet/secretaria/libretas` | **Redirección 308** → `/intranet/secretaria/libretas` |

---

## 2. Desglose Detallado Ruta por Ruta (Matriz por Pantalla)

### Ruta 01: `/login`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/login`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Acceso Unificado Multirrol (`LoginView`) · Módulo M1 (Autenticación y Control de Acceso) · **Squad 1 — Core y Seguridad**.
   - **Propósito funcional general:** Autenticar a cualquier miembro de la comunidad educativa mediante correo institucional o DNI de 8 dígitos (conservando ceros a la izquierda), gestionar el bloqueo progresivo anti-fuerza bruta con contador regresivo (`MM:SS`), validar Turnstile anti-bot y presentar el selector de Perfil Activo cuando el usuario posee múltiples roles en `usuario_roles`.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-01`, `RF-02`, `RF-04`), [`matriz_rbac.md`](../03-arquitectura-y-diseno/seguridad-rbac/matriz-rbac.md), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P14), [`frontend/app/(intranet)/login/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/login/page.tsx), [`frontend/modules/squads/squad_1_core/components/LoginView.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_1_core/components/LoginView.tsx), [`backend/src/routes/auth.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/auth.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-01 / CU-SEG-01:** Inicio de sesión con Correo Institucional o DNI de 8 dígitos (`POST /api/v1/auth/login`) | Registro/Creación (Sesión JWT) | Ingresa con correo `@unsch.edu.pe` o DNI de 8 dígitos (`type="text"`). Visualiza input de usuario, contraseña con toggle `Eye`/`EyeOff`, detector `Bloq Mayús`, checkbox `Recordar mi usuario o DNI` y widget Cloudflare Turnstile. | Igual que Visión 1. Ingresa con su correo institucional o DNI de 8 dígitos y contraseña. | Ingresa con su DNI de 8 dígitos o correo registrado tras haber activado su vínculo familiar en `/activar-apoderado`. | Ingresa con su DNI de 8 dígitos o correo estudiantil y contraseña activa. |
| **RF-01 / CU-SEG-01:** Bloqueo temporal por intentos fallidos (`423 ACCOUNT_LOCKED` / `429 RATE_LIMITED`) | Restringido/Sin acceso (Seguridad) | Si supera los intentos fallidos, el botón `Ingresar a la Intranet` se deshabilita y muestra alerta roja con temporizador regresivo `MM:SS` (`retryAfterSeconds`). Mensaje no enumerativo. | Igual que Visión 1. | Igual que Visión 1. | Igual que Visión 1. |
| **RF-02 / CU-SEG-02:** Alerta por cierre automático de sesión por inactividad (`?reason=inactivity`) | Notificación | Si llega redirigido por expiración o inactividad (15 min), observa banner ámbar `Sesión finalizada por inactividad` y conserva `returnUrl` hacia su ruta de `/intranet/*`. | Igual que Visión 1. | Igual que Visión 1. | Igual que Visión 1. |
| **RF-04 / CU-SEG-04:** Modal de Selección de Perfil Activo Multirrol (`RadioGroup` de roles) | Configuración (Contexto de sesión) | Si tiene >1 rol en `usuario_roles` (ej. `DIRECTIVO` + `DOCENTE`), se abre el modal `Seleccione su Perfil Activo` antes de redirigir. Redirige por defecto a `/intranet` (o `/kiosco` si elige `PORTERIA`). | Si es `DOCENTE` y además `TUTOR_AULA` o `APODERADO`, elige su perfil activo en el modal y navega a `/intranet`. | Si solo tiene rol `APODERADO`, no ve el modal y entra directo a `/intranet`. Si además es personal del plantel, elige rol en el modal. | Entra directo a `/intranet` con rol `ESTUDIANTE` sin modal multirrol. |
| **RF-03, RF-05, RF-75:** Enlaces hacia autoservicio y verificador público | Lectura/Consulta (Navegación) | Dispone de botones hacia `/activar-cuenta`, `/recuperar-clave`, `/verificar` y `/`. | Dispone de botón `Activar cuenta de personal` (`/activar-cuenta`) y `¿Olvidaste tu contraseña?` (`/recuperar-clave`). | Dispone de botón `Soy apoderado (vínculo)` (`/activar-apoderado`) y `¿Olvidaste tu contraseña?`. | Dispone de enlace `¿Olvidaste tu contraseña?` (`/recuperar-clave`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** Ruta pública de entrada. No expone datos de ningún tenant hasta completar la validación de credenciales y emitir la cookie `HttpOnly` de sesión + `accessToken` JWT.
   - **Dependencias de estado o tiempo:** El campo identificador usa `type="text"` obligatorio para no truncar DNIs que inician en `0` (`RF-01`). Los mensajes de error son estrictamente no enumerativos (`Credenciales incorrectas o cuenta no habilitada`). Si `IS_TURNSTILE_ENABLED` está activo, el botón de envío exige token Turnstile válido.
   - **Discrepancias Documentación vs. Código:** En `ROLE_CATALOG` (`auth.types.ts`), todos los roles excepto `PORTERIA` tienen `defaultRedirect: '/intranet'` (`PORTERIA` redirige a `/kiosco`), cumpliendo con el Hub Central Unificado.

---

### Ruta 02: `/recuperar-clave`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/recuperar-clave`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Recuperar Contraseña Institucional (`SelfServiceView purpose="recover"`) · Módulo M1 (Autenticación y Control de Acceso) · **Squad 1 — Core y Seguridad**.
   - **Propósito funcional general:** Solicitar el envío de un token criptográfico de un solo uso (OTP) para restablecer la contraseña mediante código modular institucional (`0425892`) y correo electrónico o DNI de 8 dígitos, sin revelar si la cuenta existe (respuesta no enumerativa).
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-03`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P15), [`frontend/app/(intranet)/recuperar-clave/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/recuperar-clave/page.tsx), [`frontend/modules/squads/squad_1_core/components/SelfServiceView.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_1_core/components/SelfServiceView.tsx), [`backend/src/routes/auth.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/auth.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-03 / CU-SEG-03:** Solicitud de enlace/código de recuperación (`POST /api/v1/auth/forgot-password`) | Registro/Creación (Token OTP) | Ingresa `Código Modular` (pre-llenado `0425892`), `Correo institucional o DNI (8 dígitos)` y resuelve Turnstile (`action="forgot_password"`). Ejecuta botón `Enviar enlace de recuperación`. | Igual que Visión 1. | Igual que Visión 1 (usando su DNI de 8 dígitos o correo personal vinculado). | Igual que Visión 1 (usando su DNI de 8 dígitos o correo). |
| **RF-03 / CU-SEG-03:** Confirmación no enumerativa y enlace a `/restablecer-clave` | Notificación | Recibe pantalla de confirmación genérica indicando que, si la cuenta existe y está activa, se envió el código de un solo uso, con botón hacia `/restablecer-clave` y `/login`. | Igual que Visión 1. | Igual que Visión 1. | Igual que Visión 1. |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** Ruta pública sin sesión previa; aplica aislamiento por tenant mediante el campo `codigoModular` (`0425892`).
   - **Dependencias de estado o tiempo:** El token generado tiene vigencia temporal limitada (15 minutos en BD) y un solo uso.
   - **Discrepancias Documentación vs. Código:** Ninguna. El flujo valida DNI de 8 dígitos (`^\d{8}$`) o email válido con Zod antes de invocar al backend.

---

### Ruta 03: `/restablecer-clave`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/restablecer-clave`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Restablecer Contraseña (`SelfServiceView purpose="reset"`) · Módulo M1 (Autenticación y Control de Acceso) · **Squad 1 — Core y Seguridad**.
   - **Propósito funcional general:** Validar el token criptográfico de un solo uso recibido por correo (o pre-cargado vía query string `?token=...&codigo=...`) y definir una nueva contraseña institucional con medidor de fortaleza en tiempo real.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-03`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P15), [`frontend/app/(intranet)/restablecer-clave/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/restablecer-clave/page.tsx), [`frontend/modules/squads/squad_1_core/components/SelfServiceView.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_1_core/components/SelfServiceView.tsx).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-03 / CU-SEG-03:** Cambio de contraseña con token de un solo uso (`POST /api/v1/auth/reset-password`) | Edición (Credencial) | Completa `Código Modular`, `Token Criptográfico de Un Solo Uso` (auto-detectado desde `?token=`), `Nueva Contraseña` y `Confirmar Contraseña`. Visualiza medidor de fortaleza de 3 niveles (mínimo 8 caracteres, letra A-Z, número 0-9) y ejecuta `Guardar nueva contraseña`. | Igual que Visión 1. | Igual que Visión 1. | Igual que Visión 1. |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** Solo afecta al usuario propietario del token criptográfico dentro del tenant indicado por `codigoModular`.
   - **Dependencias de estado o tiempo:** Exige token vigente no consumido, contraseña de al menos 8 caracteres alfanuméricos y validación Turnstile (`action="reset_password"`). Al completarse, invalida las sesiones activas previas y registra auditoría `RESET_PASSWORD`.
   - **Discrepancias Documentación vs. Código:** Ninguna.

---

### Ruta 04: `/activar-cuenta`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/activar-cuenta`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Activar Cuenta Institucional de Personal (`SelfServiceView purpose="activate"`) · Módulo M2 (Gestión de Usuarios y Perfiles) · **Squad 1 — Core y Seguridad**.
   - **Propósito funcional general:** Permitir que el personal administrativo, directivo, docente, auxiliar o practicante invitado desde el Directorio de Usuarios active su cuenta por primera vez ingresando su token de invitación y definiendo su contraseña definitiva.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-05`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P15), [`frontend/app/(intranet)/activar-cuenta/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/activar-cuenta/page.tsx), [`frontend/modules/squads/squad_1_core/components/SelfServiceView.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_1_core/components/SelfServiceView.tsx).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-05 / CU-USR-01:** Activación inicial de cuenta de personal (`POST /api/v1/auth/activate`) | Edición (Activación de cuenta) | Personal administrativo/directivo invitado con estado `PENDIENTE_ACTIVACION` ingresa `Código Modular`, `Token Criptográfico de Un Solo Uso`, `Nueva Contraseña` y `Confirmar Contraseña`. Al activar, visualiza tarjeta `Titular de la Cuenta Institucional` con nombre, DNI, rol asignado y dependencia. | Docentes (`DOCENTE`, `DOCENTE_CONTRATADO`), tutores (`TUTOR_AULA`), auxiliares (`AUXILIAR`) y practicantes (`PRACTICANTE`) invitados activan su cuenta mediante su token de invitación. | **Restringido/Sin acceso:** Los apoderados tienen su propio flujo con consentimiento Ley 29733 en `/activar-apoderado`. | **Restringido/Sin acceso:** Destinado a personal institucional; si una cuenta de estudiante recibe token de activación en `usuarios`, el endpoint `/auth/activate` la procesa a nivel técnico, pero la UI la documenta como `Alta de Personal Invitado`. |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** Requiere poseer el token criptográfico generado al dar de alta al usuario en `POST /api/v1/users`.
   - **Dependencias de estado o tiempo:** La cuenta debe encontrarse en estado `PENDIENTE_ACTIVACION` y el token no debe haber expirado. Cambia el estado del usuario a `ACTIVO`.
   - **Discrepancias Documentación vs. Código:** Ninguna.

---

### Ruta 05: `/activar-apoderado`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/activar-apoderado`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Activar Acceso Familiar y Consentimiento Ley N.° 29733 (`SelfServiceView purpose="guardian"`) · Módulo M2 (Gestión de Usuarios y Perfiles) · **Squad 1 — Core y Seguridad**.
   - **Propósito funcional general:** Permitir que un padre de familia o apoderado previamente vinculado en el padrón físico de matrícula active su acceso al portal familiar mediante el enlace de invitación de un solo uso (72 h) recibido por correo, la creación de su contraseña y la aceptación expresa de la cláusula de tratamiento de datos personales de menores (Ley N.° 29733).
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-67`, `RF-75`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P15), [`frontend/app/(intranet)/activar-apoderado/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/activar-apoderado/page.tsx), [`frontend/modules/squads/squad_1_core/components/SelfServiceView.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_1_core/components/SelfServiceView.tsx), [`backend/src/routes/guardians.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/guardians.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-67 / RF-75 / CU-USR-08:** Consulta del texto oficial de consentimiento Ley N.° 29733 (`GET /api/v1/guardians/consent-text`) | Lectura/Consulta | Secretaría/Dirección envía previamente la invitación por correo desde `/intranet/administracion/apoderados`, pero no opera este formulario de autoservicio. | **Restringido/Sin acceso:** No aplica a docentes. | Visualiza el documento oficial de consentimiento Ley N.° 29733 con su código de versión (`v2026.1`), cláusulas de tratamiento de datos del menor y checkbox obligatorio `He leído y acepto expresamente la cláusula...`. | **Restringido/Sin acceso:** Un menor de edad no puede otorgar por sí mismo el consentimiento de patria potestad Ley N.° 29733. |
| **RF-75 / CU-USR-08:** Activación del vínculo familiar y firma de consentimiento (`POST /api/v1/guardians/activate`) | Registro/Creación (Activación y Consentimiento) | **Restringido/Sin acceso** (Solo genera la invitación en el panel administrativo). | **Restringido/Sin acceso.** | Abre el enlace del correo (prellena `Código Modular` y el token de invitación), ingresa `Nueva Contraseña` y `Confirmar Contraseña` y marca el checkbox de consentimiento Ley N.° 29733. El backend no recibe DNIs en este paso: la identidad ya se contrastó con la ficha verificada al vincular. Luego ingresa con su correo o DNI y la contraseña creada. | **Restringido/Sin acceso.** |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** Solo procesa vínculos en `estudiante_apoderados` que hayan sido previamente verificados físicamente por Secretaría/Dirección y tengan un token de invitación vigente.
   - **Dependencias de estado o tiempo:** Si `GET /api/v1/guardians/consent-text` falla o no carga (`!consentDoc`), el formulario bloquea la activación (`No se puede activar el acceso sin el texto oficial de consentimiento`). Registra en base de datos la versión del texto aceptado, fecha/hora e IP para cumplimiento de la Ley N.° 29733.
   - **Discrepancias Documentación vs. Código:** En `SelfServiceView.tsx`, los campos `dniApoderado` y `dniEstudiante` se validan en el cliente si se escriben, pero `submitSelfServiceFlow` envía al backend `{ codigoModular, token, nuevaClave, aceptaConsentimientoLey29733, versionTextoConsentimiento }`, ya que el backend resuelve la identidad directamente desde el hash del token de invitación.

---

### Ruta 06: `/intranet`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Hub Central de Intranet Multirrol (`IntranetHubView`) · Módulo Transversal M1 · **Squad 1 — Core y Seguridad** (con agregación de indicadores de los 5 Squads).
   - **Propósito funcional general:** Servir como punto de aterrizaje unificado tras el inicio de sesión para los 12 roles institucionales, mostrando saludo contextual, perfil activo conmutable, 4 tarjetas KPI dinámicas adaptadas al rol (`hub-kpis.service.ts`), grilla de módulos autorizados según `getAuthorizedNavItemsForRole`, accesos rápidos operativos y estado de seguridad de la sesión.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-02`, `RF-04`), [`plan-implementacion-rbac-sidebar.md`](planeacion-pantallas-y-sidebar/plan-implementacion-rbac-sidebar.md), [`frontend/app/(intranet)/intranet/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/page.tsx), [`frontend/modules/intranet/components/IntranetHubView.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/intranet/components/IntranetHubView.tsx), [`frontend/modules/intranet/services/hub-kpis.service.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/intranet/services/hub-kpis.service.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-04 / CU-SEG-04:** Visualización de 4 KPIs dinámicos por rol activo (`loadHubKpisForRole`) | Lectura/Consulta | **`SUPERADMIN`:** 1) Usuarios activos (`GET /users`), 2) Integridad auditoría SHA-256 (`GET /audit/verify-integrity`), 3) Año lectivo activo (`GET /school/config`), 4) Secciones activas.<br>**`DIRECTIVO`:** 1) Matrículas activas, 2) Alertas de riesgo alto (`GET /analytics/dropout-alerts`), 3) Avance docente (`GET /analytics/teacher-compliance`), 4) Documentos emitidos.<br>**`SECRETARIA`:** 1) Matrículas registradas, 2) Documentos emitidos (`GET /documents`), 3) Solicitudes pendientes (`GET /documents/requests/list`), 4) Secciones activas.<br>**`COORDINADOR_ACADEMICO`:** 1) Cumplimiento docente (%), 2) Alertas de deserción, 3) Cursos del plan, 4) Practicantes SSU.<br>**`PORTERIA`:** 1) Registros de asistencia hoy, 2) Tardanzas hoy, 3) Estado del Kiosco (`En línea`/`Modo local`), 4) No-lectivos próximos. | **`DOCENTE` / `DOCENTE_CONTRATADO`:** 1) Cursos en plan (`GET /curriculum/courses`), 2) Actividades programadas (`GET /curriculum/activities`), 3) Periodo activo, 4) Notificaciones sin leer.<br>**`TUTOR_AULA`:** 1) Estudiantes matriculados, 2) Faltas por justificar (`GET /attendance/records`), 3) Citas programadas (`GET /analytics/appointments`), 4) Comunicados activos.<br>**`AUXILIAR`:** 1) Registros de asistencia, 2) Faltas sin justificar, 3) Tardanzas registradas, 4) Secciones monitoreadas.<br>**`PRACTICANTE`:** 1) Horas SSU acumuladas (`GET /attendance/internships`), 2) Meta IS-480 (`120 h`), 3) Sesiones validadas, 4) Avance porcentual. | **`APODERADO`:** 1) Hijos vinculados (`GET /guardians/students`), 2) Notificaciones nuevas (`GET /notifications`), 3) Citas agendadas (`GET /analytics/appointments`), 4) Comunicados activos (`GET /portal/announcements`). | **`ESTUDIANTE`:** 1) Estado de matrícula (`Activa`), 2) Próximas actividades (`GET /curriculum/activities`), 3) Notificaciones sin leer (`GET /notifications`), 4) Comunicados vigentes (`GET /portal/announcements`). |
| **RF-04 / CU-SEG-04:** Grilla de Módulos Habilitados y Accesos Rápidos por Perfil | Lectura/Consulta (Navegación RBAC) | Visualiza tarjetas agrupadas por categoría (`Gestión y Configuración`, `Matrícula y Asistencia`, `Evaluación Académica`, `Analítica Institucional`, `Secretaría y Documentos`) filtradas exactamente para su rol activo. | Visualiza únicamente las tarjetas de módulos pedagógicos autorizados a su sub-rol (ej. Toma de asistencia, Planilla Modo Excel, Conclusiones, Actividades, Citas, Horas SSU). | Visualiza tarjetas de `Mis Calificaciones`, `Asistencia`, `Justificaciones`, `Carnés QR`, `Citas con Docentes`, `Libretas` y `Certificados`. | Visualiza tarjetas de `Mis Calificaciones`, `Asistencia`, `Carnés QR`, `Libretas` y `Certificados`. |
| **RF-02 / RF-04:** Conmutador de Rol Activo en el Header (`Select` de perfil activo) | Configuración (Contexto de sesión) | Si posee >1 rol en `user.roles`, puede cambiar de perfil activo en caliente desde el selector superior de `IntranetShell`, recalculando inmediatamente el Sidebar y los 4 KPIs sin reloguear. | Igual que Visión 1 si posee múltiples roles (ej. `DOCENTE` + `TUTOR_AULA` + `APODERADO`). | Solo ve el selector si además de `APODERADO` tiene otro rol institucional. | No ve selector de cambio de rol (perfil único `ESTUDIANTE`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** Todos los usuarios autenticados tienen acceso a `/intranet`. Cada petición de KPI consume las APIs reales con el JWT activo.
   - **Dependencias de estado o tiempo:** El monitor de inactividad de `IntranetShell` cierra la sesión automáticamente tras 15 minutos sin interacción (`RF-02`), mostrando una alerta preventiva durante los últimos 2 minutos.
   - **Discrepancias Documentación vs. Código:** En `hub-kpis.service.ts`, para `ESTUDIANTE` y `TUTOR_AULA`, algunas llamadas (`GET /academics/enrollments`, `GET /attendance/records`, `GET /curriculum/activities`) devuelven conteos globales del tenant porque dichos endpoints backend aún no filtran por `req.user.id` en SQL.

---

### Ruta 07: `/intranet/perfil`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/perfil`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Mi Perfil Institucional (`MyProfilePanel`) · Módulo M2 (Gestión de Usuarios y Perfiles) · **Squad 1 — Core y Seguridad**.
   - **Propósito funcional general:** Permitir a cualquier usuario autenticado consultar sus datos de identidad verificados (en modo solo lectura), actualizar sus datos de contacto (teléfono celular y dirección), cambiar su contraseña institucional validando su clave actual y, en el caso de apoderados, consultar la tabla de hijos/estudiantes vinculados.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-09`, `RF-68`, `RF-75`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P18), [`frontend/app/(intranet)/intranet/perfil/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/perfil/page.tsx), [`frontend/modules/squads/squad_1_core/components/MyProfilePanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_1_core/components/MyProfilePanel.tsx), [`backend/src/routes/users.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/users.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-09 / CU-USR-05:** Consulta de ficha de identidad institucional (`GET /api/v1/users/me/profile`) | Lectura/Consulta | Visualiza avatar con iniciales, nombre completo, username, correo institucional, DNI enmascarado (`****1234`) con botón toggle `Mostrar`/`Ocultar` para revelar su propio DNI completo, estado de cuenta (`ACTIVO`), último acceso, roles asignados y chip de permisos efectivos. | Igual que Visión 1. | Igual que Visión 1. | Igual que Visión 1. |
| **RF-09 / CU-USR-05:** Actualización de datos de contacto propios (`PATCH /api/v1/users/me/profile`) | Edición | Edita únicamente `Teléfono celular` (9 dígitos) y `Dirección de domicilio` (5 a 180 caracteres). Los campos de Nombres, Apellidos, Tipo/N.° de Documento y Correo están bloqueados (`disabled`). Botón `Guardar datos de contacto`. | Igual que Visión 1. | Igual que Visión 1. | Igual que Visión 1. |
| **RF-09 / CU-USR-05:** Cambio de contraseña desde sesión activa (`POST /api/v1/users/me/change-password`) | Edición (Seguridad) | Formulario con `Contraseña actual`, `Nueva contraseña` (mín. 8 caracteres, letra y número) y `Confirmar nueva contraseña`, con medidor de fortaleza y botón `Actualizar contraseña`. | Igual que Visión 1. | Igual que Visión 1. | Igual que Visión 1. |
| **RF-75 / CU-USR-08:** Tabla de Estudiantes Vinculados al Apoderado (`GET /api/v1/guardians/students`) | Lectura/Consulta | No se muestra (exclusivo cuando el usuario tiene rol `APODERADO`). | No se muestra (salvo que el docente también tenga rol `APODERADO`). | Visualiza tarjeta adicional `Estudiantes Vinculados a mi Cuenta` con tabla: `Estudiante`, `DNI (enmascarado)`, `Parentesco`, `Grado y Sección` y badge `Vínculo Verificado Ley N.° 29733`. | No se muestra. |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** Estricto Row-Level Security por token JWT (`req.user.id`). Cada usuario solo lee y modifica su propio perfil.
   - **Dependencias de estado o tiempo:** Los campos de identidad civil (nombres, apellidos, DNI) son inmutables para el propio usuario y solo pueden rectificarse por Secretaría/Dirección en el padrón oficial.
   - **Discrepancias Documentación vs. Código:** Ninguna. Cumple íntegramente `RF-09`.

---

### Ruta 08: `/intranet/notificaciones`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/notificaciones`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Centro de Notificaciones y Preferencias (`NotificationsCenterPanel`) · Módulo M2 (Gestión de Usuarios y Perfiles) · **Squad 1 — Core y Seguridad**.
   - **Propósito funcional general:** Centralizar todas las alertas académicas, de asistencia, seguridad y trámites dirigidas al usuario autenticado, permitiendo filtrarlas por estado/categoría, marcarlas como leídas (individual o masivamente) y configurar las preferencias de canal de recepción (Intranet vs. Correo electrónico).
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-76`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P21), [`frontend/app/(intranet)/intranet/notificaciones/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/notificaciones/page.tsx), [`frontend/modules/squads/squad_1_core/components/NotificationsCenterPanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_1_core/components/NotificationsCenterPanel.tsx), [`backend/src/routes/notifications.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/notifications.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-76 / CU-USR-09:** Bandeja de notificaciones internas (`GET /api/v1/notifications`) | Lectura/Consulta | Visualiza KPIs (`Total en bandeja`, `Sin leer`, `Alertas críticas`), filtros por estado (`Todas`, `No leídas`, `Leídas`), filtro por categoría (`SEGURIDAD`, `ASISTENCIA`, `CALIFICACIONES`, `TRAMITES`, `COMUNICADOS`) y buscador textual. Recibe alertas operativas, de auditoría y trámites. | Visualiza la misma interfaz filtrada a sus notificaciones personales (cierres de periodo, citas reservadas por padres, alertas de asistencia de su tutoría). | Visualiza alertas de ingreso/tardanza en portería (`RF-27`), alertas de inasistencias reiteradas (`RF-24`), publicación de notas (`RF-44`), citas convocadas por docentes (`RF-89`) y comunicados. | Visualiza notificaciones de nuevas actividades/tareas publicadas (`RF-79`), notas publicadas y comunicados institucionales. |
| **RF-76 / CU-USR-09:** Marcado de lectura individual y masivo (`PATCH /api/v1/notifications/:id/read` y `POST /api/v1/notifications/read-all`) | Edición | Botones `Marcar como leída` en cada ítem y botón global `Marcar todas como leídas`. | Igual que Visión 1. | Igual que Visión 1. | Igual que Visión 1. |
| **RF-76 / CU-USR-09:** Configuración de preferencias por canal (`GET` y `PUT /api/v1/notifications/preferences`) | Configuración | En la pestaña/sección de Preferencias, activa o desactiva switches de recepción por correo electrónico para Asistencia, Calificaciones, Comunicados y Seguridad (las alertas de Seguridad en intranet son obligatorias y no desactivables). | Igual que Visión 1. | Igual que Visión 1. | Igual que Visión 1. |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** Estricto Row-Level Security en SQL (`WHERE usuario_id = $1 AND tenant_id = $2`). Ningún usuario puede leer notificaciones ajenas.
   - **Dependencias de estado o tiempo:** Las notificaciones de seguridad y alertas críticas en intranet permanecen siempre activas por política institucional.
   - **Discrepancias Documentación vs. Código:** Ninguna.

---

### Ruta 09: `/intranet/administracion`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/administracion`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Consola Integrada de Administración, Seguridad y Configuración (`CoreModuleView`) · Módulos M1, M2, M3 y M12 · **Squad 1 — Core y Seguridad**.
   - **Propósito funcional general:** Concentrar en una vista maestra con 8 pestañas (`usuarios`, `roles`, `apoderados`, `anio-escolar`, `escalas`, `notificaciones`, `auditoria`, `perfil`) toda la gestión del núcleo institucional para administradores del sistema, directivos y secretaría.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-01` al `RF-14`, `RF-65` al `RF-68`, `RF-72`, `RF-73`, `RF-75`, `RF-76`), [`matriz_rbac.md`](../03-arquitectura-y-diseno/seguridad-rbac/matriz-rbac.md), [`frontend/app/(intranet)/intranet/administracion/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/administracion/page.tsx), [`frontend/modules/squads/squad_1_core/CoreModuleView.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_1_core/CoreModuleView.tsx).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-04 al RF-14, RF-65 al RF-76:** Acceso a la Consola Integrada de 8 Pestañas (`CoreModuleView`) | Configuración / Administración | **`SUPERADMIN` y `DIRECTIVO`:** Acceso total a las 8 pestañas (`Directorio de Usuarios`, `Roles y RBAC`, `Vínculos de Apoderados`, `Año Lectivo y Periodos`, `Escalas CNEB y Membrete`, `Notificaciones`, `Auditoría SHA-256`, `Mi Perfil`).<br>**`SECRETARIA`:** Tiene acceso a la ruta `/intranet/administracion`; opera con permisos de escritura en `Usuarios` y `Apoderados`, pero en las pestañas de `Roles`, `Año Escolar`, `Escalas` y `Auditoría` sus llamadas de lectura/escritura que exigen `config:manage` o `audit:read` son restringidas.<br>**`COORDINADOR_ACADEMICO` y `PORTERIA`:** **Restringido/Sin acceso** (`403 Forbidden` en `IntranetShell`). | **Restringido/Sin acceso:** Bloqueado por `IntranetShell` (`403 Forbidden`) y ausente del Sidebar. | **Restringido/Sin acceso:** Bloqueado por `IntranetShell` (`403 Forbidden`). | **Restringido/Sin acceso:** Bloqueado por `IntranetShell` (`403 Forbidden`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** `allowedRoles: ['SUPERADMIN', 'DIRECTIVO', 'SECRETARIA']` en `navigation.config.ts`.
   - **Dependencias de estado o tiempo:** Muestra en la cabecera el estado de la sesión activa, el rol activo y el código modular del tenant (`0425892`).
   - **Discrepancias Documentación vs. Código:** `CoreModuleView` renderiza las 8 pestañas sin ocultar las pestañas `Roles`, `Año Escolar`, `Escalas` ni `Auditoría` cuando el usuario activo es `SECRETARIA` (aunque los paneles individuales deshabilitan botones de edición y los endpoints backend `GET /audit/logs` y `PUT /school/*` bloquean a `SECRETARIA` con `403`).

---

### Ruta 10: `/intranet/administracion/usuarios`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/administracion/usuarios`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Directorio Institucional de Usuarios (`UsersDirectoryPanel`) · Módulo M2 (Gestión de Usuarios y Perfiles) · **Squad 1 — Core y Seguridad**.
   - **Propósito funcional general:** Administrar el ciclo de vida de las cuentas institucionales (alta con token de invitación, edición de datos y roles, cambio de estado activo/suspendido/baja sin borrado físico, importación masiva CSV y revelación auditada de DNI completo bajo la Ley N.° 29733).
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-05`, `RF-06`, `RF-08`, `RF-68`, `RF-72`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P16), [`frontend/app/(intranet)/intranet/administracion/usuarios/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/administracion/usuarios/page.tsx), [`frontend/modules/squads/squad_1_core/components/UsersDirectoryPanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_1_core/components/UsersDirectoryPanel.tsx), [`backend/src/routes/users.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/users.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-05, RF-06, RF-68 / CU-USR-01, CU-USR-02:** Listado y búsqueda de usuarios con DNI enmascarado (`GET /api/v1/users`) | Lectura/Consulta | **`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`:** Visualizan 4 KPIs (`Total usuarios`, `Cuentas activas`, `Pendientes de activación`, `Suspendidos/Inactivos`), buscador por nombre/correo/DNI, filtros por Rol (`12 roles`) y Estado (`ACTIVO`, `PENDIENTE_ACTIVACION`, `SUSPENDIDO`, `INACTIVO`), y tabla paginada con columnas: `Usuario`, `Documento (****1234)`, `Roles asignados`, `Estado`, `Último acceso` y `Acciones`.<br>**`COORDINADOR_ACADEMICO` y `PORTERIA`:** **Sin acceso** (`403`). | **Restringido/Sin acceso:** Bloqueado por `IntranetShell` (`403`) y por `requirePermission('users:read')` en backend. | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |
| **RF-05 / CU-USR-01:** Alta individual de usuario y emisión de token de invitación (`POST /api/v1/users`) | Registro/Creación | **`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`:** Botón `Nuevo Usuario` abre modal para registrar `Tipo de documento`, `Número de documento (8 dígitos)`, `Nombres`, `Apellido paterno`, `Apellido materno`, `Correo electrónico`, `Teléfono` y `Roles iniciales`. Genera token criptográfico de activación y enlace directo hacia `/activar-cuenta?token=...`. | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |
| **RF-06, RF-08 / CU-USR-02, CU-USR-04:** Edición de usuario, asignación de roles y baja lógica / suspensión (`PATCH /api/v1/users/:id/status` y `PUT /api/v1/users/:id/roles`) | Edición | **`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`:** Modifican datos del usuario y cambian su estado (`ACTIVO`, `SUSPENDIDO`, `INACTIVO`) con motivo obligatorio. **Nota de permiso en Roles:** La actualización de roles (`PUT /users/:id/roles`) exige `config:manage` en el backend, por lo que solo `SUPERADMIN` y `DIRECTIVO` pueden guardar cambios de roles (`SECRETARIA` recibe `403` si intenta alterar roles). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |
| **RF-68 / CU-AUD-04:** Revelación temporal de DNI completo con motivo auditado (`POST /api/v1/users/:id/reveal-document`) | Validación/Aprobación (Auditoría Ley 29733) | **`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`:** Al pulsar el icono de ojo junto a `****1234`, se abre un diálogo que exige ingresar un motivo justificado (mín. 5 caracteres). Llama al backend, registra un evento inmutable `REVEAL_SENSITIVE_DOCUMENT` en `logs_auditoria` y muestra el DNI completo durante 30 segundos antes de volver a ocultarlo automáticamente. | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |
| **RF-72 / CU-USR-06:** Importación masiva por lote CSV/Excel con validación previa (`POST /api/v1/users/import-batch`) | Registro/Creación / Descarga | **`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`:** Botón `Importación Masiva CSV` permite descargar la plantilla oficial, cargar archivo CSV, previsualizar filas válidas vs. filas con error de DNI/correo duplicado y confirmar la creación transaccional del lote. | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** Aislamiento multi-tenant (`tenant_id`). El usuario técnico `sistema` se excluye de las modificaciones.
   - **Dependencias de estado o tiempo:** Prohibido el borrado físico (`DELETE`) de usuarios (`RF-08`); toda desvinculación pasa a estado `INACTIVO` o `SUSPENDIDO` revocando sesiones activas. La revelación de DNI caduca en cliente a los 30 segundos (`RF-68`).
   - **Discrepancias Documentación vs. Código:** `SECRETARIA` tiene `users:write` pero no `config:manage`; en `UsersDirectoryPanel.tsx` el modal de edición muestra los checkboxes de roles a `SECRETARIA`, pero el endpoint `PUT /api/v1/users/:id/roles` exige `requirePermission('config:manage')`, rechazando el cambio de roles si lo ejecuta `SECRETARIA`.

---

### Ruta 11: `/intranet/administracion/roles`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/administracion/roles`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Matriz de Roles y Permisos RBAC (`RolesRbacPanel`) · Módulos M1 y M2 · **Squad 1 — Core y Seguridad**.
   - **Propósito funcional general:** Visualizar y administrar la matriz institucional de los 12 roles oficiales (`rol_usuario_enum`) frente a los 14 permisos granulares (`permisos_core` / `rol_permisos_core`), con protección anti-auto-bloqueo del rol `SUPERADMIN`.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-04`, `RF-73`), [`matriz_rbac.md`](../03-arquitectura-y-diseno/seguridad-rbac/matriz-rbac.md), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P17), [`frontend/app/(intranet)/intranet/administracion/roles/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/administracion/roles/page.tsx), [`frontend/modules/squads/squad_1_core/components/RolesRbacPanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_1_core/components/RolesRbacPanel.tsx), [`backend/src/routes/school.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/school.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-04, RF-73 / CU-SEG-04, CU-USR-07:** Consulta de los 12 roles, conteo de usuarios asignados y matriz de 14 permisos (`GET /api/v1/school/rbac-matrix`) | Lectura/Consulta | **`SUPERADMIN` y `DIRECTIVO`:** Visualizan catálogo lateral de los 12 roles oficiales con número de usuarios activos por rol, buscador de permisos por módulo (`Usuarios`, `Configuración`, `Matrícula`, `Asistencia`, `Calificaciones`, `Reportes`, `Documentos`, `Auditoría`, `Portal`) y switches de los 14 permisos (`users:read`, `users:write`, `config:manage`, `enrollment:manage`, `attendance:manage`, `grades:write`, `grades:close`, `reports:read`, `documents:issue`, `audit:read`, `portal:publish`, `ssu:manage`, `appointments:manage`, `notifications:send`).<br>**`SECRETARIA`, `COORDINADOR_ACADEMICO`, `PORTERIA`:** **Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |
| **RF-73 / CU-USR-07:** Modificación de permisos asignados a un rol (`PUT /api/v1/school/rbac-matrix/:rolCodigo`) | Configuración | **`SUPERADMIN`:** Puede activar/desactivar permisos sobre los 11 roles operativos y guardar cambios (`Guardar matriz RBAC`). Los permisos críticos de `SUPERADMIN` están bloqueados contra desactivación para evitar auto-bloqueo.<br>**`DIRECTIVO`:** En UI (`RolesRbacPanel.tsx`), `canEditMatrix` está restringido a `activeRole === 'SUPERADMIN'`, por lo que `DIRECTIVO` observa la matriz en **Modo Solo Lectura**. | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** Ruta permitida en Sidebar únicamente a `['SUPERADMIN', 'DIRECTIVO']`.
   - **Dependencias de estado o tiempo:** El rol `SUPERADMIN` conserva siempre los 14 permisos por regla de integridad en frontend y backend. Cada cambio de matriz registra evento `UPDATE_RBAC_MATRIX` en `logs_auditoria`.
   - **Discrepancias Documentación vs. Código:** En el backend (`school.routes.ts`), `PUT /school/rbac-matrix/:codigo` verifica `requirePermission('config:manage')` (que poseen tanto `SUPERADMIN` como `DIRECTIVO`), mientras que el frontend (`RolesRbacPanel.tsx`) restringe la edición exclusivamente a `SUPERADMIN` para mayor seguridad operativa.

---

### Ruta 12: `/intranet/administracion/apoderados`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/administracion/apoderados`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Gestión de Vínculos Familiares y Apoderados (`GuardiansManagementPanel`) · Módulo M2 (Gestión de Usuarios y Perfiles) · **Squad 1 — Core y Seguridad**.
   - **Propósito funcional general:** Registrar y verificar los vínculos familiares (`estudiante_apoderados`) contra el padrón físico de matrícula, emitir códigos de invitación de un solo uso para que los padres activen su acceso en `/activar-apoderado` y auditar el estado de aceptación del consentimiento Ley N.° 29733.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-67`, `RF-68`, `RF-75`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P16/P15), [`frontend/app/(intranet)/intranet/administracion/apoderados/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/administracion/apoderados/page.tsx), [`frontend/modules/squads/squad_1_core/components/GuardiansManagementPanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_1_core/components/GuardiansManagementPanel.tsx), [`backend/src/routes/guardians.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/guardians.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-75 / CU-USR-08:** Listado de vínculos apoderado-estudiante y estado de consentimiento Ley 29733 (`GET /api/v1/guardians/links`) | Lectura/Consulta | **`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`:** Visualizan KPIs (`Total vínculos`, `Consentimiento Ley 29733 firmado`, `Pendientes de activación`, `Apoderados titulares`), filtros por estado de verificación y tabla con columnas: `Apoderado (DNI enmascarado)`, `Estudiante vinculado`, `Grado y Sección`, `Parentesco`, `Titularidad`, `Estado Vínculo / Consentimiento Ley 29733` y `Acciones`.<br>**`COORDINADOR_ACADEMICO` y `PORTERIA`:** **Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403` — el apoderado ve sus propios hijos vinculados en `/intranet/perfil` y `/intranet/mis-calificaciones`). | **Restringido/Sin acceso** (`403`). |
| **RF-75 / CU-USR-08:** Creación de vínculo familiar verificado y generación de token de invitación (`POST /api/v1/guardians/links` y `POST /api/v1/guardians/links/:id/invite`) | Registro/Creación | **`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`:** Registran nuevo vínculo indicando DNI/datos del apoderado, estudiante matriculado, parentesco (`PADRE`, `MADRE`, `TUTOR_LEGAL`, `ABUELO`, `HERMANO_MAYOR`, `OTRO`), código de ficha física verificada y si es apoderado principal. Envían la invitación por correo (`POST /api/v1/guardians/invitations`), que contiene el enlace de un solo uso hacia `/activar-apoderado?codigo=...&token=...`. | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** `allowedRoles: ['SUPERADMIN', 'DIRECTIVO', 'SECRETARIA']`; en backend exige `requirePermission('users:read')` para listar y `requirePermission('users:write')` para crear/invitar.
   - **Dependencias de estado o tiempo:** Ningún apoderado puede consultar notas ni asistencia de un menor mientras su vínculo no esté verificado y no haya firmado el consentimiento Ley N.° 29733 (`RF-67`, `RF-75`).
   - **Discrepancias Documentación vs. Código:** Ninguna.

---

### Ruta 13: `/intranet/administracion/anio-escolar`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/administracion/anio-escolar`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Configuración del Año Escolar, Periodos y Calendario (`SchoolConfigPanel`) · Módulo M3 (Configuración Académica e Institucional) · **Squad 1 — Core y Seguridad**.
   - **Propósito funcional general:** Configurar la ficha institucional del plantel, gestionar la apertura y cierre de años lectivos y periodos académicos (bimestres/trimestres), administrar la estructura de grados/secciones/aforos y registrar días no lectivos o feriados en el calendario escolar.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-07`, `RF-10`, `RF-11`, `RF-12`, `RF-14`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P19), [`frontend/app/(intranet)/intranet/administracion/anio-escolar/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/administracion/anio-escolar/page.tsx), [`frontend/modules/squads/squad_1_core/components/SchoolConfigPanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_1_core/components/SchoolConfigPanel.tsx), [`backend/src/routes/school.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/school.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-10, RF-11, RF-12, RF-14:** Consulta de configuración escolar, bimestres, secciones y feriados (`GET /api/v1/school/config`) | Lectura/Consulta | **`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`:** Visualizan datos del plantel (Nombre, Código Modular `0425892`, UGEL Huamanga, Resolución), año lectivo activo (`2026`), tabla de periodos académicos (fechas de inicio/fin y estado `Abierto`/`Cerrado`), tabla de secciones con vacantes máximas y tutor asignado, y listado de días no lectivos.<br>**`SECRETARIA` y `PORTERIA`:** **Sin acceso** a esta ruta directa (`403` en `IntranetShell`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |
| **RF-10, RF-14 / CU-CFG-01, CU-CFG-05:** Edición de datos institucionales y apertura/cierre de periodos (`PUT /api/v1/school/config` y `PATCH /api/v1/school/periods/:id/toggle-close`) | Configuración | **`SUPERADMIN` y `DIRECTIVO`:** Editan datos institucionales y ejecutan el botón `Cerrar periodo` / `Reabrir periodo` sobre cada bimestre.<br>**`COORDINADOR_ACADEMICO`:** Observa la pantalla en **Modo Solo Lectura** (`canEdit = false` y el backend exige `requirePermission('config:manage')`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |
| **RF-07, RF-11, RF-12 / CU-CFG-02, CU-CFG-03:** Creación de secciones/aforos, asignación de tutor y registro de días no lectivos (`POST /api/v1/school/sections`, `POST /api/v1/school/non-teaching-days`, `DELETE /api/v1/school/non-teaching-days/:id`) | Registro/Creación / Edición | **`SUPERADMIN` y `DIRECTIVO`:** Crean nuevas secciones (`INICIAL`, `PRIMARIA`, `SECUNDARIA`, grado, letra, turno, aforo máximo y docente tutor), y agregan o eliminan días no lectivos (`FERIADO_NACIONAL`, `FERIADO_REGIONAL`, `SUSPENSION_INSTITUCIONAL`, `VACACIONES`).<br>**`COORDINADOR_ACADEMICO`:** Solo lectura. | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** `allowedRoles: ['SUPERADMIN', 'DIRECTIVO', 'COORDINADOR_ACADEMICO']`. Mutaciones restringidas por `requirePermission('config:manage')`.
   - **Dependencias de estado o tiempo:** Al cerrar un periodo académico (`cerrado = true`), el backend bloquea inmediatamente `PATCH /api/v1/grades/batch` para ese bimestre (`RF-42`). Los días no lectivos registrados aquí se excluyen automáticamente del cálculo del mapa de calor diario de asistencia (`RF-48`) y de la toma diaria en aula (`RF-20`).
   - **Discrepancias Documentación vs. Código:** Según `estado-real-rf-2026-11-22.md`, `RF-07` permite asignar tutor por sección, pero falta una matriz completa de asignación docente × área curricular × sección (hoy `cursos.docente_id` o `evaluaciones.docente_id` cumplen ese rol parcialmente).

---

### Ruta 14: `/intranet/administracion/escalas`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/administracion/escalas`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Escalas de Calificación CNEB, Reglas de Redondeo y Membrete Oficial (`GradingScalesPanel`) · Módulo M3 (Configuración Académica e Institucional) · **Squad 1 — Core y Seguridad**.
   - **Propósito funcional general:** Parametrizar los rangos de equivalencia entre la escala literal CNEB (`AD`, `A`, `B`, `C`) y la escala vigesimal (`00`–`20`), definir la regla institucional de redondeo y umbral aprobatorio, y configurar el membrete oficial que encabeza las libretas, actas y certificados PDF.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-13`, `RF-14`, `RF-46`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P20), [`frontend/app/(intranet)/intranet/administracion/escalas/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/administracion/escalas/page.tsx), [`frontend/modules/squads/squad_1_core/components/GradingScalesPanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_1_core/components/GradingScalesPanel.tsx), [`backend/src/routes/school.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/school.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-13, RF-46 / CU-CFG-04:** Consulta y edición de rangos de equivalencia CNEB ↔ Vigesimal y simulador de conversión (`GET` y `PUT /api/v1/school/grading-scales`) | Configuración | **`SUPERADMIN` y `DIRECTIVO`:** Visualizan y editan la tabla de equivalencias (`AD: 18–20`, `A: 14–17`, `B: 11–13`, `C: 00–10`), la nota mínima aprobatoria (`11`), el modo de redondeo (`HALF_UP` al entero o un decimal), la obligatoriedad de conclusión descriptiva cuando el logro es `C` (`RF-39`) y los textos del membrete oficial con vista previa en vivo.<br>**`COORDINADOR_ACADEMICO`:** Visualiza la escala, el simulador de conversión y la vista previa del membrete en **Modo Solo Lectura**.<br>**`SECRETARIA` y `PORTERIA`:** **Sin acceso** (`403`). | **Restringido/Sin acceso** (`403` — los docentes ven la leyenda CNEB directamente dentro de `/intranet/calificaciones/planilla`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** `allowedRoles: ['SUPERADMIN', 'DIRECTIVO', 'COORDINADOR_ACADEMICO']`. Escritura protegida por `requirePermission('config:manage')`.
   - **Dependencias de estado o tiempo:** Valida que los rangos vigesimales de `C`, `B`, `A` y `AD` sean contiguos y cubran exactamente de `0` a `20` sin solapamientos.
   - **Discrepancias Documentación vs. Código:** Ninguna.

---

### Ruta 15: `/intranet/auditoria`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/auditoria`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Auditoría Inmutable SHA-256 y Cumplimiento Ley N.° 29733 (`AuditChainPanel`) · Módulo M12 (Auditoría y Cumplimiento Legal) · **Squad 1 — Core y Seguridad**.
   - **Propósito funcional general:** Auditar la bitácora inmutable de transacciones críticas (`logs_auditoria`), ejecutar el verificador criptográfico de la cadena de hashes SHA-256 (`hash_anterior` → `hash_actual`), inspeccionar el diff JSON (`datos_anteriores` vs. `datos_nuevos`) y exportar reportes de cumplimiento legal.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-65`, `RF-66`, `RF-67`, `RF-68`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P22), [`frontend/app/(intranet)/intranet/auditoria/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/auditoria/page.tsx), [`frontend/modules/squads/squad_1_core/components/AuditChainPanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_1_core/components/AuditChainPanel.tsx), [`backend/src/routes/audit.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/audit.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-65, RF-66 / CU-AUD-01, CU-AUD-02:** Consulta y filtrado de la bitácora inmutable (`GET /api/v1/audit/logs`) | Lectura/Consulta | **`SUPERADMIN` y `DIRECTIVO`:** Visualizan KPIs (`Eventos registrados`, `Estado cadena SHA-256`, `Revelaciones DNI Ley 29733`, `Cambios de notas/seguridad`), filtros por módulo (`auth`, `usuarios`, `configuracion`, `matricula`, `asistencia`, `calificaciones`, `documentos`, `portal`), filtro por acción, buscador y tabla con: `Fecha/Hora`, `Actor`, `Módulo / Acción`, `Entidad afectada`, `IP Origen`, `Eslabón SHA-256 (hash_anterior → hash_actual)` y botón `Ver Diff JSON`.<br>**`SECRETARIA`, `COORDINADOR_ACADEMICO`, `PORTERIA`:** **Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |
| **RF-65 / CU-AUD-02:** Verificación criptográfica de integridad de la cadena SHA-256 (`GET /api/v1/audit/verify-integrity`) | Validación/Aprobación | **`SUPERADMIN` y `DIRECTIVO`:** Botón `Verificar Cadena SHA-256` recalcula en el servidor todos los eslabones de `logs_auditoria` y reporta `Cadena Íntegra (0 alteraciones)` o identifica el `id` exacto del eslabón roto. | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |
| **RF-65, RF-67:** Exportación CSV de bitácora de auditoría | Descarga/Exportación | **`SUPERADMIN` y `DIRECTIVO`:** Botón `Exportar CSV` descarga los registros filtrados con sus hashes SHA-256 para fiscalización externa. | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** Exclusivo para `['SUPERADMIN', 'DIRECTIVO']` en frontend y protegido por `requirePermission('audit:read')` en backend.
   - **Dependencias de estado o tiempo:** La tabla PostgreSQL `logs_auditoria` es *append-only* y posee el trigger `trg_logs_auditoria_inmutable` que lanza una excepción a nivel de motor de base de datos ante cualquier intento de `UPDATE` o `DELETE` (`RF-65`).
   - **Discrepancias Documentación vs. Código:** Ninguna.

---

### Rutas 16, 17 y 18: Alias de Redirección Administrativa (`/intranet/usuarios`, `/intranet/configuracion/anio-escolar`, `/intranet/configuracion/escalas`)

#### Ruta 16: `/intranet/usuarios`
1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/usuarios`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Redirección permanente a `/intranet/administracion` · Módulo M2 · **Squad 1 — Core y Seguridad**.
   - **Propósito funcional general:** Mantener compatibilidad con enlaces antiguos hacia la gestión de usuarios redirigiendo mediante HTTP 308 (`permanentRedirect('/intranet/administracion')`).
   - **Documentos fuente consultados:** [`frontend/app/(intranet)/intranet/usuarios/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/usuarios/page.tsx).
2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-05, RF-06:** Redirección canónica hacia Consola de Administración | Lectura/Consulta (Redirección 308) | Redirige a `/intranet/administracion` (`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA` acceden; `COORDINADOR_ACADEMICO` y `PORTERIA` reciben `403`). | Redirige a `/intranet/administracion`, donde `IntranetShell` bloquea con `403`. | Redirige a `/intranet/administracion`, donde `IntranetShell` bloquea con `403`. | Redirige a `/intranet/administracion`, donde `IntranetShell` bloquea con `403`. |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** Aplica el guard de la ruta destino (`/intranet/administracion`).
   - **Dependencias de estado o tiempo:** Ninguna.
   - **Discrepancias Documentación vs. Código:** Redirige a `/intranet/administracion` en lugar de la ruta granular `/intranet/administracion/usuarios`.

---

#### Ruta 17: `/intranet/configuracion/anio-escolar`
1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/configuracion/anio-escolar`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Redirección permanente a `/intranet/administracion/anio-escolar` · Módulo M3 · **Squad 1 — Core y Seguridad**.
   - **Propósito funcional general:** Redirigir enlaces legacy de configuración de año escolar hacia la ruta canónica `/intranet/administracion/anio-escolar`.
   - **Documentos fuente consultados:** [`frontend/app/(intranet)/intranet/configuracion/anio-escolar/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/configuracion/anio-escolar/page.tsx).
2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-10, RF-11, RF-12:** Redirección canónica a Año Escolar | Lectura/Consulta (Redirección 308) | Redirige a `/intranet/administracion/anio-escolar` (`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`). | Redirige y termina en `403`. | Redirige y termina en `403`. | Redirige y termina en `403`. |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance / Dependencias / Discrepancias:** Hereda íntegramente las reglas de la Ruta 13 (`/intranet/administracion/anio-escolar`).

---

#### Ruta 18: `/intranet/configuracion/escalas`
1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/configuracion/escalas`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Redirección permanente a `/intranet/administracion/escalas` · Módulo M3 · **Squad 1 — Core y Seguridad**.
   - **Propósito funcional general:** Redirigir enlaces legacy de escalas de calificación hacia la ruta canónica `/intranet/administracion/escalas`.
   - **Documentos fuente consultados:** [`frontend/app/(intranet)/intranet/configuracion/escalas/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/configuracion/escalas/page.tsx).
2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-13:** Redirección canónica a Escalas CNEB | Lectura/Consulta (Redirección 308) | Redirige a `/intranet/administracion/escalas` (`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`). | Redirige y termina en `403`. | Redirige y termina en `403`. | Redirige y termina en `403`. |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance / Dependencias / Discrepancias:** Hereda íntegramente las reglas de la Ruta 14 (`/intranet/administracion/escalas`).

---

### Ruta 19: `/intranet/asistencia`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/asistencia`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Resumen Operativo de Matrícula, Asistencia y Control (`AsistenciaModuleView`) · Módulos M4, M5, M6 y M7 · **Squad 2 — Matrícula y Asistencia**.
   - **Propósito funcional general:** Presentar una consola ejecutiva y punto de entrada al módulo del Squad 2 con 4 KPIs operativos en tiempo real (Matrícula activa, Registros de asistencia hoy, Prácticas SSU IS-480 y Jornada laboral docente), tarjetas de navegación hacia las 9 pantallas granulares y tabla con los últimos 8 registros de asistencia del día.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-15` al `RF-35`, `RF-74`, `RF-77`, `RF-78`), [`matriz_rbac.md`](../03-arquitectura-y-diseno/seguridad-rbac/matriz-rbac.md), [`frontend/app/(intranet)/intranet/asistencia/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/asistencia/page.tsx), [`frontend/modules/squads/squad_2_asistencia/AsistenciaModuleView.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_2_asistencia/AsistenciaModuleView.tsx), [`backend/src/routes/attendance.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/attendance.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-15 al RF-35:** Visualización de 4 KPIs agregados y tabla de últimos 8 registros de asistencia del día (`GET /academics/enrollments`, `GET /attendance/records`, `GET /attendance/internships`, `GET /attendance/teachers/workday`) | Lectura/Consulta | **`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`, `COORDINADOR_ACADEMICO`, `PORTERIA`:** Visualizan los 4 KPIs globales (`Matrícula activa`, `Registros hoy` con conteo de presentes/tardanzas/faltas, `Prácticas SSU` con horas validadas y `Jornada docente` con asistencia del día) y la tabla `Últimos registros de asistencia del día` (`Estudiante`, `Sección`, `Origen AULA/PORTERIA_QR`, `Hora`, `Estado`). | **`DOCENTE`, `DOCENTE_CONTRATADO`, `TUTOR_AULA`, `AUXILIAR`, `PRACTICANTE`:** Visualizan los mismos 4 KPIs y los últimos 8 registros de asistencia cargados por `GET /attendance/records`. (La llamada `GET /attendance/teachers/workday` falla silenciosamente para roles docentes porque exige rol administrativo, mostrando `0` en el 4.° KPI). | **`APODERADO`:** Tiene acceso en `navigation.config.ts` (`allowedRoles` incluye los 12 roles). Visualiza la vista resumen y la tabla de últimos registros de asistencia sin filtro por hijo vinculado. | **`ESTUDIANTE`:** Tiene acceso en `navigation.config.ts`. Visualiza la vista resumen sin filtro por matrícula propia. |
| **RF-04:** Grilla de 9 Tarjetas de Acceso a Sub-rutas del Squad 2 | Lectura/Consulta (Navegación) | Visualiza las 9 tarjetas hacia `/intranet/matricula`, `/intranet/matricula/nominas`, `/intranet/asistencia/aula`, `/intranet/asistencia/justificaciones`, `/intranet/asistencia/carnes`, `/kiosco`, `/intranet/practicantes/horas`, `/intranet/practicantes/fichas` y `/intranet/docentes/jornada`. | Visualiza las 9 tarjetas en el cuerpo de la página, aunque al pulsar en rutas no autorizadas a su sub-rol (ej. `/intranet/matricula` o `/intranet/docentes/jornada`), `IntranetShell` intercepta con `403`. | Visualiza las 9 tarjetas en el cuerpo de la página; solo puede entrar a las autorizadas en `navigation.config.ts` (`/intranet/asistencia/justificaciones` y `/intranet/asistencia/carnes`). | Visualiza las 9 tarjetas; solo puede entrar a `/intranet/asistencia/carnes`. |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** En `navigation.config.ts`, el ítem `asistencia-hub` (`/intranet/asistencia`) tiene los 12 roles en `allowedRoles`.
   - **Dependencias de estado o tiempo:** Filtra los registros de asistencia por la fecha actual (`todayIso()`).
   - **Discrepancias Documentación vs. Código:** **Brecha de privacidad / RLS (Hallazgo H5):** `GET /api/v1/attendance/records` y `GET /api/v1/academics/enrollments` solo exigen `authenticateJwt` sin filtrar por `req.user.id` cuando el solicitante es `APODERADO` o `ESTUDIANTE`. Por ello, un padre o alumno que entra a `/intranet/asistencia` ve los últimos 8 registros de asistencia del plantel en lugar de solo los suyos o los de sus hijos vinculados. Además, las 9 tarjetas de `SCREEN_CARDS` en `AsistenciaModuleView.tsx` no se filtran según `activeRole`.

---

### Ruta 20: `/intranet/matricula`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/matricula`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Padrón de Matrícula, Vacantes, Traslados y Retiros (`MatriculaPadronPanel defaultTab="padron"`) · Módulo M4 (Matrícula y Gestión de Secciones) · **Squad 2 — Matrícula y Asistencia**.
   - **Propósito funcional general:** Gestionar el proceso anual de matrícula (regular y extemporánea), controlar el semáforo de vacantes y aforo máximo por sección, vincular apoderados durante la matrícula y registrar traslados o retiros con liberación automática de vacante.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-15`, `RF-16`, `RF-17`, `RF-18`, `RF-68`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P23), [`frontend/app/(intranet)/intranet/matricula/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/matricula/page.tsx), [`frontend/modules/squads/squad_2_asistencia/components/MatriculaPadronPanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_2_asistencia/components/MatriculaPadronPanel.tsx), [`backend/src/routes/academics.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/academics.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-15, RF-17 / CU-MAT-01, CU-MAT-03:** Consulta del padrón general de matrícula y semáforo de vacantes por sección (`GET /api/v1/academics/enrollments` y `GET /api/v1/academics/sections`) | Lectura/Consulta | **`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`, `COORDINADOR_ACADEMICO`:** Visualizan 4 KPIs (`Matriculados activos`, `Vacantes disponibles`, `Matrículas extemporáneas`, `Traslados / Retiros`), tarjetas de ocupación de aforo por sección (`ocupados / aforo_maximo` con barra de progreso verde/ámbar/roja), filtros por nivel, sección, estado (`REGULAR`, `EXTEMPORANEA`, `TRASLADADO`, `RETIRADO`) y buscador por estudiante/código SIAGIE.<br>**`PORTERIA`:** **Sin acceso** (`403`). | **Restringido/Sin acceso** (`403` en `IntranetShell` — los docentes consultan sus listas en `/intranet/matricula/nominas`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |
| **RF-15, RF-16 / CU-MAT-01, CU-MAT-02:** Registro de nueva matrícula regular o extemporánea con validación de vacantes y duplicidad (`POST /api/v1/academics/enrollments`) | Registro/Creación | **`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`:** Botón `Nueva Matrícula` abre modal para registrar datos del estudiante (`DNI 8 dígitos`, `Código SIAGIE`, `Nombres`, `Apellidos`, `Fecha de nacimiento`, `Sexo`), seleccionar sección con vacantes libres, modalidad (`REGULAR` o `EXTEMPORANEA`) y observaciones.<br>**`COORDINADOR_ACADEMICO`:** El backend exige `requireRoles(['SUPERADMIN', 'DIRECTIVO', 'SECRETARIA'])`, por lo que `COORDINADOR_ACADEMICO` solo tiene **Lectura/Consulta** (`403` si intenta crear matrícula). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |
| **RF-18 / CU-MAT-04:** Cambio de sección, traslado externo o retiro con liberación de vacante (`PATCH /api/v1/academics/enrollments/:id`) | Edición | **`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`:** Desde la fila del estudiante ejecutan `Cambiar estado / Traslado` (`REGULAR`, `EXTEMPORANEA`, `TRASLADADO`, `RETIRADO`) o reasignan `seccionId` con motivo obligatorio. Al pasar a `TRASLADADO` o `RETIRADO`, el contador de vacantes ocupadas de la sección disminuye automáticamente.<br>**`COORDINADOR_ACADEMICO`:** Solo lectura. | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** `allowedRoles: ['SUPERADMIN', 'DIRECTIVO', 'SECRETARIA', 'COORDINADOR_ACADEMICO']`. Escritura en backend limitada a `['SUPERADMIN', 'DIRECTIVO', 'SECRETARIA']`.
   - **Dependencias de estado o tiempo:** El backend valida en transacción (`FOR UPDATE` sobre `grados_secciones`) que la sección no supere `aforo_maximo` (`422 SECTION_FULL`, `RF-17`) y que el estudiante no tenga otra matrícula activa en el mismo año lectivo (`409 ALREADY_ENROLLED`, `RF-16`).
   - **Discrepancias Documentación vs. Código:** En `MatriculaPadronPanel.tsx` el botón `Nueva Matrícula` no se oculta explícitamente para `COORDINADOR_ACADEMICO`, aunque el backend bloquea correctamente el `POST` con `403`.

---

### Ruta 21: `/intranet/matricula/nominas`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/matricula/nominas`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Nóminas Oficiales por Sección e Importación Masiva (`MatriculaPadronPanel defaultTab="nomina"`) · Módulo M4 (Matrícula y Gestión de Secciones) · **Squad 2 — Matrícula y Asistencia**.
   - **Propósito funcional general:** Consultar, imprimir y exportar en CSV/Excel las nóminas oficiales de estudiantes matriculados ordenadas alfabéticamente por sección, así como ejecutar la carga masiva de matrículas por lote CSV con pre-validación.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-19`, `RF-78`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P23), [`frontend/app/(intranet)/intranet/matricula/nominas/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/matricula/nominas/page.tsx), [`frontend/modules/squads/squad_2_asistencia/components/MatriculaPadronPanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_2_asistencia/components/MatriculaPadronPanel.tsx), [`backend/src/routes/academics.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/academics.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-19 / CU-MAT-05:** Consulta y exportación CSV/impresión de nómina oficial por sección (`GET /api/v1/academics/enrollments`) | Lectura/Consulta / Descarga/Exportación | **`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`, `COORDINADOR_ACADEMICO`:** Seleccionan cualquier sección del plantel, visualizan la nómina numerada en orden alfabético (`N.° Orden`, `Apellidos y Nombres`, `DNI enmascarado`, `Código SIAGIE`, `Condición`, `Fecha matrícula`) y ejecutan `Exportar Nómina CSV` o `Imprimir Nómina Oficial`. | **`DOCENTE`, `DOCENTE_CONTRATADO`, `TUTOR_AULA`:** Tienen acceso de **Solo Lectura y Descarga CSV** a las nóminas de sección.<br>**`AUXILIAR` y `PRACTICANTE`:** **Sin acceso** (`403` en `IntranetShell`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |
| **RF-78 / CU-MAT-06:** Importación masiva de padrón de matrícula desde plantilla CSV (`POST /api/v1/academics/enrollments/import-batch`) | Registro/Creación (Lote) | **`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`:** En la pestaña `Importación Masiva`, descargan la plantilla CSV, cargan el archivo de alumnos, revisan el validador previo (DNIs de 8 dígitos, códigos SIAGIE, aforo disponible) y ejecutan el alta masiva.<br>**`COORDINADOR_ACADEMICO`:** Bloqueado en backend (`403`). | **Restringido/Sin acceso:** Si un docente cambia a la pestaña `Importación Masiva` o `Padrón` dentro del componente compartido `MatriculaPadronPanel`, el backend rechaza cualquier intento de `POST` o `PATCH` con `403`. | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** `allowedRoles: ['SUPERADMIN', 'DIRECTIVO', 'SECRETARIA', 'COORDINADOR_ACADEMICO', 'DOCENTE', 'DOCENTE_CONTRATADO', 'TUTOR_AULA']`.
   - **Dependencias de estado o tiempo:** Las nóminas oficiales solo incluyen matrículas en estado `REGULAR` o `EXTEMPORANEA` del año lectivo activo.
   - **Discrepancias Documentación vs. Código:** `MatriculaPadronPanel.tsx` comparte las 3 pestañas (`Padrón y Vacantes`, `Nómina Oficial por Sección`, `Importación Masiva CSV`) entre `/intranet/matricula` y `/intranet/matricula/nominas` sin ocultar las pestañas de creación/importación ni filtrar las secciones por docente asignado cuando accede un `DOCENTE` o `TUTOR_AULA`.

---

### Ruta 22: `/intranet/asistencia/aula`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/asistencia/aula`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Toma Diaria de Asistencia en Aula y Alertas por Inasistencia (`AsistenciaAulaPanel defaultTab="toma-diaria" mode="toma-diaria"`) · Módulo M5 (Control de Asistencia Escolar y Kiosco QR) · **Squad 2 — Matrícula y Asistencia**.
   - **Propósito funcional general:** Permitir a docentes, tutores y auxiliares pasar lista diaria por sección con marcado rápido de un clic ("Todos Presentes"), registrar estados (`PRESENTE`, `TARDANZA`, `FALTA_INJUSTIFICADA`, `FALTA_JUSTIFICADA`), bloquear el registro en días no lectivos y visualizar el monitor de alertas por inasistencias reiteradas (`≥ 3` o `≥ 5` faltas).
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-20`, `RF-23`, `RF-24`, `RF-27`, `RF-77`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P24), [`frontend/app/(intranet)/intranet/asistencia/aula/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/asistencia/aula/page.tsx), [`frontend/modules/squads/squad_2_asistencia/components/AsistenciaAulaPanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_2_asistencia/components/AsistenciaAulaPanel.tsx), [`backend/src/routes/attendance.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/attendance.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-20, RF-23 / CU-ASI-01, CU-ASI-04:** Toma diaria de asistencia por sección y guardado en lote (`POST /api/v1/attendance/classroom`) | Registro/Creación / Edición | **`SUPERADMIN` y `DIRECTIVO`:** Seleccionan sección y fecha, visualizan lista de alumnos con su estado precargado desde portería QR (si ya marcaron en `/kiosco`), aplican botón `Marcar todos Presentes`, cambian estados individuales (`P`, `T`, `FI`, `FJ`), ingresan observación y ejecutan `Guardar asistencia del aula`.<br>**`COORDINADOR_ACADEMICO`:** Visualiza la asistencia en aula y alertas, pero el backend `POST /attendance/classroom` exige `['SUPERADMIN', 'DIRECTIVO', 'DOCENTE', 'DOCENTE_CONTRATADO', 'TUTOR_AULA', 'AUXILIAR']`, por lo que tiene **Solo Lectura**.<br>**`SECRETARIA` y `PORTERIA`:** **Sin acceso** (`403` en `IntranetShell`). | **`DOCENTE`, `DOCENTE_CONTRATADO`, `TUTOR_AULA`, `AUXILIAR`:** Acceso operativo completo para pasar lista, usar acciones rápidas (`Marcar todos Presentes`) y guardar el lote en `POST /api/v1/attendance/classroom`.<br>**`PRACTICANTE`:** Tiene acceso a la vista en `navigation.config.ts`, pero el endpoint `POST /attendance/classroom` no incluye `PRACTICANTE`, quedando en **Modo Solo Lectura** (`403` al intentar guardar). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |
| **RF-24, RF-27 / CU-ASI-05:** Pestaña de Alertas por Inasistencias Reiteradas (`≥ 3` riesgo medio, `≥ 5` riesgo alto) | Lectura/Consulta / Notificación | **`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`:** En la pestaña `Alertas por Inasistencias`, visualizan los alumnos que acumulan 3 o más faltas injustificadas con semáforo de riesgo (`MEDIO` / `ALTO`) para intervención psicopedagógica o citación a padres. | **`DOCENTE`, `DOCENTE_CONTRATADO`, `TUTOR_AULA`, `AUXILIAR`, `PRACTICANTE`:** Consultan la tabla de alertas tempranas de inasistencia de la sección seleccionada. | **Restringido/Sin acceso** (`403` — recibe la notificación automática en `/intranet/notificaciones`). | **Restringido/Sin acceso** (`403`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** `allowedRoles: ['SUPERADMIN', 'DIRECTIVO', 'COORDINADOR_ACADEMICO', 'DOCENTE', 'DOCENTE_CONTRATADO', 'TUTOR_AULA', 'AUXILIAR', 'PRACTICANTE']`.
   - **Dependencias de estado o tiempo:** Si la fecha seleccionada coincide con un día no lectivo configurado en `/intranet/administracion/anio-escolar` (`RF-10`), la pantalla muestra alerta de bloqueo y deshabilita el guardado de asistencia. El guardado hace `UPSERT` por `(matricula_id, fecha)` y dispara notificaciones automáticas a los apoderados vinculados cuando se registra `TARDANZA` o `FALTA_INJUSTIFICADA` (`RF-24`, `RF-27`).
   - **Discrepancias Documentación vs. Código:** `mode="toma-diaria"` oculta la pestaña `Justificaciones` (separada en su propia ruta `/intranet/asistencia/justificaciones` según `SDD-2026-019`). No obstante, las secciones del selector `GET /academics/sections` no están filtradas por asignación docente, permitiendo que un docente vea todas las secciones del plantel.

---

### Ruta 23: `/intranet/asistencia/justificaciones`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/asistencia/justificaciones`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Bandeja de Justificaciones de Inasistencia y Tardanza (`AsistenciaAulaPanel defaultTab="justificaciones" mode="justificaciones"`) · Módulo M5 (Control de Asistencia Escolar y Kiosco QR) · **Squad 2 — Matrícula y Asistencia**.
   - **Propósito funcional general:** Gestionar la revisión y resolución de inasistencias (`FALTA_INJUSTIFICADA` → `FALTA_JUSTIFICADA`) y tardanzas mediante sustento documental o motivo verificado, manteniendo trazabilidad del aprobador y fecha de resolución.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-22`, `RF-23`, `RF-77`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P24), [`frontend/app/(intranet)/intranet/asistencia/justificaciones/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/asistencia/justificaciones/page.tsx), [`frontend/modules/squads/squad_2_asistencia/components/AsistenciaAulaPanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_2_asistencia/components/AsistenciaAulaPanel.tsx), [`backend/src/routes/attendance.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/attendance.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-22, RF-77 / CU-ASI-03, CU-ASI-09:** Consulta de faltas y tardanzas pendientes o justificadas (`GET /api/v1/attendance/records`) | Lectura/Consulta | **`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`, `COORDINADOR_ACADEMICO`:** Visualizan exclusivamente la bandeja de justificaciones (`mode="justificaciones"` oculta las pestañas de toma diaria y alertas), filtran por sección, estado (`Pendientes de justificar` vs. `Justificadas`) y buscan por alumno. | **`TUTOR_AULA` y `AUXILIAR`:** Consultan la bandeja de inasistencias y tardanzas para justificar.<br>**`DOCENTE`, `DOCENTE_CONTRATADO`, `PRACTICANTE`:** **Sin acceso** a esta ruta (`403` en `IntranetShell`). | **`APODERADO`:** Tiene acceso a la ruta `/intranet/asistencia/justificaciones` en el Sidebar. Visualiza la tabla de registros de inasistencia/tardanza. | **Restringido/Sin acceso** (`403`). |
| **RF-22, RF-23 / CU-ASI-03:** Aprobación / registro de justificación de falta o tardanza (`PATCH /api/v1/attendance/:id/justify`) | Validación/Aprobación / Edición | **`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`:** Pulsan `Justificar falta`, ingresan motivo/sustento (mín. 5 caracteres, ej. certificado médico) y el backend actualiza el estado a `FALTA_JUSTIFICADA` registrando `justificado_por` y auditoría.<br>**`COORDINADOR_ACADEMICO`:** El backend exige `['SUPERADMIN', 'DIRECTIVO', 'AUXILIAR', 'TUTOR_AULA', 'SECRETARIA']`, por lo que `COORDINADOR_ACADEMICO` recibe `403` al intentar justificar. | **`TUTOR_AULA` y `AUXILIAR`:** Aprueban y registran justificaciones (`PATCH /attendance/:id/justify`) con motivo obligatorio. | **Brecha Funcional Detectada:** En `RF-77`, el Padre de Familia debería *enviar una solicitud* de justificación para que Auxiliar/Tutor la apruebe. Actualmente la UI muestra el mismo botón `Justificar` que llama a `PATCH /attendance/:id/justify`, el cual devuelve **`403 ACCESS_DENIED`** al rol `APODERADO` y además no filtra la lista por hijos vinculados. | **Restringido/Sin acceso** (`403`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** `allowedRoles: ['SUPERADMIN', 'DIRECTIVO', 'SECRETARIA', 'COORDINADOR_ACADEMICO', 'TUTOR_AULA', 'AUXILIAR', 'APODERADO']`.
   - **Dependencias de estado o tiempo:** Según `RF-77`, las solicitudes de justificación familiar tienen un plazo máximo de 48 horas hábiles posteriores a la inasistencia.
   - **Discrepancias Documentación vs. Código:** Como documenta `estado-real-rf-2026-11-22.md` para `RF-77`, el backend solo cuenta con el endpoint de resolución directa `PATCH /api/v1/attendance/:id/justify` (reservado a personal: `SUPERADMIN`, `DIRECTIVO`, `AUXILIAR`, `TUTOR_AULA`, `SECRETARIA`). Falta un endpoint separado `POST /api/v1/attendance/:id/request-justification` para que el `APODERADO` envíe su solicitud dentro del plazo de 48 h y que el listado filtre únicamente a sus hijos vinculados (`GET /guardians/students`).

---

### Ruta 24: `/intranet/asistencia/carnes`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/asistencia/carnes`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Centro de Credenciales Institucionales y Carnés Escolares QR (`CarnesQrPanel`) · Módulo M5 (Control de Asistencia Escolar y Kiosco QR) · **Squad 2 — Matrícula y Asistencia** (`SDD-2026-033`).
   - **Propósito funcional general:** Emitir, reemitir, revocar e imprimir en formato PVC CR80 (85.6 × 54 mm a doble cara) las credenciales institucionales con código QR criptográfico (`UNSCH-GPA|<ESTAMENTO>|<TOKEN>`) y fotografía almacenada en Supabase Storage para los 3 estamentos: Estudiantes (`EST`), Personal Docente/Administrativo (`ADM`) y Practicantes UNSCH (`PRA`).
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-26`), [`SDD_VERSIONES/MODULOS/M05_ASISTENCIA_QR/SDD-2026-033/SPEC.md`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/SDD_VERSIONES/MODULOS/M05_ASISTENCIA_QR/SDD-2026-033/SPEC.md), [`frontend/app/(intranet)/intranet/asistencia/carnes/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/asistencia/carnes/page.tsx), [`frontend/modules/squads/squad_2_asistencia/components/CarnesQrPanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_2_asistencia/components/CarnesQrPanel.tsx), [`backend/src/routes/credentials.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/credentials.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-26 / CU-ASI-07 (SDD-2026-033):** Listado de titulares por estamento (`EST`, `ADM`, `PRA`) y vista previa CR80 (`GET /api/v1/credentials`) | Lectura/Consulta | **`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`:** Seleccionan estamento (`Estudiantes`, `Personal`, `Practicantes SSU`), filtran por sección o rol, buscan por nombre/código SIAGIE, visualizan estado (`ACTIVA`, `SIN_EMITIR`, `VENCIDA`), fotografía, código de verificación (`GPA-EST-XXXX`) y previsualizan el carné PVC CR80 anverso/reverso con QR SVG real y enlace a `/verificar/credencial/[codigo]`.<br>**`COORDINADOR_ACADEMICO` y `PORTERIA`:** **Sin acceso** (`403`). | **`AUXILIAR`:** Acceso total de consulta, emisión, foto, revocación e impresión (incluido en `MANAGERS` del backend).<br>**`TUTOR_AULA`:** Habilitado en `navigation.config.ts`, pero el backend `GET /api/v1/credentials` exige `requireRoles(['SUPERADMIN', 'DIRECTIVO', 'SECRETARIA', 'AUXILIAR'])`, por lo que recibe error **`403`** al cargar la lista.<br>**`DOCENTE`, `DOCENTE_CONTRATADO`, `PRACTICANTE`:** **Sin acceso** (`403`). | **`APODERADO`:** Habilitado en `navigation.config.ts`, pero el backend `GET /api/v1/credentials` exige `MANAGERS`, devolviendo **`403 ACCESS_DENIED`** al abrir la pantalla. | **`ESTUDIANTE`:** Habilitado en `navigation.config.ts`, pero el backend `GET /api/v1/credentials` exige `MANAGERS`, devolviendo **`403 ACCESS_DENIED`** al abrir la pantalla. |
| **RF-26 / SDD-2026-033:** Subida de fotografía, emisión/reemisión individual o en lote, revocación e impresión PDF CR80 (`POST /api/v1/credentials/photo`, `/issue`, `/revoke`) | Registro/Creación / Edición / Descarga | **`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`:** Suben o reemplazan fotografía (recorte 3:4 en Supabase Storage), emiten o reemiten credenciales individuales o en lote (la anterior se revoca automáticamente en transacción), revocan credenciales por pérdida/retiro con motivo obligatorio e imprimen planchas de carnés CR80. | **`AUXILIAR`:** Ejecuta todas las acciones de fotografía, emisión, revocación e impresión.<br>**`TUTOR_AULA`:** Bloqueado en backend (`403`). | **Restringido/Sin acceso** (`403` en backend). | **Restringido/Sin acceso** (`403` en backend). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** En backend (`credentials.routes.ts`), todas las rutas (`GET /`, `POST /photo`, `POST /issue`, `POST /revoke`) exigen `requireRoles(['SUPERADMIN', 'DIRECTIVO', 'SECRETARIA', 'AUXILIAR'])`.
   - **Dependencias de estado o tiempo:** Solo se puede emitir carné estudiantil (`EST`) si el alumno tiene matrícula activa (`REGULAR` o `EXTEMPORANEA`) en el año lectivo vigente (`422 NOT_ELIGIBLE`). La reemisión invalida instantáneamente el token QR anterior (`activo = false, revocada_en = now()`).
   - **Discrepancias Documentación vs. Código:** **Desalineación Frontend vs. Backend:** `navigation.config.ts` incluye a `TUTOR_AULA`, `ESTUDIANTE` y `APODERADO` en `allowedRoles` de `/intranet/asistencia/carnes` (con la intención de que vean o descarguen su carné), pero `backend/src/routes/credentials.routes.ts` restringe `GET /api/v1/credentials` exclusivamente a `MANAGERS` (`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`, `AUXILIAR`), provocando un error `403` cuando un tutor, padre o alumno entra a la ruta.

---

### Ruta 25: `/kiosco`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/kiosco`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Terminal Táctil Kiosco de Portería Offline-First (`KioscoPorteriaView standalone`) · Módulo M5 (Control de Asistencia Escolar y Kiosco QR) · **Squad 2 — Matrícula y Asistencia** (`SDD-2026-033`).
   - **Propósito funcional general:** Operar como terminal de pantalla completa en portería con lectura de códigos QR por cámara o pistola lectora HID en `< 200 ms`, almacenamiento local Offline-First en IndexedDB (`unsch_kiosco_offline_v1`) cuando se cae la red y sincronización automática por lotes (`POST /api/v1/attendance/sync-batch`) al recuperar conectividad, soportando los 3 estamentos (`EST`, `ADM`, `PRA`).
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-21`, `RF-25`, `RF-27`, `RF-28`, `RF-32`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P25), [`SDD-2026-033/SPEC.md`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/SDD_VERSIONES/MODULOS/M05_ASISTENCIA_QR/SDD-2026-033/SPEC.md), [`frontend/app/kiosco/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/kiosco/page.tsx), [`frontend/modules/squads/squad_2_asistencia/components/KioscoPorteriaView.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_2_asistencia/components/KioscoPorteriaView.tsx), [`backend/src/routes/attendance.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/attendance.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-21, RF-28, RF-32 / CU-ASI-02 (SDD-2026-033):** Escaneo QR en vivo (cámara / lector USB) o ingreso manual para Estudiantes (`EST`), Personal (`ADM`) y Practicantes (`PRA`) (`POST /api/v1/attendance/scan`) | Registro/Creación (Marcación en Portería) | **`PORTERIA`, `SUPERADMIN`, `DIRECTIVO`:** Operan el terminal táctil a pantalla completa con reloj digital en vivo, indicador de red (`EN LÍNEA` / `MODO LOCAL OFFLINE`), visor de cámara QR (`BarcodeDetector` / fallback), input para lector láser/teclado, selector de movimiento (`AUTOMÁTICO`, `ENTRADA`, `SALIDA`), tarjeta gigante del titular escaneado (foto firmada, nombre, estamento, grado/cargo, hora exacta y badge `PRESENTE` o `TARDANZA` si pasa de `08:00`) y bitácora lateral de últimas lecturas.<br>**`SECRETARIA`:** Figura en `allowedRoles` de `navigation.config.ts`, pero el backend `POST /attendance/scan` y `/sync-batch` solo autoriza a `['SUPERADMIN', 'DIRECTIVO', 'PORTERIA', 'AUXILIAR', 'DOCENTE']`, por lo que `SECRETARIA` recibe `403` al escanear.<br>**`COORDINADOR_ACADEMICO`:** Sin acceso en Sidebar (`403`). | **`AUXILIAR`:** Acceso total al terminal `/kiosco` tanto en UI como en backend.<br>**`DOCENTE`:** Autorizado en el backend (`POST /attendance/scan` y `/sync-batch`), pero no tiene el ítem `/kiosco` en `navigation.config.ts` (además, como titular de credencial `ADM`, presenta su carné QR en portería para registrar su entrada/salida laboral `RF-32`).<br>**`PRACTICANTE`:** Presenta su credencial QR `PRA` en portería para abrir/cerrar su sesión de horas SSU (`RF-28`). | **Restringido/Sin acceso:** No opera el terminal `/kiosco`. Recibe notificación automática cuando su hijo marca ingreso o tardanza (`RF-27`). | **Restringido/Sin acceso:** No opera el terminal `/kiosco`; solo presenta su carné físico QR ante el lector de portería. |
| **RF-25 / CU-ASI-06:** Encolamiento local en IndexedDB sin conexión y sincronización en lote (`POST /api/v1/attendance/sync-batch`) | Registro/Creación (Offline-First Sync) | **`PORTERIA`, `SUPERADMIN`, `DIRECTIVO`:** Cuando no hay internet (`!navigator.onLine` o fallo de red), cada lectura QR se guarda en `IndexedDB` (`unsch_kiosco_offline_v1`) en `< 50 ms` con su `timestamp` original. Al volver la red o pulsar `Sincronizar cola (N)`, envía hasta 500 registros por lote a `POST /api/v1/attendance/sync-batch`. | **`AUXILIAR`:** Ejecuta encolamiento offline y sincronización por lotes en igualdad de condiciones. | **Restringido/Sin acceso.** | **Restringido/Sin acceso.** |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** `/kiosco` se renderiza fuera de `(intranet)/layout.tsx` en su propio `app/kiosco/page.tsx` envuelto en `SessionProvider` para disponer de toda la pantalla sin Sidebar. Si no hay sesión JWT activa, muestra pantalla de bloqueo con botón para iniciar sesión en `/login`.
   - **Dependencias de estado o tiempo:** El umbral de tardanza en portería es `08:00:00` (`TARDANZA` si la marca de entrada es `> 08:00`, `PRESENTE` si es `≤ 08:00`). Si una credencial fue revocada o venció, el backend rechaza la lectura con `422 CREDENTIAL_REVOKED` o `CREDENTIAL_EXPIRED`.
   - **Discrepancias Documentación vs. Código:** En `app/kiosco/page.tsx` no se invoca `IntranetShell`, por lo que `KioscoPorteriaView` verifica autenticación (`!user`), pero la restricción de rol se delega al backend (`['SUPERADMIN', 'DIRECTIVO', 'PORTERIA', 'AUXILIAR', 'DOCENTE']`). Además, `SECRETARIA` está listada en `navigation.config.ts` para `/kiosco`, pero no en `attendance.routes.ts`.

---

### Ruta 26: `/intranet/practicantes/horas`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/practicantes/horas`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Control de Horas y Acreditación SSU IS-480 (`PracticantesSsuPanel defaultTab="horas"`) · Módulo M6 (Practicantes UNSCH y Servicio Social Universitario) · **Squad 2 — Matrícula y Asistencia**.
   - **Propósito funcional general:** Registrar las sesiones diarias de práctica preprofesional y Servicio Social Universitario (SSU IS-480), monitorear el progreso individual frente a la meta de 120 horas, permitir la validación o rechazo por el docente titular supervisor y emitir la constancia de acreditación al alcanzar el 100% de la meta.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-28`, `RF-29`, `RF-30`, `RF-74`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P26), [`frontend/app/(intranet)/intranet/practicantes/horas/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/practicantes/horas/page.tsx), [`frontend/modules/squads/squad_2_asistencia/components/PracticantesSsuPanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_2_asistencia/components/PracticantesSsuPanel.tsx), [`backend/src/routes/attendance.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/attendance.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-28, RF-30, RF-74 / CU-PRA-01, CU-PRA-03:** Consulta de bitácora de sesiones SSU y progreso hacia la meta de 120 horas (`GET /api/v1/attendance/internships`) | Lectura/Consulta | **`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`:** Visualizan 4 KPIs (`Sesiones registradas`, `Horas validadas`, `Pendientes de firma`, `Practicantes con meta ≥ 120 h`), tarjetas de progreso por practicante con barra de avance (`horas / 120 h`) y botón `Emitir Constancia SSU` (habilitado solo cuando `horasValidadas >= 120`), y tabla de sesiones (`Fecha`, `Practicante`, `Horario Entrada–Salida`, `Horas calculadas`, `Actividades realizadas`, `Estado PENDIENTE/VALIDADO/OBSERVADO`).<br>**`SECRETARIA` y `PORTERIA`:** **Sin acceso** (`403`). | **`DOCENTE` y `TUTOR_AULA`:** Consultan las tarjetas de avance y la tabla de sesiones de practicantes para supervisar.<br>**`PRACTICANTE`:** Consulta su propio avance hacia las 120 horas y el estado de validación de sus sesiones.<br>**`DOCENTE_CONTRATADO` y `AUXILIAR`:** **Sin acceso** (`403` en `IntranetShell`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |
| **RF-28 / CU-PRA-01:** Registro de nueva jornada de práctica SSU (`POST /api/v1/attendance/internships`) | Registro/Creación | **`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`:** Pueden registrar sesiones de práctica seleccionando practicante, fecha, hora de entrada (`07:00`–`19:00`), hora de salida y resumen de actividades pedagógicas. | **`PRACTICANTE`, `DOCENTE`, `TUTOR_AULA`:** Registran jornada de práctica (`POST /attendance/internships`). Cuando el rol activo es `PRACTICANTE`, registra su propia sesión que nace en estado `PENDIENTE`. | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |
| **RF-29 / CU-PRA-02:** Validación o rechazo de horas por el docente supervisor (`PATCH /api/v1/attendance/internships/:id/validate`) | Validación/Aprobación | **`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`:** Aprueban (`VALIDADO`) u observan (`OBSERVADO`) sesiones pendientes. | **`DOCENTE` y `TUTOR_AULA`:** Tienen habilitados los botones `Validar horas` y `Observar` en cada sesión `PENDIENTE`.<br>**`PRACTICANTE`:** No puede auto-validar sus horas (`canValidate = false` en UI y el backend `PATCH /attendance/internships/:id/validate` bloquea al rol `PRACTICANTE` con `403`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** `allowedRoles: ['SUPERADMIN', 'DIRECTIVO', 'COORDINADOR_ACADEMICO', 'DOCENTE', 'TUTOR_AULA', 'PRACTICANTE']`.
   - **Dependencias de estado o tiempo:** El cálculo de `horas_calculadas` es automático en base a `(hora_salida - hora_entrada)` validando que la salida sea posterior a la entrada y no exceda 10 horas diarias. La constancia SSU (`RF-74`) solo se desbloquea al acumular `≥ 120` horas en estado `VALIDADO`.
   - **Discrepancias Documentación vs. Código:** `GET /api/v1/attendance/internships` devuelve todas las sesiones del tenant sin filtrar por `practicante_id = req.user.id` cuando el usuario es `PRACTICANTE`.

---

### Ruta 27: `/intranet/practicantes/fichas`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/practicantes/fichas`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Fichas de Observación y Desempeño Pedagógico de Practicantes (`PracticantesSsuPanel defaultTab="fichas"`) · Módulo M6 (Practicantes UNSCH y Servicio Social Universitario) · **Squad 2 — Matrícula y Asistencia**.
   - **Propósito funcional general:** Registrar y consultar las rúbricas y fichas de observación de clase aplicadas por los docentes titulares supervisores a los practicantes de la Escuela Profesional de Educación / Ingeniería de Sistemas (UNSCH).
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-31`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P26), [`frontend/app/(intranet)/intranet/practicantes/fichas/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/practicantes/fichas/page.tsx), [`frontend/modules/squads/squad_2_asistencia/components/PracticantesSsuPanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_2_asistencia/components/PracticantesSsuPanel.tsx), [`backend/src/routes/attendance.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/attendance.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-31 / CU-PRA-04:** Consulta y registro de fichas de observación pedagógica (`PracticantesSsuPanel` pestaña `Fichas de Observación`) | Registro/Creación / Lectura/Consulta | **`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`:** Visualizan las fichas de observación vinculadas a las sesiones validadas de cada practicante (puntaje vigesimal, fortalezas pedagógicas, recomendaciones de mejora e impresión de ficha). | **`DOCENTE` y `TUTOR_AULA`:** Registran observaciones y retroalimentación pedagógica sobre las sesiones supervisadas.<br>**`PRACTICANTE`:** Visualiza en **Modo Solo Lectura** las fichas y observaciones emitidas por su docente supervisor. | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** Mismos roles que `/intranet/practicantes/horas`.
   - **Dependencias de estado o tiempo:** Cada ficha se asocia a una sesión de práctica registrada en `asistencia_practicantes`.
   - **Discrepancias Documentación vs. Código:** Como documenta `estado-real-rf-2026-11-22.md` (`RF-31`), la base de datos no tiene una tabla separada `fichas_observacion_practicantes`; el panel utiliza las observaciones y estados de `asistencia_practicantes` (`GET`/`PATCH /api/v1/attendance/internships`).

---

### Ruta 28: `/intranet/docentes/jornada`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/docentes/jornada`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Control de Asistencia y Cumplimiento de Jornada Laboral Docente (`JornadaDocentePanel`) · Módulo M7 (Control de Asistencia y Jornada Docente) · **Squad 2 — Matrícula y Asistencia**.
   - **Propósito funcional general:** Monitorear el ingreso, salida, tardanzas, permisos y porcentaje de cumplimiento de horas efectivas del personal docente y administrativo, y exportar el consolidado mensual de descuentos/asistencia para la Dirección del Plantel y RR.HH. de la UNSCH.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-32`, `RF-33`, `RF-34`, `RF-35`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P27), [`frontend/app/(intranet)/intranet/docentes/jornada/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/docentes/jornada/page.tsx), [`frontend/modules/squads/squad_2_asistencia/components/JornadaDocentePanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_2_asistencia/components/JornadaDocentePanel.tsx), [`backend/src/routes/attendance.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/attendance.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-32, RF-33, RF-34, RF-35 / CU-DOC-01 al 04:** Consulta, registro manual de jornada/licencias y exportación del consolidado mensual (`GET` y `POST /api/v1/attendance/teachers/workday`) | Lectura/Consulta / Registro/Creación / Descarga/Exportación | **`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`, `SECRETARIA`:** Visualizan 4 KPIs (`Docentes registrados hoy`, `Asistencia puntual`, `Tardanzas / Minutos acumulados`, `Licencias / Permisos`), registran o regularizan manualmente partes diarios de asistencia o licencias con goce/sin goce (`POST /attendance/teachers/workday`), filtran por fecha/estado (`PRESENTE`, `TARDANZA`, `FALTA`, `LICENCIA`) y ejecutan `Exportar Consolidado Mensual CSV` (`RF-35`).<br>**`PORTERIA`:** **Sin acceso** a esta pantalla (`403` — registra el ingreso docente vía QR en `/kiosco`). | **Restringido/Sin acceso a esta pantalla (`403` en `IntranetShell`):** Los docentes (`DOCENTE`, `DOCENTE_CONTRATADO`, `TUTOR_AULA`) marcan su ingreso y salida presentando su credencial institucional `ADM` en `/kiosco` (`RF-32`), pero la supervisión del parte diario en `/intranet/docentes/jornada` es exclusiva de Administración. | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** `allowedRoles: ['SUPERADMIN', 'DIRECTIVO', 'COORDINADOR_ACADEMICO', 'SECRETARIA']` tanto en `navigation.config.ts` como en `attendance.routes.ts`.
   - **Dependencias de estado o tiempo:** El cálculo de minutos de tardanza se realiza contra la hora programada de ingreso laboral (`07:45` / `08:00`) y se sincroniza automáticamente cuando un docente escanea su credencial `ADM` en `/kiosco` (`SDD-2026-033`).
   - **Discrepancias Documentación vs. Código:** En `POST /api/v1/attendance/teachers/workday`, el backend también incluye a `DOCENTE` en `requireRoles(['SUPERADMIN', 'DIRECTIVO', 'SECRETARIA', 'COORDINADOR_ACADEMICO', 'DOCENTE'])` para permitir auto-marcación por API, aunque la ruta de UI `/intranet/docentes/jornada` está cerrada para `DOCENTE`.

---

### Ruta 29: `/intranet/calificaciones`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/calificaciones`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Resumen General de Evaluación y Modo Excel (`CalificacionesModuleView`) · Módulo M8 (Evaluación, Calificaciones y Modo Excel) · **Squad 3 — Calificaciones y Modo Excel**.
   - **Propósito funcional general:** Funcionar como hub del Módulo 8 presentando el estado del periodo académico activo, la leyenda oficial de conversión dual CNEB (`AD`, `A`, `B`, `C` ↔ `00`–`20`), contadores de cursos y actividades programadas, y tarjetas de acceso hacia las 5 pantallas especializadas del Squad 3.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-36` al `RF-46`, `RF-79` al `RF-82`), [`matriz_rbac.md`](../03-arquitectura-y-diseno/seguridad-rbac/matriz-rbac.md), [`frontend/app/(intranet)/intranet/calificaciones/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/calificaciones/page.tsx), [`frontend/modules/squads/squad_3_calificaciones/CalificacionesModuleView.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_3_calificaciones/CalificacionesModuleView.tsx).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-36 al RF-46:** Visualización de KPIs del periodo, cursos, actividades y tarjetas del Módulo 8 (`GET /grades/periods`, `GET /curriculum/courses`, `GET /curriculum/activities`) | Lectura/Consulta | **`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`, `SECRETARIA`:** Visualizan KPIs (`Periodo activo`, `Cursos registrados`, `Actividades del periodo`, `Escala dual CNEB`) y tarjetas hacia `Planilla Modo Excel`, `Conclusiones MINEDU`, `Actividades y Plazos`, `Rectificaciones` y `Mis Calificaciones`.<br>**`PORTERIA`:** **Sin acceso** (`403`). | **`DOCENTE`, `DOCENTE_CONTRATADO`, `TUTOR_AULA`, `AUXILIAR`, `PRACTICANTE`:** Visualizan los KPIs del periodo y las tarjetas hacia las herramientas de evaluación docente. | **`APODERADO`:** Tiene acceso en `navigation.config.ts` a `/intranet/calificaciones`; visualiza el resumen general y la tarjeta que lo dirige a `/intranet/mis-calificaciones` (las demás sub-rutas de docente están bloqueadas con `403`). | **`ESTUDIANTE`:** Igual que Visión 3; solo puede navegar desde aquí hacia `/intranet/mis-calificaciones`. |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** Accesible para todos los roles excepto `PORTERIA`.
   - **Dependencias de estado o tiempo:** Muestra si el bimestre en curso se encuentra `Abierto para registro` o `Cerrado (Acta bloqueada)`.
   - **Discrepancias Documentación vs. Código:** Las 5 tarjetas de navegación dentro de `CalificacionesModuleView.tsx` se renderizan estáticamente para todos los roles que entran a `/intranet/calificaciones`, delegando el bloqueo `403` a `IntranetShell` cuando un padre o alumno hace clic en `Planilla Modo Excel`.

---

### Ruta 30: `/intranet/calificaciones/planilla`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/calificaciones/planilla`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Planilla Docente "Modo Excel" con Autoguardado Debounce 400 ms (`PlanillaModoExcelPanel`) · Módulo M8 (Evaluación, Calificaciones y Modo Excel) · **Squad 3 — Calificaciones y Modo Excel**.
   - **Propósito funcional general:** Proporcionar una hoja de cálculo de alta velocidad (60 FPS) navegable íntegramente por teclado (`Flechas`, `Enter`, `Tab`, `Escape`) con conversión dual instantánea Vigesimal ↔ Literal CNEB, cálculo en vivo de promedios ponderados por criterio, pegado masivo desde Excel/CSV (`Ctrl+V`), autoguardado con debounce de 400 ms (`PATCH /api/v1/grades/batch`), configuración de criterios/pesos (suma = 100%) y cierre de periodo académico.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-36`, `RF-37`, `RF-38`, `RF-41`, `RF-42`, `RF-45`, `RF-46`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P28), [`frontend/app/(intranet)/intranet/calificaciones/planilla/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/calificaciones/planilla/page.tsx), [`frontend/modules/squads/squad_3_calificaciones/components/PlanillaModoExcelPanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_3_calificaciones/components/PlanillaModoExcelPanel.tsx), [`backend/src/routes/grades.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/grades.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-38, RF-41, RF-46 / CU-NOT-03, CU-NOT-06, CU-NOT-10:** Grilla interactiva "Modo Excel" con conversión dual Vigesimal ↔ CNEB y autoguardado Debounce 400 ms (`GET /api/v1/grades/sheet` y `PATCH /api/v1/grades/batch`) | Edición / Registro/Creación | **`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`:** Seleccionan `Sección`, `Curso/Área`, `Bimestre` y modo de entrada (`Vigesimal 00-20` o `Literal AD/A/B/C`). Visualizan la grilla con columnas fijadas (`#`, `Estudiante`, `DNI ****1234`), columnas dinámicas por criterio (`Criterio × peso`), `Promedio Vigesimal`, `Nivel de Logro CNEB` y `Estado de Guardado`. **`SUPERADMIN` y `DIRECTIVO`** pueden editar celdas (`ROLES_EDIT_GRADES`); **`COORDINADOR_ACADEMICO`** visualiza la planilla en **Solo Lectura** para celdas de notas (`ROLES_EDIT_GRADES` no lo incluye, aunque sí puede configurar criterios y cerrar periodo).<br>**`SECRETARIA` y `PORTERIA`:** **Sin acceso** (`403`). | **`DOCENTE`, `DOCENTE_CONTRATADO`, `TUTOR_AULA`:** Acceso completo de edición en la grilla Modo Excel a 60 FPS, navegación por flechas/Enter/Tab, validación en vivo (bloquea notas `< 0` o `> 20` con borde rojo), autoguardado automático tras 400 ms de inactividad (`PATCH /grades/batch`), pegado por bloques desde portapapeles e importación/exportación de plantilla CSV.<br>**`PRACTICANTE`:** Tiene acceso de **Solo Lectura** a la planilla (`canEdit = false` porque no está en `ROLES_EDIT_GRADES` ni en `grades.routes.ts`).<br>**`AUXILIAR`:** **Sin acceso** (`403`). | **Restringido/Sin acceso** (`403` en `IntranetShell`). | **Restringido/Sin acceso** (`403` en `IntranetShell`). |
| **RF-36, RF-37 / CU-NOT-01, CU-NOT-02:** Configuración de criterios de evaluación y validación de pesos al 100% (`POST /api/v1/grades/evaluations`) | Configuración | **`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`:** Botón `Configurar criterios` permite crear y ponderar las evaluaciones del curso/bimestre validando que la suma de pesos sea exactamente `100%` (o `1.0`). | **`DOCENTE` y `DOCENTE_CONTRATADO`:** Crean y configuran criterios de evaluación de su curso.<br>**`TUTOR_AULA` y `PRACTICANTE`:** En `grades.routes.ts`, `POST /grades/evaluations` solo autoriza a `['SUPERADMIN', 'DIRECTIVO', 'COORDINADOR_ACADEMICO', 'DOCENTE', 'DOCENTE_CONTRATADO']`, por lo que `TUTOR_AULA` puro y `PRACTICANTE` no pueden crear criterios. | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |
| **RF-42 / CU-NOT-07:** Cierre oficial de notas del periodo académico (`POST /api/v1/grades/periods/:id/close`) | Validación/Aprobación (Cierre de Acta) | **`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`:** Tienen habilitado el botón `Cerrar periodo académico`, que exige confirmación explícita, cambia `periodos_academicos.cerrado = true`, bloquea toda edición ulterior en `PATCH /grades/batch` y registra auditoría `CLOSE_ACADEMIC_PERIOD`. | **`DOCENTE`, `DOCENTE_CONTRATADO`, `TUTOR_AULA`, `PRACTICANTE`:** No tienen permiso para cerrar el periodo (`canClosePeriod = false`, reservado a Dirección y Coordinación Académica). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** `allowedRoles: ['SUPERADMIN', 'DIRECTIVO', 'COORDINADOR_ACADEMICO', 'DOCENTE', 'DOCENTE_CONTRATADO', 'TUTOR_AULA', 'PRACTICANTE']`.
   - **Dependencias de estado o tiempo:** Si `periodo.cerrado === true`, todas las celdas de la grilla pasan a `readOnly`, el importador CSV se deshabilita y el backend rechaza cualquier `PATCH /api/v1/grades/batch` con `409 PERIOD_CLOSED` (`RF-42`). Además, si un estudiante obtiene promedio vigesimal `< 11` (logro `C` — En Inicio), la fila muestra alerta indicando que requiere conclusión descriptiva obligatoria (`RF-39`).
   - **Discrepancias Documentación vs. Código:** Los selectores de sección y curso (`GET /academics/sections` y `GET /curriculum/courses`) listan todas las secciones y cursos del plantel sin restringir por asignación docente en base de datos.

---

### Ruta 31: `/intranet/calificaciones/conclusiones`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/calificaciones/conclusiones`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Conclusiones Descriptivas MINEDU y Banco de Frases Pedagógicas (`ConclusionesMineduPanel`) · Módulo M8 (Evaluación, Calificaciones y Modo Excel) · **Squad 3 — Calificaciones y Modo Excel**.
   - **Propósito funcional general:** Redactar y guardar las conclusiones descriptivas por estudiante, área curricular y bimestre exigidas por el CNEB-MINEDU (obligatorias cuando el nivel de logro es `C` o `B`), con asistencia de un banco de frases pedagógicas predefinidas por nivel de logro (`AD`, `A`, `B`, `C`).
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-39`, `RF-40`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P29), [`frontend/app/(intranet)/intranet/calificaciones/conclusiones/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/calificaciones/conclusiones/page.tsx), [`frontend/modules/squads/squad_3_calificaciones/components/ConclusionesMineduPanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_3_calificaciones/components/ConclusionesMineduPanel.tsx), [`backend/src/routes/grades.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/grades.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-39, RF-40 / CU-NOT-04, CU-NOT-05:** Redacción de conclusiones descriptivas e inserción desde banco de frases CNEB (`GET /api/v1/grades/sheet` y `PATCH /api/v1/grades/batch`) | Edición / Registro/Creación | **`SUPERADMIN` y `DIRECTIVO`:** Filtran por sección, curso, bimestre y estado (`Todos`, `Obligatorias pendientes [logro C/B]`, `Con conclusión`), insertan plantillas desde el `Banco de Frases Pedagógicas MINEDU` y guardan conclusiones.<br>**`COORDINADOR_ACADEMICO`:** Visualiza el avance de redacción de conclusiones en **Modo Solo Lectura** (`canEdit = false`).<br>**`SECRETARIA` y `PORTERIA`:** **Sin acceso** (`403`). | **`DOCENTE`, `DOCENTE_CONTRATADO`, `TUTOR_AULA`:** Redactan conclusiones descriptivas (10 a 500 caracteres), usan los chips de inserción rápida del banco de frases según el logro (`AD`, `A`, `B`, `C`) y guardan individualmente o en lote (`PATCH /grades/batch`).<br>**`PRACTICANTE` y `AUXILIAR`:** **Sin acceso** (`403` en `IntranetShell`). | **Restringido/Sin acceso** (`403` — lee la conclusión publicada por el docente en `/intranet/mis-calificaciones` y en la libreta oficial). | **Restringido/Sin acceso** (`403`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** `allowedRoles: ['SUPERADMIN', 'DIRECTIVO', 'COORDINADOR_ACADEMICO', 'DOCENTE', 'DOCENTE_CONTRATADO', 'TUTOR_AULA']`.
   - **Dependencias de estado o tiempo:** Destaca con alerta prioritaria a todos los estudiantes cuyo promedio corresponde al nivel de logro `C` (`< 11`) sin conclusión registrada (`RF-39`). Si el periodo está cerrado (`cerrado = true`), los campos de texto quedan bloqueados.
   - **Discrepancias Documentación vs. Código:** Ninguna. La conclusión se persiste en `calificaciones.conclusion_descriptiva` mediante `PATCH /api/v1/grades/batch`.

---

### Ruta 32: `/intranet/calificaciones/actividades`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/calificaciones/actividades`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Calendario de Actividades Evaluadas, Entregas y Plazos (`ActividadesPlazosPanel`) · Módulo M8 (Evaluación, Calificaciones y Modo Excel) · **Squad 3 — Calificaciones y Modo Excel**.
   - **Propósito funcional general:** Programar tareas, exámenes, proyectos y exposiciones vinculadas a competencias CNEB con fecha límite de entrega, así como monitorear en un semáforo de plazos el avance porcentual de carga docente antes del cierre de bimestre.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-79`, `RF-80`, `RF-81`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P30), [`frontend/app/(intranet)/intranet/calificaciones/actividades/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/calificaciones/actividades/page.tsx), [`frontend/modules/squads/squad_3_calificaciones/components/ActividadesPlazosPanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_3_calificaciones/components/ActividadesPlazosPanel.tsx), [`backend/src/routes/curriculum.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/curriculum.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-79 / CU-NOT-12:** Programación y listado de tareas, proyectos y exámenes (`GET` y `POST /api/v1/curriculum/activities`) | Registro/Creación / Lectura/Consulta | **`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`:** Consultan todas las actividades programadas por curso/competencia, su tipo (`TAREA`, `EXAMEN`, `PROYECTO`, `EXPOSICION`), fecha programada y días restantes, y pueden registrar nuevas actividades.<br>**`SECRETARIA` y `PORTERIA`:** **Sin acceso** (`403`). | **`DOCENTE`, `DOCENTE_CONTRATADO`, `TUTOR_AULA`:** Crean nuevas actividades seleccionando `Curso`, `Competencia CNEB`, `Tipo`, `Título`, `Descripción` y `Fecha límite`, y consultan el cronograma.<br>**`PRACTICANTE`:** Acceso en **Modo Solo Lectura** (`canCreateActivity = false` en UI y bloqueado en `POST /curriculum/activities`).<br>**`AUXILIAR`:** **Sin acceso** (`403`). | **Restringido/Sin acceso** (`403` — consulta el widget lateral `Próximas tareas y exámenes` en `/intranet/mis-calificaciones`). | **Restringido/Sin acceso** (`403` — consulta sus próximas actividades en `/intranet/mis-calificaciones`). |
| **RF-81 / CU-NOT-14:** Monitor de plazos de cierre de bimestre y avance de carga de notas | Lectura/Consulta | **`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`:** Visualizan el semáforo de plazos de cada bimestre (fecha de cierre, días restantes o estado cerrado) y la barra de progreso de notas registradas vs. esperadas en el curso seleccionado. | **`DOCENTE`, `DOCENTE_CONTRATADO`, `TUTOR_AULA`, `PRACTICANTE`:** Visualizan cuántos días faltan para el cierre del bimestre y el porcentaje de notas completadas en la planilla. | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** `allowedRoles: ['SUPERADMIN', 'DIRECTIVO', 'COORDINADOR_ACADEMICO', 'DOCENTE', 'DOCENTE_CONTRATADO', 'TUTOR_AULA', 'PRACTICANTE']`.
   - **Dependencias de estado o tiempo:** Las actividades requieren asociarse obligatoriamente a una competencia CNEB (`competenciaId`) del curso seleccionado.
   - **Discrepancias Documentación vs. Código:** Según `ActividadesPlazosPanel.tsx` y `estado-real-rf-2026-11-22.md`, **`RF-80` (Control de estado de entrega de tareas por estudiante: `ENTREGADO`, `TARDE`, `NO_ENTREGADO`)** aún no cuenta con tabla ni endpoint en el backend; la pantalla muestra una alerta informativa explícita indicando que el seguimiento individual de entregas aún no está habilitado en el servidor.

---

### Ruta 33: `/intranet/calificaciones/rectificaciones`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/calificaciones/rectificaciones`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Rectificación Extraordinaria de Notas sobre Periodos Cerrados (`RectificacionesPanel`) · Módulo M8 (Evaluación, Calificaciones y Modo Excel) · **Squad 3 — Calificaciones y Modo Excel**.
   - **Propósito funcional general:** Gestionar el flujo extraordinario donde un docente titular solicita corregir una calificación perteneciente a un periodo académico cerrado y un directivo distinto del solicitante aprueba o rechaza la solicitud dejando rastro inmutable en auditoría.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-43`, `RF-66`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P29), [`estado-real-rf-2026-11-22.md`](../02-ingenieria-requisitos/trazabilidad/estado-real-rf-2026-11-22.md), [`frontend/app/(intranet)/intranet/calificaciones/rectificaciones/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/calificaciones/rectificaciones/page.tsx), [`frontend/modules/squads/squad_3_calificaciones/components/RectificacionesPanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_3_calificaciones/components/RectificacionesPanel.tsx).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-43, RF-66 / CU-NOT-11:** Solicitud y resolución de rectificación extraordinaria sobre actas cerradas | Validación/Aprobación / Registro/Creación (Pendiente de Backend) | **`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`:** Tienen acceso a la ruta. Actualmente visualizan el aviso `Rectificación aún no disponible: El servicio de rectificaciones extraordinarias aún no está habilitado` y estado vacío honesto (sin mocks en navegador).<br>**`SECRETARIA` y `PORTERIA`:** **Sin acceso** (`403`). | **`DOCENTE`:** Tiene acceso a la ruta y visualiza el aviso de servicio aún no habilitado en el backend.<br>**`DOCENTE_CONTRATADO`, `TUTOR_AULA`, `AUXILIAR`, `PRACTICANTE`:** **Sin acceso** (`403` en `IntranetShell`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** `allowedRoles: ['SUPERADMIN', 'DIRECTIVO', 'COORDINADOR_ACADEMICO', 'DOCENTE']`.
   - **Dependencias de estado o tiempo:** Por regla de negocio (`RF-43`), el aprobador (`DIRECTIVO`) debe ser un usuario distinto al solicitante (`DOCENTE`) y toda modificación sobre un periodo cerrado debe quedar encadenada en `logs_auditoria` (`RF-66`).
   - **Discrepancias Documentación vs. Código:** **Brecha Backend (`RF-43` No Implementado):** Como declara `RectificacionesPanel.tsx` (líneas 8–10) y `estado-real-rf-2026-11-22.md`, el backend aún no expone los endpoints `POST /api/v1/grades/rectifications` ni `PATCH /api/v1/grades/rectifications/:id/decide`. Siguiendo la directiva *Mock-Free*, la interfaz informa honestamente que el servicio no está disponible en lugar de simular solicitudes en `localStorage`.

---

### Ruta 34: `/intranet/mis-calificaciones`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/mis-calificaciones`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Portal Familiar y Estudiantil de Consulta de Calificaciones (`MisCalificacionesPortalView`) · Módulo M8 (Evaluación, Calificaciones y Modo Excel) · **Squad 3 — Calificaciones y Modo Excel**.
   - **Propósito funcional general:** Ofrecer una boleta digital de solo lectura para padres de familia y estudiantes donde consultan exclusivamente las calificaciones publicadas (`publicada = true`), su logro literal CNEB (`AD`, `A`, `B`, `C`), el desglose por criterio ponderado, la conclusión descriptiva del docente y el calendario de próximas tareas y exámenes.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-44`, `RF-79`, `RF-82`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P31), [`frontend/app/(intranet)/intranet/mis-calificaciones/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/mis-calificaciones/page.tsx), [`frontend/modules/squads/squad_3_calificaciones/components/MisCalificacionesPortalView.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_3_calificaciones/components/MisCalificacionesPortalView.tsx), [`backend/src/routes/grades.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/grades.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-44, RF-82 / CU-NOT-09, CU-NOT-15:** Consulta de boleta de calificaciones publicadas, logro CNEB y conclusiones descriptivas (`GET /guardians/students` → `GET /grades/sheet`) | Lectura/Consulta | **Restringido por Privacidad en UI:** Aunque `navigation.config.ts` permite la ruta, `MisCalificacionesPortalView.tsx` (línea 90: `if (user && !isFamilyRole)`) bloquea la vista mostrando la tarjeta **`Vista Exclusiva de Familia — Protección de Datos Estudiantiles`** con botón `Volver a mi Panel Principal` (`/intranet`). | **Restringido por Privacidad en UI:** Muestra la misma tarjeta **`Vista Exclusiva de Familia`** (salvo que el docente conmute su rol activo a `APODERADO`). | **`APODERADO` (Acceso Total de Solo Lectura):** Si tiene varios hijos vinculados en `GET /api/v1/guardians/students`, elige al estudiante en el selector `Estudiante`, selecciona el `Bimestre`, visualiza sección y `DNI ****1234`, tarjetas desplegables por cada curso con promedio vigesimal, badge literal (`AD`, `A`, `B`, `C`), lista de criterios (`nombre × peso: nota`), conclusión descriptiva del docente y panel lateral `Próximas tareas y exámenes`. | **`ESTUDIANTE` (Brecha de Endpoint):** Entra a la vista de boleta, pero `loadPortalStudents` devuelve `supported: false` porque no existe en `/api/v1` un endpoint que resuelva automáticamente la `matricula_id` propia de la cuenta `ESTUDIANTE`, mostrando el aviso: `Consulta no disponible para esta cuenta: La consulta directa desde cuentas de estudiante aún no está habilitada`. |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** En el backend (`grades.routes.ts`, líneas 89–103), `GET /api/v1/grades/sheet` detecta si el usuario es exclusivamente `APODERADO` o `ESTUDIANTE` (`isRestrictedViewer`) y filtra en SQL `AND c.publicada = true`, ocultando cualquier nota en borrador (`RF-44`, `RF-82`).
   - **Dependencias de estado o tiempo:** Un padre de familia solo ve estudiantes cuyo vínculo en `estudiante_apoderados` esté activo y verificado (`GET /api/v1/guardians/students`).
   - **Discrepancias Documentación vs. Código:**
     1. **Falta de resolución de matrícula propia para `ESTUDIANTE`:** En `MisCalificacionesPortalView.tsx` (línea 10 y líneas 143–150), la cuenta `ESTUDIANTE` no puede cargar sus propias notas porque `GET /academics/enrollments` no filtra ni expone un endpoint `GET /academics/enrollments/me`.
     2. **Visibilidad en Sidebar:** En `navigation.config.ts`, `calificaciones-portal` (`/intranet/mis-calificaciones`) tiene los 12 roles en `allowedRoles`, por lo que aparece en el menú lateral de personal administrativo y docente, quienes al hacer clic ven la pantalla de bloqueo "Vista Exclusiva de Familia". Debería limitarse a `['APODERADO', 'ESTUDIANTE']`.

---

### Ruta 35: `/intranet/analitica`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/analitica`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Resumen de Analítica Institucional, Cuadros de Mérito y Ficha 360° (`AnaliticaModuleView`) · Módulos M9 y M10 · **Squad 4 — Analítica y Dashboards**.
   - **Propósito funcional general:** Presentar una síntesis ejecutiva de los indicadores académicos y de asistencia del plantel (Rendimiento promedio vigesimal, Asistencia promedio y Alertas de riesgo alto de deserción), tarjetas de acceso hacia las 5 pantallas analíticas del Squad 4 y la tabla interactiva del Cuadro de Mérito por sección con apertura modal del Radar 360°.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-47` al `RF-58`, `RF-83`, `RF-89`), [`SDD-2026-027/SPEC.md`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/SDD_VERSIONES/MODULOS/M09_M10_ANALITICA_DASHBOARDS/SDD-2026-027/SPEC.md), [`frontend/app/(intranet)/intranet/analitica/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/analitica/page.tsx), [`frontend/modules/squads/squad_4_analitica/AnaliticaModuleView.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_4_analitica/AnaliticaModuleView.tsx), [`backend/src/routes/analytics.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/analytics.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-50, RF-52, RF-55 / CU-MAP-04:** Consulta de 3 KPIs institucionales, Cuadro de Mérito por sección y apertura de Ficha 360° (`GET /api/v1/analytics/merit-ranking`, `/heatmap`, `/dropout-alerts`) | Lectura/Consulta | **`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`:** Poseen el permiso `reports:read` en BD. Visualizan los 3 KPIs (`Rendimiento académico / 20`, `Asistencia promedio %`, `Riesgo alto de deserción`), las 5 tarjetas de navegación (`Mapas de calor`, `Tablero directivo`, `Alertas de deserción`, `Impacto SSU`, `Citas con apoderados`), el selector de sección y la tabla `Cuadro de mérito` (`Puesto`, `Estudiante`, `Sección`, `Evaluaciones`, `Promedio + Logro CNEB`, botón `Radar 360°`).<br>**`SECRETARIA`:** Está en `allowedRoles` de `navigation.config.ts`, pero no tiene `reports:read` en el seed `rol_permisos_core`, por lo que las 3 llamadas a `/api/v1/analytics/*` devuelven **`403 INSUFFICIENT_PERMISSIONS`**.<br>**`PORTERIA`:** **Sin acceso** (`403`). | **`DOCENTE` y `DOCENTE_CONTRATADO`:** Poseen `reports:read` en BD; visualizan los KPIs, el Cuadro de Mérito y pueden abrir el modal `Radar 360°`.<br>**`TUTOR_AULA`, `AUXILIAR`, `PRACTICANTE`:** Están en `allowedRoles` de `/intranet/analitica`, pero si su usuario no tiene adicionalmente el rol `DOCENTE`, el backend rechaza las llamadas `/analytics/*` con **`403`** por carecer de `reports:read`. | **`APODERADO` (Brecha de Permisos):** Está incluido en `allowedRoles` de `/intranet/analitica` en `navigation.config.ts`, pero el backend (`analytics.routes.ts`, endurecido en `SDD-2026-027`) exige `requirePermission('reports:read')` en `/merit-ranking`, `/heatmap` y `/dropout-alerts`. Como `APODERADO` no tiene `reports:read`, la pantalla muestra bloque de error **`403 No cuenta con el permiso requerido (reports:read)`**. | **Restringido/Sin acceso** (`403` en `IntranetShell`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** En el backend (`analytics.routes.ts`), todos los endpoints analíticos (excepto `/appointments*`) exigen `requirePermission('reports:read')`. En `database/init/01_esquema_consolidado.sql`, `reports:read` solo está asignado a `SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`, `DOCENTE` y `DOCENTE_CONTRATADO`.
   - **Dependencias de estado o tiempo:** Los promedios del cuadro de mérito y mapa de calor se calculan sobre las vistas materializadas `vm_rendimiento_seccion` y `vm_asistencia_mensual` (con fallback a consulta directa sobre `calificaciones` y `asistencia_estudiantes`).
   - **Discrepancias Documentación vs. Código:** **Desalineación Sidebar vs. Permiso `reports:read`:** `navigation.config.ts` permite entrar a `/intranet/analitica` a `SECRETARIA`, `TUTOR_AULA`, `AUXILIAR`, `PRACTICANTE` y `APODERADO`, quienes reciben error `403` del backend al cargar los datos porque no tienen el permiso `reports:read`.

---

### Ruta 36: `/intranet/analitica/mapas-calor`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/analitica/mapas-calor`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Mapas de Calor de Rendimiento y Asistencia Diaria con Drill-Down (`MapasCalorPanel` + `AsistenciaDiariaHeatmap`) · Módulo M9 (Mapas de Calor Académicos y de Asistencia) · **Squad 4 — Analítica y Dashboards**.
   - **Propósito funcional general:** Visualizar una matriz cromática (semáforo térmico de 4 niveles) de rendimiento académico vigesimal/CNEB y de asistencia diaria por sección (excluyendo días no lectivos `RF-10`), comparativa de barras entre secciones, ranking de secciones en riesgo (`< 13`) y panel lateral *drill-down* (`Sheet`) con la lista nominal de alumnos de la celda seleccionada y acceso a su Ficha 360°.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-47`, `RF-48`, `RF-49`, `RF-50`, `RF-51`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P32), [`SDD-2026-026/SPEC.md`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/SDD_VERSIONES/MODULOS/M09_M10_ANALITICA_DASHBOARDS/SDD-2026-026/SPEC.md), [`frontend/app/(intranet)/intranet/analitica/mapas-calor/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/analitica/mapas-calor/page.tsx), [`frontend/modules/squads/squad_4_analitica/components/MapasCalorPanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_4_analitica/components/MapasCalorPanel.tsx), [`frontend/modules/squads/squad_4_analitica/components/AsistenciaDiariaHeatmap.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_4_analitica/components/AsistenciaDiariaHeatmap.tsx).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-47, RF-48, RF-49, RF-51 / CU-MAP-01 al 05:** Exploración del mapa de calor académico, mapa diario de asistencia y panel lateral Drill-Down por sección (`GET /api/v1/analytics/heatmap`, `/attendance/daily-heatmap`, `/sections/:id/detail`) | Lectura/Consulta | **`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`:** Alternan entre las pestañas `Rendimiento académico` (escala `≥ 16`, `13–15.9`, `11–12.9`, `< 11`) y `Asistencia y puntualidad` (incluye el heatmap diario `AsistenciaDiariaHeatmap` filtrable por rango de fechas `Desde`/`Hasta` hasta 366 días y `Nivel: Inicial/Primaria/Secundaria`). Al hacer clic en cualquier celda de sección, abren el `Sheet` lateral con la tabla de alumnos (`#Puesto`, `Alumno`, `DNI ****1234`, `Prom. + Logro`, `Faltas`, `Riesgo`, botón `360°`).<br>**`SECRETARIA` y `PORTERIA`:** **Sin acceso** (`403`). | **`DOCENTE` y `DOCENTE_CONTRATADO`:** Acceso completo de consulta al mapa de calor académico, mapa de asistencia diaria y drill-down por sección.<br>**`TUTOR_AULA`:** Habilitado en `navigation.config.ts`, pero si no posee además el rol `DOCENTE`, el backend rechaza la consulta con `403` por falta de `reports:read`.<br>**`AUXILIAR` y `PRACTICANTE`:** **Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** `allowedRoles: ['SUPERADMIN', 'DIRECTIVO', 'COORDINADOR_ACADEMICO', 'DOCENTE', 'DOCENTE_CONTRATADO', 'TUTOR_AULA']`. Protegido en backend por `requirePermission('reports:read')`.
   - **Dependencias de estado o tiempo:** `GET /api/v1/analytics/attendance/daily-heatmap` excluye mediante `NOT EXISTS (SELECT 1 FROM dias_no_lectivos ...)` los feriados configurados en `RF-10` y valida rangos de hasta 366 días (`SDD-2026-026`).
   - **Discrepancias Documentación vs. Código:** `MapasCalorPanel.tsx` incluye una nota `ApiGapNote` (línea 220) explicando que `vm_rendimiento_seccion` consolida actualmente un promedio general por sección y periodo (una columna general), en lugar de desagregar cada columna por área curricular individual (`RF-47`).

---

### Ruta 37: `/intranet/analitica/tablero-directivo`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/analitica/tablero-directivo`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Tablero Directivo Multilente, Cumplimiento Docente y Diagnóstico Integral (`TableroDirectivoPanel view="tablero"`) · Módulo M10 (Dashboards Directivos, Ficha 360° y Deserción) · **Squad 4 — Analítica y Dashboards**.
   - **Propósito funcional general:** Proveer un dashboard ejecutivo con 3 lentes conmutables (`Dirección`, `Coordinación`, `Docente`), tabla compacta de alertas de deserción, monitor de barras de progreso de cumplimiento docente en el registro de notas y generador imprimible/PDF del Reporte de Diagnóstico Integral para el Consejo Académico.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-52`, `RF-53`, `RF-54`, `RF-58`, `RF-83`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P33), [`frontend/app/(intranet)/intranet/analitica/tablero-directivo/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/analitica/tablero-directivo/page.tsx), [`frontend/modules/squads/squad_4_analitica/components/TableroDirectivoPanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_4_analitica/components/TableroDirectivoPanel.tsx), [`backend/src/routes/analytics.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/analytics.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-52, RF-53, RF-54, RF-83 / CU-DSH-01 al 03:** Tablero ejecutivo por lente (`Dirección`, `Coordinación`, `Docente`) y Monitor de Cumplimiento Docente (`GET /api/v1/analytics/teacher-compliance`, `/heatmap`, `/dropout-alerts`) | Lectura/Consulta | **`SUPERADMIN` y `DIRECTIVO`:** Disponen de los 3 lentes (`Dirección`, `Coordinación`, `Docente`). En lente `Dirección` ven: `Promedio institucional`, `Asistencia institucional`, `Alertas de riesgo alto`, `Cumplimiento docente %`. En `Cumplimiento docente de notas` ven el ranking de todos los docentes con barra de progreso y badge de evaluaciones `retrasadas (< 50%)`.<br>**`COORDINADOR_ACADEMICO`:** Dispone de los lentes `Coordinación` (`Secciones bajo 13`, `Evaluaciones retrasadas`, `Evaluaciones completas`, `Estudiantes a intervenir`) y `Docente`.<br>**`SECRETARIA` y `PORTERIA`:** **Sin acceso** (`403`). | **Restringido en Sidebar (`403` en `IntranetShell`):** `navigation.config.ts` reserva `/intranet/analitica/tablero-directivo` a `['SUPERADMIN', 'DIRECTIVO', 'COORDINADOR_ACADEMICO']` (aunque el componente interno `TableroDirectivoPanel` contiene un lente `docente` que filtra `c.docenteId === userId`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |
| **RF-58 / CU-DSH-07:** Generación e impresión PDF del Reporte de Diagnóstico Integral para el Consejo Académico (`DiagnosticReportDialog`) | Descarga/Exportación (Reporte PDF) | **`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`:** Botón `Reporte diagnóstico` abre modal con membrete oficial UNSCH y 4 secciones numeradas (`1. Rendimiento académico`, `2. Riesgo de deserción`, `3. Cumplimiento docente`, `4. Recomendaciones automáticas`) listas para exportar con `Imprimir / PDF`. | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** `allowedRoles: ['SUPERADMIN', 'DIRECTIVO', 'COORDINADOR_ACADEMICO']`.
   - **Dependencias de estado o tiempo:** Una evaluación docente se clasifica como `COMPLETO` cuando `avancePorcentaje >= 100%`, `EN_PROGRESO` entre `50%` y `99.9%`, y `RETRASADO` cuando es `< 50%`.
   - **Discrepancias Documentación vs. Código:** `RF-54` contempla un dashboard pedagógico para el docente (`lensesForRoles` en `TableroDirectivoPanel.tsx` incluye el lente `'docente'`), pero en `navigation.config.ts` no se incluyó a `DOCENTE` en `allowedRoles` de `/intranet/analitica/tablero-directivo`, impidiendo que los docentes accedan a ese lente desde la ruta.

---

### Ruta 38: `/intranet/analitica/desercion`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/analitica/desercion`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Alertas Tempranas de Deserción y Repitencia (`TableroDirectivoPanel view="desercion"`) · Módulo M10 (Dashboards Directivos, Ficha 360° y Deserción) · **Squad 4 — Analítica y Dashboards**.
   - **Propósito funcional general:** Presentar el padrón completo y priorizado de estudiantes con riesgo de deserción o repitencia escolar, clasificados en nivel `ALTO` (`≥ 5` faltas injustificadas), `MEDIO` (`≥ 3` faltas o `≥ 5` tardanzas injustificadas) y `BAJO`, con buscador, filtro por nivel de riesgo y acceso directo a la Ficha 360° de cada alumno.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-24`, `RF-55`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P33), [`frontend/app/(intranet)/intranet/analitica/desercion/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/analitica/desercion/page.tsx), [`frontend/modules/squads/squad_4_analitica/components/TableroDirectivoPanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_4_analitica/components/TableroDirectivoPanel.tsx), [`backend/src/routes/analytics.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/analytics.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-55 / CU-DSH-04:** Listado priorizado de riesgo de deserción y repitencia (`GET /api/v1/analytics/dropout-alerts`) | Lectura/Consulta | **`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`:** Filtran por `Buscar estudiante o sección` y `Nivel de riesgo` (`Todos`, `Alto`, `Medio`, `Bajo`). Visualizan tabla paginada (50 filas por bloque) con columnas: `#`, `Estudiante (Sección + DNI ****----)`, `Faltas`, `Tardanzas`, `Inasistencia %`, `Áreas desaprob.`, `Apoderado`, `Riesgo (Badge ALTO/MEDIO/BAJO)` y botón `Abrir Ficha 360°`.<br>**`SECRETARIA` y `PORTERIA`:** **Sin acceso** (`403`). | **`TUTOR_AULA` y `AUXILIAR`:** Tienen acceso a la ruta en `navigation.config.ts`. Si el `TUTOR_AULA` posee también el rol `DOCENTE`, carga la tabla completa; si solo tiene `TUTOR_AULA` o `AUXILIAR`, el backend `GET /analytics/dropout-alerts` rechaza la petición con **`403`** por exigir `reports:read`.<br>**`DOCENTE` (sin tutoría) y `PRACTICANTE`:** **Sin acceso** en Sidebar (`403`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** `allowedRoles: ['SUPERADMIN', 'DIRECTIVO', 'COORDINADOR_ACADEMICO', 'TUTOR_AULA', 'AUXILIAR']`.
   - **Dependencias de estado o tiempo:** Regla de clasificación en backend (`analytics.routes.ts` líneas 123–128): `faltas_injustificadas >= 5` → `ALTO`; `faltas_injustificadas >= 3 || tardanzas_injustificadas >= 5` → `MEDIO`; resto → `BAJO`.
   - **Discrepancias Documentación vs. Código:**
     1. `TUTOR_AULA` y `AUXILIAR` están autorizados en `navigation.config.ts` para usar `/intranet/analitica/desercion`, pero en `01_esquema_consolidado.sql` no tienen asignado el permiso `reports:read` exigido por `analytics.routes.ts`.
     2. La consulta SQL de `GET /api/v1/analytics/dropout-alerts` no hace `JOIN` con áreas desaprobadas ni con teléfono del apoderado, por lo que `TableroDirectivoPanel.tsx` muestra `"—"` en las columnas `Áreas desaprob.` y `Apoderado` junto con un `ApiGapNote` explicativo.

---

### Ruta 39: `/intranet/analitica/estudiante/[id]/360`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/analitica/estudiante/[id]/360`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Ficha Integral y Radiografía Escolar 360° (`FichaEstudiante360View`) · Módulo M10 (Dashboards Directivos, Ficha 360° y Deserción) · **Squad 4 — Analítica y Dashboards**.
   - **Propósito funcional general:** Consolidar en una vista dedicada e imprimible la radiografía integral de un estudiante específico identificado por su UUID (`[id]`): cabecera con DNI enmascarado y código SIAGIE, promedio general vigesimal y logro CNEB, gráfico SVG de Radar Pedagógico Pentagonal de 5 dimensiones (`Rendimiento académico`, `Asistencia`, `Puntualidad`, `Participación familiar`, `Convivencia`), 4 KPIs, historial reciente y actas de observaciones de tutoría.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-56`, `RF-68`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P34), [`frontend/app/(intranet)/intranet/analitica/estudiante/[id]/360/page.tsx`](file:///c:/2026%20-%202/zapatex/school-management-system/frontend/app/(intranet)/intranet/analitica/estudiante/%5Bid%5D/360/page.tsx), [`frontend/modules/squads/squad_4_analitica/components/FichaEstudiante360View.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_4_analitica/components/FichaEstudiante360View.tsx), [`backend/src/routes/analytics.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/analytics.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-56 / CU-DSH-05:** Visualización e impresión PDF del Radar Pedagógico Pentagonal y Ficha 360° (`GET /api/v1/analytics/students/:id/360`) | Lectura/Consulta / Descarga/Exportación | **`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`:** Visualizan la ficha completa del estudiante (`Nombre`, `DNI ****1234`, `SIAGIE`, `Sección`, `Promedio / 20`, `Logro CNEB`), el SVG `RadarPentagonal` de 5 ejes (0–100%), los 4 KPIs (`Evaluaciones`, `Asistencia %`, `Faltas injustificadas`, `Observaciones de tutoría`), las actas de citas realizadas (`motivo`, `acuerdos`, `fecha`) y el botón `Imprimir / PDF`.<br>**`SECRETARIA` y `PORTERIA`:** El backend rechaza `GET /analytics/students/:id/360` con **`403`** por no tener `reports:read`. | **`DOCENTE` y `DOCENTE_CONTRATADO`:** Poseen `reports:read`; visualizan e imprimen la Ficha 360° completa de cualquier estudiante.<br>**`TUTOR_AULA`, `AUXILIAR`, `PRACTICANTE`:** Si no tienen además el rol `DOCENTE`, el backend devuelve **`403 INSUFFICIENT_PERMISSIONS`**. | **Restringido/Sin acceso:** Si navega por URL directa, la página intenta llamar a `GET /api/v1/analytics/students/:id/360` y el backend la bloquea con **`403`** (`requirePermission('reports:read')`). | **Restringido/Sin acceso:** Bloqueado por el backend con **`403`** (`requirePermission('reports:read')`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** Ruta dinámica contextual (no listada en `ALL_INTRANET_NAV_ITEMS`). Por no estar en `ALL_INTRANET_NAV_ITEMS`, `isForbiddenRoute` de `IntranetShell.tsx` no la bloquea en el cliente, recayendo el control de acceso en el middleware `requirePermission('reports:read')` de `GET /api/v1/analytics/students/:id/360` (añadido en `SDD-2026-027`).
   - **Dependencias de estado o tiempo:** Las observaciones de tutoría que aparecen en la Ficha 360° provienen de las citas docente-apoderado cerradas en estado `REALIZADA` con acuerdos registrados en `/intranet/citas` (`RF-89`).
   - **Discrepancias Documentación vs. Código:** En `analytics.routes.ts`, el endpoint `GET /students/:id/360` devuelve un objeto resumido (`grades`, `attendance`), y `analitica.service.ts` construye los 5 ejes del radar dejando con valor `null` ("Sin datos") las dimensiones que no tienen fuente en la respuesta (`Participación familiar` / `Convivencia` cuando no hay citas), además de mostrar el `ApiGapNote` sobre el historial detallado por fecha.

---

### Ruta 40: `/intranet/analitica/impacto-ssu`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/analitica/impacto-ssu`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Panel de Impacto y Acreditación del Servicio Social Universitario IS-480 (`ImpactoSsuCitasPanel defaultTab="ssu"`) · Módulo M10 (Dashboards Directivos, Ficha 360° y Deserción) · **Squad 4 — Analítica y Dashboards**.
   - **Propósito funcional general:** Monitorear el avance de horas acumuladas frente a la meta institucional (120 h / 200 h) de cada integrante del proyecto de Servicio Social Universitario IS-480 por squad/módulo responsable, permitiendo a Dirección y Superadmin actualizar las horas acreditadas.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-57`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P35), [`frontend/app/(intranet)/intranet/analitica/impacto-ssu/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/analitica/impacto-ssu/page.tsx), [`frontend/modules/squads/squad_4_analitica/components/ImpactoSsuCitasPanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_4_analitica/components/ImpactoSsuCitasPanel.tsx), [`backend/src/routes/analytics.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/analytics.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-57 / CU-DSH-06:** Consulta de métricas de horas SSU por integrante y squad (`GET /api/v1/analytics/ssu/impact`) | Lectura/Consulta | **`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`:** Visualizan 4 KPIs (`Integrantes`, `Horas acumuladas / Meta conjunta`, `Avance global %`, `Metas cumplidas`) y tabla `Avance por integrante` (`Integrante`, `Módulo`, `Barra de Avance %`, `Horas acumuladas / meta`, `Actualizado`, `Acción`).<br>**`SECRETARIA` y `PORTERIA`:** **Sin acceso** (`403`). | **`PRACTICANTE`:** Está incluido en `allowedRoles` de `/intranet/analitica/impacto-ssu`, pero `GET /api/v1/analytics/ssu/impact` exige `requirePermission('reports:read')`, permiso que `PRACTICANTE` no posee en BD, recibiendo **`403`** al cargar la tabla.<br>**`DOCENTE`, `DOCENTE_CONTRATADO`, `TUTOR_AULA`, `AUXILIAR`:** **Sin acceso** a esta ruta en Sidebar (`403`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |
| **RF-57 / CU-DSH-06:** Actualización de horas SSU acumuladas (`PATCH /api/v1/analytics/ssu/impact/:id`) | Edición | **`SUPERADMIN` y `DIRECTIVO`:** Tienen habilitado el botón `Horas` (`canEdit = true`), que abre el modal `Actualizar horas SSU` (0 a 200 h) y guarda en `PATCH /analytics/ssu/impact/:id`.<br>**`COORDINADOR_ACADEMICO`:** Botón `Horas` deshabilitado (`disabled={!canEdit}`) y bloqueado en backend (`requireRoles(['SUPERADMIN', 'DIRECTIVO'])`). | **`PRACTICANTE`:** Botón `Horas` deshabilitado (`Solo Lectura`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** `allowedRoles: ['SUPERADMIN', 'DIRECTIVO', 'COORDINADOR_ACADEMICO', 'PRACTICANTE']`.
   - **Dependencias de estado o tiempo:** Valida que las horas acumuladas sean un número decimal entre `0` y `200`.
   - **Discrepancias Documentación vs. Código:** Al igual que en otras rutas de Squad 4, `PRACTICANTE` tiene permiso de ruta en el frontend (`navigation.config.ts`), pero `GET /api/v1/analytics/ssu/impact` exige `requirePermission('reports:read')`, impidiendo que el practicante vea la tabla.

---

### Ruta 41: `/intranet/citas`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/citas`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Agenda de Citas Docente–Apoderado y Actas de Atención (`ImpactoSsuCitasPanel defaultTab="citas"`) · Módulo M10 (Dashboards Directivos, Ficha 360° y Deserción) · **Squad 4 — Analítica y Dashboards**.
   - **Propósito funcional general:** Gestionar la comunicación formal entre docentes/tutores y padres de familia mediante la publicación de franjas horarias de atención (presenciales o virtuales), la reserva de entrevistas por parte de los apoderados, el control de cancelaciones (con marca de cancelación tardía `< 24 h`) y el registro del acta breve de acuerdos que alimenta la Ficha 360° del estudiante.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-89`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P35), [`frontend/app/(intranet)/intranet/citas/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/citas/page.tsx), [`frontend/modules/squads/squad_4_analitica/components/ImpactoSsuCitasPanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_4_analitica/components/ImpactoSsuCitasPanel.tsx), [`backend/src/routes/analytics.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/analytics.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-89 / CU-DSH-09:** Consulta de franjas de atención disponibles y citas programadas (`GET /api/v1/analytics/appointments/slots` y `GET /api/v1/analytics/appointments`) | Lectura/Consulta | **`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`:** Visualizan la lista de `Franjas de atención` (`Fecha/Hora inicio–fin`, `Docente`, `Modalidad Presencial/Virtual`, `Lugar o enlace`, badge `Disponible`/`Ocupada`) y la lista de `Citas programadas` (`Estudiante`, `DNI ****----`, `Horario`, `Estado RESERVADA/REALIZADA/CANCELADA/CANCELACION_TARDIA`, `Motivo`, `Acuerdos`).<br>**`SECRETARIA` y `PORTERIA`:** **Sin acceso** (`403`). | **`DOCENTE`, `DOCENTE_CONTRATADO`, `TUTOR_AULA`:** Visualizan las franjas publicadas y las citas programadas.<br>**`AUXILIAR` y `PRACTICANTE`:** **Sin acceso** (`403`). | **`APODERADO`:** Visualiza las franjas de atención publicadas por los docentes y sus citas programadas. | **Restringido/Sin acceso** (`403`). |
| **RF-89 / CU-DSH-09:** Publicación de nueva franja de atención docente (`POST /api/v1/analytics/appointments/slots`) | Registro/Creación | **`SUPERADMIN` y `DIRECTIVO`:** Tienen habilitado el botón `Publicar franja` (`ROLES_PUBLISH_SLOTS`), definiendo `Fecha`, `Hora inicio`, `Hora fin`, `Modalidad (PRESENCIAL/VIRTUAL)` y `Lugar o enlace`.<br>**`COORDINADOR_ACADEMICO`:** No tiene botón `Publicar franja` (`canPublish = false`). | **`DOCENTE` y `TUTOR_AULA`:** Tienen habilitado el botón `Publicar franja` y crean sus bloques de atención.<br>**`DOCENTE_CONTRATADO`:** Si no tiene además el rol `DOCENTE`, el backend (`requireRoles(['SUPERADMIN', 'DIRECTIVO', 'TUTOR_AULA', 'DOCENTE'])`) no incluye `DOCENTE_CONTRATADO`. | **Restringido/Sin acceso:** No ve el botón `Publicar franja`. | **Restringido/Sin acceso** (`403`). |
| **RF-89 / CU-DSH-09:** Reserva de entrevista en franja libre (`POST /api/v1/analytics/appointments`) | Registro/Creación (Reserva) | **No habilitado en UI (`canBook = false`):** Muestra nota indicando que la reserva la realiza el apoderado desde su cuenta. | **No habilitado en UI (`canBook = false`).** | **`APODERADO` (`canBook = true`):** En cada franja disponible ve el botón **`Reservar`**, selecciona a su hijo (`Estudiante`), escribe el `Motivo` (5 a 500 caracteres) y confirma la reserva. La franja pasa a `Ocupada` (`disponible = false`). | **Restringido/Sin acceso** (`403`). |
| **RF-89 / CU-DSH-09:** Cancelación de cita y registro de Acta Breve de Atención (`PATCH /api/v1/analytics/appointments/:id`) | Edición / Validación/Aprobación | **`SUPERADMIN` y `DIRECTIVO`:** Pueden cancelar citas reservadas y pulsar **`Registrar acta`** (ingresando `Acuerdos` de 5 a 2000 caracteres, lo que pasa la cita a `REALIZADA`).<br>**`COORDINADOR_ACADEMICO`:** Solo puede cancelar; no ve `Registrar acta`. | **`DOCENTE` y `TUTOR_AULA` (`isStaff = true`):** En citas `RESERVADA` tienen los botones `Cancelar` y **`Registrar acta`**. Al guardar el acta, los acuerdos se integran en la Ficha 360° del estudiante. | **`APODERADO`:** En sus citas `RESERVADA` tiene habilitado únicamente el botón **`Cancelar`** (si faltan `< 24 h` para la cita, el sistema la marca automáticamente como `CANCELACION_TARDIA`; si faltan `≥ 24 h`, como `CANCELADA`). No ve el botón `Registrar acta`. | **Restringido/Sin acceso** (`403`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** `allowedRoles: ['SUPERADMIN', 'DIRECTIVO', 'COORDINADOR_ACADEMICO', 'DOCENTE', 'DOCENTE_CONTRATADO', 'TUTOR_AULA', 'APODERADO']`.
   - **Dependencias de estado o tiempo:** Regla de las 24 horas (`ImpactoSsuCitasPanel.tsx` líneas 319–320): si `(new Date(a.inicio).getTime() - Date.now()) / 36e5 < 24`, la cancelación se registra con estado `CANCELACION_TARDIA`.
   - **Discrepancias Documentación vs. Código:**
     1. `ImpactoSsuCitasPanel.tsx` renderiza las dos pestañas (`Impacto SSU` y `Citas con apoderados`) tanto en `/intranet/analitica/impacto-ssu` como en `/intranet/citas`. Si un `APODERADO` entra a `/intranet/citas` y hace clic en la pestaña `Impacto SSU`, la llamada `GET /analytics/ssu/impact` falla con `403`.
     2. En `BookingForm` (línea 592), `ds.loadStudentOptions()` consulta `GET /academics/enrollments` en lugar de `GET /guardians/students`, mostrando al apoderado todos los alumnos matriculados en el selector en vez de solo sus hijos vinculados.

---

### Ruta 42: `/intranet/secretaria`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/secretaria`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Resumen de Secretaría Digital y Certificación (`SecretariaModuleView`) · Módulo M11 (Secretaría Académica, Libretas, Actas y Verificación QR) · **Squad 5 — Secretaría y Portal Web**.
   - **Propósito funcional general:** Presentar el centro de control de Secretaría Digital con 4 KPIs (Documentos emitidos, Vigentes, Solicitudes de certificados pendientes y Expedientes de Mesa de Partes por atender), tarjetas de acceso a las 6 rutas granulares y tabla con los últimos 6 documentos oficiales emitidos con su huella SHA-256, vista previa y enlace de verificación pública.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-59` al `RF-64`, `RF-86` al `RF-88`), [`frontend/app/(intranet)/intranet/secretaria/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/secretaria/page.tsx), [`frontend/modules/squads/squad_5_secretaria/SecretariaModuleView.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_5_secretaria/SecretariaModuleView.tsx), [`backend/src/routes/documents.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/documents.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-59 al RF-64, RF-86 al RF-88:** Consulta de 4 KPIs documentales, accesos a sub-módulos y últimos 6 documentos emitidos (`GET /api/v1/documents`, `/documents/requests/list`, `/documents/mesa-partes`) | Lectura/Consulta | **`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`, `COORDINADOR_ACADEMICO`:** Visualizan los 4 KPIs (`Documentos emitidos`, `Vigentes`, `Solicitudes pendientes`, `Expedientes por atender`), las 6 tarjetas hacia `Libretas`, `Actas`, `Cuadro de mérito`, `Mesa de partes`, `Certificados` y `SIAGIE`, y la tabla `Últimos documentos emitidos` (`Tipo`, `Titular`, `DNI ****----`, `Emisión`, `Huella SHA-256`, botón `Vista previa` y enlace a `/verificar/[token]`).<br>**`PORTERIA`:** **Sin acceso** (`403`). | **`DOCENTE` y `TUTOR_AULA`:** Tienen acceso en `navigation.config.ts`. Visualizan los 3 primeros KPIs y la tabla de documentos emitidos (el 4.° KPI `Expedientes por atender` queda en `—` porque `GET /documents/mesa-partes` exige rol administrativo).<br>**`DOCENTE_CONTRATADO`, `AUXILIAR`, `PRACTICANTE`:** **Sin acceso** (`403`). | **`APODERADO`:** Tiene acceso en `navigation.config.ts`. Visualiza la vista resumen y la tabla de últimos documentos emitidos. | **`ESTUDIANTE`:** Igual que Visión 3. |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** `allowedRoles: ['SUPERADMIN', 'DIRECTIVO', 'SECRETARIA', 'COORDINADOR_ACADEMICO', 'DOCENTE', 'TUTOR_AULA', 'ESTUDIANTE', 'APODERADO']`.
   - **Dependencias de estado o tiempo:** Cada documento emitido posee un `hash_sha256` y un `token_verificacion` único consultable públicamente en `/verificar/[token]`.
   - **Discrepancias Documentación vs. Código:** **Brecha de Row-Level Security en `GET /api/v1/documents` y `GET /api/v1/documents/requests/list` (Hallazgo H5):** Ambos endpoints en `documents.routes.ts` solo exigen `authenticateJwt` sin filtrar por `estudiante_id` vinculado cuando el usuario es `APODERADO` o `ESTUDIANTE`, exponiendo en la tabla los documentos emitidos de otros estudiantes del plantel.

---

### Ruta 43: `/intranet/secretaria/libretas`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/secretaria/libretas`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Emisión Oficial de Libretas y Boletas de Información con Sello SHA-256 (`EmisionOficialPanel section="libretas"`) · Módulo M11 (Secretaría Académica, Libretas, Actas y Verificación QR) · **Squad 5 — Secretaría y Portal Web**.
   - **Propósito funcional general:** Emitir individualmente o en lote las libretas y boletas de notas con sellado criptográfico SHA-256 y código QR de verificación pública, consultar el cuadro de mérito y administrar el repositorio histórico de documentos emitidos con vista previa imprimible/PDF y exportación CSV.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-59`, `RF-60`, `RF-64`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P36), [`frontend/app/(intranet)/intranet/secretaria/libretas/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/secretaria/libretas/page.tsx), [`frontend/modules/squads/squad_5_secretaria/components/EmisionOficialPanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_5_secretaria/components/EmisionOficialPanel.tsx), [`backend/src/routes/documents.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/documents.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-59, RF-60 / CU-REP-01, CU-REP-02:** Emisión individual o en lote de Libretas de Notas con huella SHA-256 (`POST /api/v1/documents/issue`) | Registro/Creación (Emisión Oficial) | **`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`:** Seleccionan tipo `Boleta / Libreta de Notas`, filtran por sección y estudiante, marcan checkboxes individuales o grupales y ejecutan `Emitir` o `Emitir en lote (N)`. El backend firma cada documento con SHA-256, genera el `token_verificacion` y abre el modal de vista previa oficial con QR, membrete UNSCH y botón `Imprimir / Guardar PDF`.<br>**`COORDINADOR_ACADEMICO`:** Visualiza la nómina y el repositorio, pero `POST /documents/issue` exige `requireRoles(['SUPERADMIN', 'DIRECTIVO', 'SECRETARIA'])`, por lo que recibe `403` si intenta emitir.<br>**`PORTERIA`:** **Sin acceso** (`403`). | **`TUTOR_AULA`:** Tiene acceso a `/intranet/secretaria/libretas` en `navigation.config.ts` para consultar y previsualizar libretas emitidas. Si carece del rol `DOCENTE`, `listMeritRanking()` (`GET /analytics/merit-ranking`) falla con `403` por `reports:read`; además `POST /documents/issue` está restringido a Secretaría/Dirección (`403`).<br>**Resto de roles docentes:** **Sin acceso** (`403`). | **`APODERADO`:** Tiene acceso a la ruta en `navigation.config.ts` para consultar y descargar libretas desde la pestaña `Repositorio emitido`. Sin embargo, la pestaña inicial `Libretas y actas oficiales` intenta cargar `GET /analytics/merit-ranking` (que devuelve `403` por exigir `reports:read`) y no oculta los botones `Emitir` (que también devuelven `403` en `POST /documents/issue`). | **`ESTUDIANTE`:** Igual que Visión 3: puede consultar la pestaña `Repositorio emitido` y abrir la vista previa PDF/QR, pero la pestaña `Libretas y actas oficiales` da error `403` en `GET /analytics/merit-ranking`. |
| **RF-60, RF-64 / CU-REP-02, CU-REP-06:** Consulta del Repositorio Emitido, Vista Previa Oficial con QR y Exportación CSV (`GET /api/v1/documents`) | Lectura/Consulta / Descarga/Exportación | **`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`, `COORDINADOR_ACADEMICO`:** En la pestaña `Repositorio emitido`, filtran por tipo de documento, buscan por titular o código, abren el modal `DocumentPreviewDialog` (con QR verificable, hash SHA-256 completo e impresión PDF) y descargan `Exportar CSV`. | **`TUTOR_AULA`:** Consulta el repositorio, abre la vista previa PDF/QR y exporta CSV. | **`APODERADO`:** Consulta la pestaña `Repositorio emitido` y abre la vista previa imprimible de la libreta con su código QR. | **`ESTUDIANTE`:** Consulta la pestaña `Repositorio emitido` y abre la vista previa imprimible de la libreta con su código QR. |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** `allowedRoles: ['SUPERADMIN', 'DIRECTIVO', 'SECRETARIA', 'COORDINADOR_ACADEMICO', 'TUTOR_AULA', 'ESTUDIANTE', 'APODERADO']`.
   - **Dependencias de estado o tiempo:** Cada emisión calcula `crypto.createHash('sha256')` sobre el payload canónico del documento y registra auditoría `ISSUE_OFFICIAL_DOCUMENT`.
   - **Discrepancias Documentación vs. Código:**
     1. `EmisionOficialPanel.tsx` no adapta las pestañas según el rol: para `APODERADO` y `ESTUDIANTE` debería mostrar únicamente la pestaña `Repositorio emitido` filtrada a sus propios documentos y ocultar la pestaña de emisión masiva (`EmissionTab`), la cual invoca `GET /analytics/merit-ranking` (`403` para padres/alumnos).
     2. `GET /api/v1/documents` no filtra en SQL por `estudiante_id` cuando el usuario es `APODERADO` o `ESTUDIANTE`.

---

### Ruta 44: `/intranet/secretaria/actas`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/secretaria/actas`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Emisión de Actas Finales y Reportes Consolidados de Asistencia (`EmisionOficialPanel section="actas"`) · Módulo M11 (Secretaría Académica, Libretas, Actas y Verificación QR) · **Squad 5 — Secretaría y Portal Web**.
   - **Propósito funcional general:** Emitir actas consolidadas de evaluación final con sello criptográfico SHA-256 y gestionar el archivo oficial de actas emitidas.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-60`, `RF-62`, `RF-63`, `RF-64`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P36), [`frontend/app/(intranet)/intranet/secretaria/actas/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/secretaria/actas/page.tsx), [`frontend/modules/squads/squad_5_secretaria/components/EmisionOficialPanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_5_secretaria/components/EmisionOficialPanel.tsx).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-62, RF-63, RF-64 / CU-REP-03, CU-REP-04:** Emisión individual o por lote de Actas Finales (`ACTA_FINAL`) con sello SHA-256 (`POST /api/v1/documents/issue`) | Registro/Creación / Descarga/Exportación | **`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`:** Inicia con el selector preconfigurado en `Acta Final de Evaluación` (`defaultType: 'ACTA_FINAL'`). Permiten emitir y sellar actas individuales o por sección, previsualizarlas para impresión/PDF y exportar el repositorio en CSV.<br>**`COORDINADOR_ACADEMICO`:** Acceso de **Solo Lectura** (puede consultar la nómina, el cuadro de mérito y el repositorio de actas, pero `POST /documents/issue` devuelve `403`).<br>**`PORTERIA`:** **Sin acceso** (`403`). | **Restringido/Sin acceso** (`403` en `IntranetShell`). | **Restringido/Sin acceso** (`403` en `IntranetShell`). | **Restringido/Sin acceso** (`403` en `IntranetShell`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** `allowedRoles: ['SUPERADMIN', 'DIRECTIVO', 'SECRETARIA', 'COORDINADOR_ACADEMICO']`.
   - **Dependencias de estado o tiempo:** El enum PostgreSQL `tipo_documento_oficial_enum` soporta `BOLETA_NOTAS`, `CERTIFICADO_ESTUDIOS`, `CONSTANCIA_MATRICULA`, `CONSTANCIA_VACANTE` y `ACTA_FINAL`.
   - **Discrepancias Documentación vs. Código:** Cuando el usuario selecciona en el desplegable el tercer tipo `REPORTE_ASISTENCIA` (`RF-63`), `EmisionOficialPanel.tsx` (líneas 217 y 320–326) deshabilita el botón de emisión y muestra una alerta amarilla informando que `REPORTE_ASISTENCIA` aún no está habilitado en el enum `tipo_documento_oficial_enum` del backend.

---

### Ruta 45: `/intranet/secretaria/cuadro-merito`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/secretaria/cuadro-merito`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Cuadro de Mérito Oficial y Puestos de Honor (`EmisionOficialPanel section="cuadro-merito"`) · Módulo M11 (Secretaría Académica, Libretas, Actas y Verificación QR) · **Squad 5 — Secretaría y Portal Web**.
   - **Propósito funcional general:** Generar el ranking oficial de excelencia académica por sección con visualización del podio de honor (1.°, 2.° y 3.° puesto), distinciones CNEB, impresión oficial y exportación en formato CSV.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-61`, `RF-64`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P36), [`frontend/app/(intranet)/intranet/secretaria/cuadro-merito/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/secretaria/cuadro-merito/page.tsx), [`frontend/modules/squads/squad_5_secretaria/components/EmisionOficialPanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_5_secretaria/components/EmisionOficialPanel.tsx).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-61, RF-64 / CU-REP-05, CU-REP-06:** Visualización del Podio de Honor por sección, impresión y exportación CSV (`GET /api/v1/analytics/merit-ranking`) | Lectura/Consulta / Descarga/Exportación | **`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`:** Abre directamente en la pestaña `Cuadro de mérito` (`tab="merito"`). Seleccionan la sección, visualizan el podio destacado de los 3 primeros puestos (`1.°`, `2.°`, `3.°` con medalla dorada y promedio a 2 decimales), la tabla completa (`Puesto`, `Estudiante`, `DNI ****----`, `Grado y sección`, `Promedio`, `Nivel CNEB`, `Distinción`) y los botones `Exportar CSV` e `Imprimir`.<br>**`SECRETARIA`:** Tiene acceso en `navigation.config.ts`, pero como `GET /analytics/merit-ranking` exige `requirePermission('reports:read')`, recibe error `403` si su usuario no cuenta con dicho permiso.<br>**`PORTERIA`:** **Sin acceso** (`403`). | **`DOCENTE`:** Posee `reports:read`; visualiza el podio de honor, filtra por sección, imprime y exporta el CSV del cuadro de mérito.<br>**`TUTOR_AULA`:** Habilitado en `navigation.config.ts`; requiere tener también el rol `DOCENTE` (o el permiso `reports:read`) para que el backend no devuelva `403`.<br>**`DOCENTE_CONTRATADO`, `AUXILIAR`, `PRACTICANTE`:** **Sin acceso** en Sidebar (`403`). | **Restringido/Sin acceso** (`403` en `IntranetShell`). | **Restringido/Sin acceso** (`403` en `IntranetShell`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** `allowedRoles: ['SUPERADMIN', 'DIRECTIVO', 'SECRETARIA', 'COORDINADOR_ACADEMICO', 'DOCENTE', 'TUTOR_AULA']`.
   - **Dependencias de estado o tiempo:** Ordena por puesto (`DENSE_RANK() OVER (PARTITION BY seccion_id ORDER BY promedio DESC)`).
   - **Discrepancias Documentación vs. Código:** `SECRETARIA` y `TUTOR_AULA` son roles principales de esta ruta en `navigation.config.ts`, pero les falta el permiso `reports:read` en el seed `01_esquema_consolidado.sql` para consumir `GET /api/v1/analytics/merit-ranking`.

---

### Ruta 46: `/intranet/secretaria/mesa-partes`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/secretaria/mesa-partes`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Bandeja Interna de Mesa de Partes y Derivación de Expedientes (`TramitesSiagiePanel section="mesa-partes"`) · Módulo M11 (Secretaría Académica, Libretas, Actas y Verificación QR) · **Squad 5 — Secretaría y Portal Web**.
   - **Propósito funcional general:** Gestionar internamente los expedientes ciudadanos ingresados por la Mesa de Partes Virtual pública (`/tramites/consulta`), permitiendo filtrarlos por estado, controlar vencimientos de plazo, derivarlos entre oficinas (`SECRETARIA`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`), observarlos para pedir subsanación, emitir la respuesta oficial al ciudadano o archivarlos.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-86`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P37), [`frontend/app/(intranet)/intranet/secretaria/mesa-partes/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/secretaria/mesa-partes/page.tsx), [`frontend/modules/squads/squad_5_secretaria/components/TramitesSiagiePanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_5_secretaria/components/TramitesSiagiePanel.tsx), [`backend/src/routes/documents.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/documents.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-86 / CU-TRA-01:** Consulta de bandeja de expedientes, derivación entre áreas y emisión de respuesta oficial (`GET /api/v1/documents/mesa-partes` y `POST /api/v1/documents/mesa-partes/:id/movements`) | Validación/Aprobación / Edición | **`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`, `COORDINADOR_ACADEMICO`:** Visualizan 4 KPIs (`Por atender`, `Derivados / en atención`, `Observados`, `Con plazo vencido`), filtro por estado (`REGISTRADO`, `DERIVADO`, `EN_ATENCION`, `OBSERVADO`, `RESPONDIDO`, `ARCHIVADO`), buscador y tabla (`Expediente EXP-2026-XXXX`, `Asunto`, `Solicitante + DNI ****1234`, `Área actual`, `Estado`, `Plazo`, botón `Atender`). Al pulsar `Atender`, ejecutan una de las 4 acciones: `Derivar a otra oficina`, `Observar / solicitar información`, `Emitir respuesta oficial` (mín. 10 caracteres) o `Archivar expediente`.<br>**`PORTERIA`:** **Sin acceso** (`403`). | **Restringido/Sin acceso** (`403` en `IntranetShell` y en `documents.routes.ts`). | **Restringido/Sin acceso a la bandeja interna (`403`):** El padre de familia o ciudadano registra su expediente y consulta el seguimiento público con su código `EXP-2026-XXXX` y DNI desde la ruta pública `/tramites/consulta` (`POST` y `GET /api/v1/public/mesa-partes*`). | **Restringido/Sin acceso** (`403`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** `allowedRoles: ['SUPERADMIN', 'DIRECTIVO', 'SECRETARIA', 'COORDINADOR_ACADEMICO']` idéntico en frontend (`navigation.config.ts`) y backend (`documents.routes.ts`).
   - **Dependencias de estado o tiempo:** Si `plazoVence < hoy` y el expediente no está `RESPONDIDO` ni `ARCHIVADO`, la columna `Plazo` se marca en rojo con alerta `VENCIDO`. Cada movimiento queda registrado en `movimientos_expediente_mesa_partes` y en `logs_auditoria`.
   - **Discrepancias Documentación vs. Código:** Ninguna. Perfecta alineación entre documentación, UI y API.

---

### Ruta 47: `/intranet/secretaria/certificados`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/secretaria/certificados`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Solicitudes y Emisión Sellada de Certificados y Constancias en Línea (`TramitesSiagiePanel section="certificados"`) · Módulo M11 (Secretaría Académica, Libretas, Actas y Verificación QR) · **Squad 5 — Secretaría y Portal Web**.
   - **Propósito funcional general:** Permitir el registro de solicitudes de Certificados de Estudios o Constancias de Matrícula y gestionar su flujo de atención por Secretaría/Dirección (Revisión → Observación/Rechazo o Aprobación con emisión automática del documento oficial sellado con SHA-256 y enlace de descarga válido por 30 días).
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-60`, `RF-87`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P37), [`frontend/app/(intranet)/intranet/secretaria/certificados/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/secretaria/certificados/page.tsx), [`frontend/modules/squads/squad_5_secretaria/components/TramitesSiagiePanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_5_secretaria/components/TramitesSiagiePanel.tsx), [`backend/src/routes/documents.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/documents.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-87 / CU-TRA-02:** Registro de nueva solicitud de certificado o constancia (`POST /api/v1/documents/requests`) | Registro/Creación | **`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`:** Pulsan `Registrar solicitud`, eligen `Certificado de Estudios` o `Constancia de Matrícula`, seleccionan al `Estudiante`, ingresan `Motivo`, `DNI del solicitante (8 dígitos)` y `Correo de notificación`.<br>**`COORDINADOR_ACADEMICO` y `PORTERIA`:** **Sin acceso** (`403`). | **Restringido/Sin acceso** (`403` en `IntranetShell`). | **`APODERADO`:** Tiene acceso a `/intranet/secretaria/certificados` en el Sidebar. Puede pulsar `Registrar solicitud` (ya que `POST /api/v1/documents/requests` solo exige `authenticateJwt`). **Limitación detectada:** El selector de estudiantes del modal `NewRequestDialog` se alimenta de `listMeritRanking()` (`GET /analytics/merit-ranking`), que falla con `403` para `APODERADO`, dejando el selector de estudiantes vacío (`Sin estudiantes disponibles`). | **`ESTUDIANTE`:** Igual que Visión 3 (`listMeritRanking()` falla con `403`, dejando el selector de estudiante sin opciones). |
| **RF-87, RF-60 / CU-TRA-02:** Revisión, observación, rechazo o aprobación con emisión SHA-256 (`PATCH /api/v1/documents/requests/:id/resolve`) | Validación/Aprobación / Descarga | **`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`:** En cada solicitud pendiente disponen de los botones `Revisar`, **`Aprobar`** (que emite en la misma transacción el documento en `documentos_oficiales_emitidos` con huella SHA-256 y vigencia de descarga de 30 días), `Observar` y `Rechazar`. Una vez aprobado, abren la vista previa PDF/QR. | **Restringido/Sin acceso** (`403`). | **`APODERADO`:** Visualiza el estado de las solicitudes y, cuando están en `APROBADO`, abre la vista previa PDF y el enlace de verificación QR. *(Nota: Los botones `Revisar`/`Aprobar`/`Observar`/`Rechazar` no se ocultan en UI para `APODERADO`, pero el backend `PATCH /documents/requests/:id/resolve` los rechaza con `403` por exigir `['SUPERADMIN', 'DIRECTIVO', 'SECRETARIA']`).* | **`ESTUDIANTE`:** Igual que Visión 3. |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** `allowedRoles: ['SUPERADMIN', 'DIRECTIVO', 'SECRETARIA', 'ESTUDIANTE', 'APODERADO']`.
   - **Dependencias de estado o tiempo:** Al aprobar una solicitud (`estado = 'EMITIDO'`), el backend genera automáticamente el documento sellado con SHA-256 y fija `enlace_expira_en = now() + interval '30 days'` (`RF-87`).
   - **Discrepancias Documentación vs. Código:**
     1. En `CertificadosTab` (`TramitesSiagiePanel.tsx`), la lista de estudiantes para el modal `NewRequestDialog` se carga desde `listMeritRanking()` (`GET /analytics/merit-ranking`, que exige `reports:read`), en lugar de usar `GET /guardians/students` para `APODERADO`, impidiendo que el padre seleccione a su hijo al crear una solicitud.
     2. Los botones administrativos `Revisar`, `Aprobar`, `Observar` y `Rechazar` en `CertificadosTab` no verifican el rol activo en cliente antes de renderizarse (aunque el backend sí bloquea su ejecución con `403`).
     3. `GET /api/v1/documents/requests/list` no filtra las solicitudes por usuario/hijo vinculado cuando el solicitante es `APODERADO` o `ESTUDIANTE`.

---

### Ruta 48: `/intranet/secretaria/siagie`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/secretaria/siagie`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Pipeline de Normalización y Exportación Homologada SIAGIE (`TramitesSiagiePanel section="siagie"`) · Módulo M11 (Secretaría Académica, Libretas, Actas y Verificación QR) · **Squad 5 — Secretaría y Portal Web** (`SDD-2026-030`).
   - **Propósito funcional general:** Ejecutar la validación previa de integridad (códigos SIAGIE, DNIs de 8 dígitos, homologación automática CNEB ↔ Vigesimal `AD↔19, A↔16, B↔13, C↔10` y detección de celdas vacías/inconsistencias) y generar lotes masivos multi-sección en formato Excel Multi-Hoja (`.xls` SpreadsheetML) o CSV UTF-8 con BOM listos para carga manual en la plataforma SIAGIE del MINEDU, dejando huella SHA-256 del lote exportado.
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-64`, `RF-88`), [`plan.md`](planeacion-pantallas-y-sidebar/plan.md) (Pantalla P37), [`SDD-2026-030/SPEC.md`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/SDD_VERSIONES/MODULOS/M11_SECRETARIA_DIGITAL/SDD-2026-030/SPEC.md), [`frontend/app/(intranet)/intranet/secretaria/siagie/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/secretaria/siagie/page.tsx), [`frontend/modules/squads/squad_5_secretaria/components/TramitesSiagiePanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_5_secretaria/components/TramitesSiagiePanel.tsx), [`backend/src/routes/documents.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/documents.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-88 / CU-REP-07 (SDD-2026-030):** Pipeline de 3 etapas de validación/homologación y generación de lotes SIAGIE (`.xls` multi-hoja y `.csv` UTF-8) (`GET` y `POST /api/v1/documents/siagie/exports`) | Validación/Aprobación / Descarga/Exportación | **`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`:** Seleccionan una, varias o todas las secciones (con filtros rápidos `Inicial`, `Primaria`, `Secundaria`), eligen `Periodo`, `Tipo de lote (NOTAS / ASISTENCIA)` y `Formato de escala (Literal CNEB / Vigesimal / Dual Homologada)`. Ejecutan `Ejecutar normalización y generar lote (N)`, revisan el reporte de las 3 etapas (`1. Validación de códigos SIAGIE y DNIs`, `2. Homologación CNEB ↔ Vigesimal`, `3. Detección de celdas vacías e inconsistencias`), descargan `Descargar Excel Multi-Hoja (.xls)` o `Descargar CSV UTF-8 con BOM (.csv)` y consultan la tabla `Historial de lotes SIAGIE generados` con su hash SHA-256.<br>**`COORDINADOR_ACADEMICO` y `PORTERIA`:** **Sin acceso** (`403`). | **Restringido/Sin acceso** (`403` en `IntranetShell` y en `documents.routes.ts`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** Exclusivo para `['SUPERADMIN', 'DIRECTIVO', 'SECRETARIA']` tanto en frontend como en backend (`documents.routes.ts`).
   - **Dependencias de estado o tiempo:** Por límite de alcance institucional (`limites_y_alcance_proyecto.md`), no existe API directa con los servidores del MINEDU; la integración es por archivo homologado. Advierte al usuario si el periodo seleccionado aún está abierto o si ya existe un lote previo para la misma sección y bimestre.
   - **Discrepancias Documentación vs. Código:** Ninguna. Implementación completa y verificada en `SDD-2026-030`.

---

### Ruta 49: `/intranet/secretaria/portal`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/secretaria/portal`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Gestión del Portal de Difusión Institucional — Comunicados y Noticias (`PortalDifusionPanel`) · Módulo M13 (Portal Web Institucional Público) · **Squad 5 — Secretaría y Portal Web**.
   - **Propósito funcional general:** Redactar y publicar comunicados de cartelera institucional (`GENERAL`, `ACADEMICO`, `ADMINISTRATIVO`, `EVENTO`, `URGENTE`) y artículos de noticias con flujo editorial (`BORRADOR`, `EN_REVISION`, `APROBADA`, `PUBLICADA`), generación automática de `slug` SEO, validación de texto alternativo (`alt`) en imágenes de portada y publicación en el portal público (`/` y `/noticias`).
   - **Documentos fuente consultados:** [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) (`RF-69`, `RF-70`, `RF-84`, `RF-85`), [`frontend/app/(intranet)/intranet/secretaria/portal/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/secretaria/portal/page.tsx), [`frontend/modules/squads/squad_5_secretaria/components/PortalDifusionPanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_5_secretaria/components/PortalDifusionPanel.tsx), [`backend/src/routes/portal.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/portal.routes.ts).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-84 / CU-POR-04:** Publicación y listado de comunicados de cartelera (`GET` y `POST /api/v1/portal/announcements`) | Registro/Creación / Lectura/Consulta | **`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`, `COORDINADOR_ACADEMICO`:** En la pestaña `Comunicados`, completan el formulario `Nuevo comunicado` (`Título 3–200 car.`, `Contenido 10–5000 car.`, `Categoría`, switch `Publicar ahora`, `Adjunto URL`) y visualizan la tabla `Comunicados registrados` (últimos 100 con estado `Publicado` / `No publicado` y fecha).<br>**`PORTERIA`:** **Sin acceso** (`403`). | **Restringido/Sin acceso a la consola editorial (`403` en `IntranetShell`):** Leen los comunicados publicados en el portal público (`/comunicados`) y en los KPIs del Hub. | **Restringido/Sin acceso a la consola editorial (`403`):** Leen los comunicados publicados en `/comunicados` y reciben avisos en su bandeja. | **Restringido/Sin acceso a la consola editorial (`403`):** Leen los comunicados en `/comunicados`. |
| **RF-84, RF-85 / CU-POR-04, CU-POR-05:** Redacción y publicación de noticias con flujo editorial (`GET` y `POST /api/v1/portal/news`) | Registro/Creación / Configuración | **`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`, `COORDINADOR_ACADEMICO`:** En la pestaña `Noticias`, registran `Título`, `Slug URL (/^[a-z0-9-]{3,220}$/)`, `Resumen (10–300 car.)`, `Cuerpo`, `Portada URL`, `Texto alternativo obligatorio`, `Categoría`, `Estado editorial (BORRADOR / EN_REVISION / APROBADA / PUBLICADA)` y `Etiquetas`. Visualizan la tabla `Noticias registradas` con estado editorial y estado de difusión en Facebook (`facebookEstado`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). | **Restringido/Sin acceso** (`403`). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance (Scope):** `allowedRoles: ['SUPERADMIN', 'DIRECTIVO', 'SECRETARIA', 'COORDINADOR_ACADEMICO']` idéntico en `navigation.config.ts`, `PORTAL_PUBLISH_ROLES` y `portal.routes.ts`.
   - **Dependencias de estado o tiempo:** El editor convierte texto plano en párrafos HTML escapados (`plainTextToHtml`) para prevenir inyección XSS antes de enviarlo al backend (que adicionalmente sanitiza `cuerpoHtml`). Toda imagen de portada exige texto alternativo (`portadaAlt >= 3` caracteres) por accesibilidad WCAG.
   - **Discrepancias Documentación vs. Código:**
     1. El backend expone `GET` y `POST` para `/portal/announcements` y `/portal/news`, pero aún no expone endpoints `PATCH /portal/news/:id` ni `DELETE` para editar una noticia existente en estado `BORRADOR`/`EN_REVISION` y promoverla a `PUBLICADA` sin crear un registro nuevo.
     2. Para **`RF-85` (Sindicación automática con Facebook Graph API)**, la columna `facebook_estado` se persiste y se muestra en la tabla, pero no existe un worker que invoque la Graph API de Meta (integración externa fuera de alcance base).

---

### Ruta 50: `/intranet/libretas`

1. **Identificación de la Ruta/Pantalla:**
   - **Ruta exacta:** `/intranet/libretas`
   - **Nombre de la Pantalla / Módulo / Squad responsable:** Redirección permanente a `/intranet/secretaria/libretas` · Módulo M11 · **Squad 5 — Secretaría y Portal Web**.
   - **Propósito funcional general:** Redirigir enlaces legacy de descarga de libretas hacia la ruta canónica `/intranet/secretaria/libretas` mediante HTTP 308 (`permanentRedirect('/intranet/secretaria/libretas')`).
   - **Documentos fuente consultados:** [`frontend/app/(intranet)/intranet/libretas/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28intranet%29/intranet/libretas/page.tsx).

2. **Matriz Comparativa de las 4 Visiones:**

| Requerimiento / Funcionalidad (RF / CU) | Tipo de Función / Operación | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RF-59, RF-60:** Redirección canónica hacia Libretas Oficiales | Lectura/Consulta (Redirección 308) | Redirige a `/intranet/secretaria/libretas` (`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`, `COORDINADOR_ACADEMICO`). | Redirige a `/intranet/secretaria/libretas` (`TUTOR_AULA` accede; resto recibe `403`). | Redirige a `/intranet/secretaria/libretas` (`APODERADO` accede). | Redirige a `/intranet/secretaria/libretas` (`ESTUDIANTE` accede). |

3. **Reglas de Negocio, Permisos y Brechas Detectadas:**
   - **Restricciones de alcance / Dependencias / Discrepancias:** Hereda íntegramente las reglas y observaciones de la Ruta 43 (`/intranet/secretaria/libretas`).

---

### Anexo de Rutas Públicas de Servicio Vinculadas a Flujos de Intranet

Aunque pertenecen al grupo público `(portal)` y no requieren sesión JWT, las siguientes **4 rutas públicas transaccionales** consumen o alimentan directamente datos de las rutas internas auditadas:

| Ruta Pública Vinculada | Propósito y Conexión con la Intranet | Endpoint Backend | Acceso por Visión |
| :--- | :--- | :--- | :--- |
| `/verificar` y `/verificar/[token]` | **Verificador Público de Documentos Oficiales (`RF-60` / `CU-REP-02`):** Valida sin autenticación el código o QR de libretas, actas y certificados emitidos en las Rutas 43, 44 y 47, mostrando estado (`VIGENTE`/`REVOCADO`), huella SHA-256 y titular con DNI enmascarado. | `GET /api/v1/public/verify/:token` | Público para las 4 visiones y entidades externas (UGEL, SUNEDU, empleadores). |
| `/verificar/credencial/[codigo]` | **Verificador Público de Credenciales y Carnés QR (`RF-26` / `SDD-2026-033`):** Valida el código impreso (`GPA-EST-XXXX`, `GPA-ADM-XXXX`, `GPA-PRA-XXXX`) de los carnés emitidos en la Ruta 24 (`/intranet/asistencia/carnes`). | `GET /api/v1/public/verify-credential/:codigo` | Público para las 4 visiones y control de portería. |
| `/tramites/consulta` | **Mesa de Partes Virtual y Seguimiento Público de Trámites (`RF-86`, `RF-87`):** Permite a padres de familia, alumnos y ciudadanos registrar expedientes (que ingresan a la Ruta 46 `/intranet/secretaria/mesa-partes`) y consultar su estado con `N.° de Expediente` + `DNI`. | `POST /api/v1/public/mesa-partes` y `GET /api/v1/public/mesa-partes/track` | Público (usado principalmente por **Visión 3: Padre de Familia** y **Visión 4: Alumno**). |

---

## 3. Hallazgos de Auditoría y Brechas de Permisos

### 3.1 Rutas con Desalineación o Sin Definición Clara de Permisos entre las 4 Visiones

| ID Hallazgo | Ruta(s) Afectada(s) | Roles / Visiones Afectados | Descripción Técnica de la Brecha (Frontend vs. Backend / BD) |
| :--- | :--- | :--- | :--- |
| **H-01** | `/intranet/analitica`<br>`/intranet/analitica/mapas-calor`<br>`/intranet/analitica/desercion`<br>`/intranet/analitica/impacto-ssu`<br>`/intranet/secretaria/cuadro-merito`<br>`/intranet/secretaria/libretas`<br>`/intranet/secretaria/certificados` | **Visión 1:** `SECRETARIA`<br>**Visión 2:** `TUTOR_AULA`, `AUXILIAR`, `PRACTICANTE`<br>**Visión 3:** `APODERADO`<br>**Visión 4:** `ESTUDIANTE` | **Desalineación entre `allowedRoles` del Sidebar y el permiso `reports:read` en BD:** tras el endurecimiento de `SDD-2026-027`, todos los endpoints de `backend/src/routes/analytics.routes.ts` (incluyendo `GET /analytics/merit-ranking`, que también es consumido por Squad 5 en Libretas, Cuadro de Mérito y el selector de alumnos de Certificados) exigen `requirePermission('reports:read')`. Sin embargo, en `database/init/01_esquema_consolidado.sql`, `reports:read` solo está asignado a `SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`, `DOCENTE` y `DOCENTE_CONTRATADO`. En consecuencia, cuando `SECRETARIA`, `TUTOR_AULA` (sin rol `DOCENTE`), `AUXILIAR`, `PRACTICANTE`, `APODERADO` o `ESTUDIANTE` entran a estas rutas habilitadas en su Sidebar, el backend responde **`403 INSUFFICIENT_PERMISSIONS`**. |
| **H-02** | `/intranet/asistencia/carnes` | **Visión 2:** `TUTOR_AULA`<br>**Visión 3:** `APODERADO`<br>**Visión 4:** `ESTUDIANTE` | **Ruta visible en Sidebar pero bloqueada en `credentials.routes.ts`:** `navigation.config.ts` autoriza a `TUTOR_AULA`, `APODERADO` y `ESTUDIANTE` a entrar a `/intranet/asistencia/carnes` para consultar su carné QR. No obstante, `GET /api/v1/credentials` exige `requireRoles(['SUPERADMIN', 'DIRECTIVO', 'SECRETARIA', 'AUXILIAR'])`, devolviendo **`403 ACCESS_DENIED`** a tutores, padres y alumnos. |
| **H-03** | `/kiosco` | **Visión 1:** `SECRETARIA`<br>**Visión 2:** `DOCENTE` | **Cruce de roles entre Sidebar y API de Portería:** `navigation.config.ts` permite `/kiosco` a `['SUPERADMIN', 'DIRECTIVO', 'PORTERIA', 'AUXILIAR', 'SECRETARIA']`, pero `POST /api/v1/attendance/scan` y `POST /api/v1/attendance/sync-batch` autorizan a `['SUPERADMIN', 'DIRECTIVO', 'PORTERIA', 'AUXILIAR', 'DOCENTE']`. `SECRETARIA` puede abrir `/kiosco` pero recibe `403` al escanear un QR; `DOCENTE` tiene permiso en el API pero no ve el enlace en navegación. |
| **H-04** | `/intranet/asistencia/justificaciones` | **Visión 1:** `COORDINADOR_ACADEMICO`<br>**Visión 3:** `APODERADO` | **Falta de separación entre Solicitud Familiar (`RF-77`) y Resolución Docente/Auxiliar (`RF-22`):** `navigation.config.ts` permite entrar a `APODERADO` y `COORDINADOR_ACADEMICO`, pero el único endpoint de mutación (`PATCH /api/v1/attendance/:id/justify`) exige `requireRoles(['SUPERADMIN', 'DIRECTIVO', 'AUXILIAR', 'TUTOR_AULA', 'SECRETARIA'])`. El `APODERADO` ve la bandeja general y al intentar justificar recibe `403`. |
| **H-05** | `/intranet/mis-calificaciones` | **Visión 1:** Todos<br>**Visión 2:** Todos<br>**Visión 4:** `ESTUDIANTE` | **Ítem familiar visible para los 12 roles y falta de endpoint para `ESTUDIANTE`:** 1) En `navigation.config.ts`, `/intranet/mis-calificaciones` tiene los 12 roles en `allowedRoles`; cuando entra un rol administrativo o docente, `MisCalificacionesPortalView` muestra la tarjeta de bloqueo `"Vista Exclusiva de Familia"`. 2) Para `ESTUDIANTE`, `loadPortalStudents` marca `supported: false` porque no existe `GET /api/v1/academics/enrollments/me` que resuelva la matrícula propia del alumno autenticado. |
| **H-06** | `/intranet/asistencia`<br>`/intranet/secretaria`<br>`/intranet/secretaria/libretas`<br>`/intranet/secretaria/certificados`<br>`/intranet/citas` | **Visión 2:** `DOCENTE`, `TUTOR_AULA`<br>**Visión 3:** `APODERADO`<br>**Visión 4:** `ESTUDIANTE` | **Ausencia de filtrado Row-Level Security por vínculo familiar o asignación docente en endpoints `GET` generales:** `GET /academics/enrollments`, `GET /academics/sections`, `GET /attendance/records`, `GET /attendance/internships`, `GET /curriculum/activities`, `GET /documents` y `GET /documents/requests/list` solo verifican `authenticateJwt` y `tenant_id`. Por ello, un `APODERADO` o `ESTUDIANTE` en `/intranet/secretaria` o `/intranet/asistencia` recibe registros de todos los alumnos del plantel, y un `DOCENTE` ve todas las secciones/cursos en lugar de solo los asignados. |
| **H-07** | Todas las rutas `/intranet/*` | Usuarios Multirrol (`RF-04`) | **Diferencia de semántica entre `activeRole` (Frontend) y Unión de Roles (Backend):** El frontend (`IntranetShell.tsx` y `navigation.config.ts`) filtra las rutas y botones estrictamente según el `activeRole` seleccionado en sesión (`unsch_active_role`), mientras que el backend (`requireRoles` y `requirePermission` en `rbac.middleware.ts`) evalúa la unión de todos los roles activos del usuario en el JWT (`req.user.roles` y `req.user.permissions`). Además, en `getAuthorizedNavItemsForRole`, la validación secundaria por `requiredPermissions` solo se evalúa cuando `normalizedRole === 'SUPERADMIN'`, ignorando cambios dinámicos hechos en `/intranet/administracion/roles` (`RF-73`) para los otros 11 roles en el cliente. |

---

### 3.2 Requerimientos Documentados Pendientes de Reflejarse Completamente en Rutas o Endpoints

Con base en el contraste entre [`requisitos_funcionales.md`](../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md), [`estado-real-rf-2026-11-22.md`](../02-ingenieria-requisitos/trazabilidad/estado-real-rf-2026-11-22.md) y el código actual de las rutas:

1. **`RF-43` (Rectificación extraordinaria de notas con aprobación directiva en `/intranet/calificaciones/rectificaciones`):** La ruta existe y renderiza `RectificacionesPanel.tsx`, pero muestra un aviso explícito de servicio no disponible porque faltan la tabla de solicitudes de rectificación y los endpoints `POST /api/v1/grades/rectifications` y `PATCH /api/v1/grades/rectifications/:id/decide`.
2. **`RF-80` (Control de estado de entrega de tareas por estudiante en `/intranet/calificaciones/actividades`):** `ActividadesPlazosPanel.tsx` permite programar actividades (`RF-79`) y ver plazos de cierre (`RF-81`), pero muestra un aviso informativo indicando que el registro de estados de entrega por alumno (`ENTREGADO`, `TARDE`, `NO_ENTREGADO`) aún no tiene tabla ni endpoint en backend.
3. **`RF-63` (Emisión oficial de Reportes Consolidados de Asistencia con sello SHA-256 en `/intranet/secretaria/actas`):** En `EmisionOficialPanel.tsx`, la opción `REPORTE_ASISTENCIA` muestra una alerta de bloqueo porque el enum PostgreSQL `tipo_documento_oficial_enum` aún no incluye el valor `REPORTE_ASISTENCIA`.
4. **`RF-77` (Flujo de solicitud de justificación por el apoderado en plazo de 48 h en `/intranet/asistencia/justificaciones`):** Falta desacoplar la *solicitud del padre* (`POST /api/v1/attendance/:id/request-justification` con validación de `≤ 48 h` y vínculo en `estudiante_apoderados`) de la *aprobación del auxiliar/tutor* (`PATCH /api/v1/attendance/:id/justify`).
5. **`RF-44` / `RF-82` para Visión 4 (`ESTUDIANTE` en `/intranet/mis-calificaciones`):** El filtrado `publicada = true` ya funciona en `GET /api/v1/grades/sheet` para cuentas de familia, pero falta el endpoint `GET /api/v1/academics/enrollments/me` para que una cuenta con rol `ESTUDIANTE` resuelva su propio `estudiante_id` / `matricula_id` y visualice su boleta igual que el `APODERADO`.
6. **`RF-07` y `RF-47` (Asignación docente por área/sección y Mapa de Calor desagregado por área curricular):** En `/intranet/administracion/anio-escolar` solo se asigna el tutor de sección (`grados_secciones.tutor_id`), y en `/intranet/analitica/mapas-calor` la vista materializada `vm_rendimiento_seccion` agrupa el promedio general por sección sin separar columnas por cada área curricular.

---

### 3.3 Estado de Resolución de Brechas (`H-01` a `H-07`) — Actualizado `2026-11-27` (`SDD-2026-051`)

Todas las brechas de control de acceso y navegación detectadas en la auditoría inicial quedaron **RESUELTAS Y VERIFICADAS** en BD PostgreSQL/D1, Backend (Express + Worker) y Frontend Next.js:

1. **Alineación de `rol_permisos_core` y `navigation.config.ts` (`H-01` — RESUELTA):**
   - Migración aditiva [`20261127000100_s1_s2_rbac_y_ficha_apoderado.sql`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/database/migrations/20261127000100_s1_s2_rbac_y_ficha_apoderado.sql) + paridad D1 en [`provision-institution.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/worker/db/privileged/provision-institution.ts): se otorgó `reports:read` y `attendance:read` a `SECRETARIA` y `TUTOR_AULA`, `attendance:read` a `DOCENTE`/`DOCENTE_CONTRATADO`, y permisos explícitos a `AUXILIAR`, `PRACTICANTE` y `PORTERIA`.
   - En [`navigation.config.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/intranet/config/navigation.config.ts) se retiró `APODERADO` de `/intranet/analitica` y se bloqueó `/intranet/analitica/estudiante/*/360` en [`IntranetShell.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/intranet/components/IntranetShell.tsx).
2. **Lectura propia en `/api/v1/credentials` y `/api/v1/academics/enrollments/me` (`H-02`, `H-05` — RESUELTAS):**
   - [`credentials.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/credentials.routes.ts) y [`worker/routes/credentials.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/worker/routes/credentials.ts) permiten lectura acotada en `GET /credentials` para `ESTUDIANTE` (solo propio), `APODERADO` (solo hijos vinculados) y `TUTOR_AULA` (su sección), mientras [`CarnesQrPanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_2_asistencia/components/CarnesQrPanel.tsx) oculta acciones de emisión/foto/lote a esos perfiles.
   - Se implementó `GET /api/v1/academics/enrollments/me` y se propagó `personaId` en `UserPayload` ([`auth.service.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/services/auth.service.ts), [`calificaciones.service.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_3_calificaciones/services/calificaciones.service.ts), [`hub-kpis.service.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/intranet/services/hub-kpis.service.ts)).
3. **Alineación Kiosco, Justificaciones 48h y RLS Aplicativo (`H-03`, `H-04`, `H-06` — RESUELTAS):**
   - `POST /attendance/scan` y `/sync-batch` incluyen a `SECRETARIA` ([`attendance.routes.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/backend/src/routes/attendance.routes.ts)).
   - Se implementó `POST /api/v1/attendance/:id/request-justification` (`RF-77`) para `APODERADO` (plazo 48 h, estado pendiente de validación) conectado en [`AsistenciaAulaPanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_2_asistencia/components/AsistenciaAulaPanel.tsx).
   - Se inyectó RLS aplicativo por `personaId` (`ESTUDIANTE`) y `apoderados_estudiantes` (`APODERADO`) en `GET /academics/enrollments`, `GET /attendance/records`, `GET /attendance/qr/:studentId`, `GET/POST/PATCH /analytics/appointments` y `GET/POST /documents`.
4. **Propagación de `X-Active-Role` y evaluación dinámica de `requiredPermissions` (`H-07` — RESUELTA):**
   - [`SessionProvider.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_1_core/SessionProvider.tsx) envía `X-Active-Role` en cada solicitud autenticada; `authenticateJwt` en Express y Worker restringe `roles` y `permissions` al rol activo usando `rolePermissions`.
   - `getAuthorizedNavItemsForRole` en `navigation.config.ts` exige `roleAllowed && hasPermission` para los 12 roles oficiales.
   - En `/activar-apoderado` ([`SelfServiceView.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_1_core/components/SelfServiceView.tsx)), el campo manual `Código Modular` fue reemplazado por un selector táctil de 3 niveles educativos (`Inicial`, `Primaria`, `Secundaria`).


---

### 3.4 Integración Operativa Cursos – Horarios – Plana Docente – Media Storage (`SDD-2026-057` / Ref. `SDD-2026-053` — `2026-11-27`)

Se incorporan las siguientes rutas y capacidades conectadas de punta a punta (PostgreSQL 16 + D1 + Express + Worker + Next.js 16):

| Ruta / Recurso | Visión 1: Administración | Visión 2: Profesor | Visión 3: Padre de Familia | Visión 4: Alumno |
| :--- | :--- | :--- | :--- | :--- |
| `/intranet/administracion/cursos` (`CurriculumCoursesMatrixPanel`) | **Acceso Total** (`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`, `SECRETARIA` con `school:manage`) — CRUD de Cursos CNEB, Competencias y Matriz N:M `Profesor ↔ Salones ↔ Cursos` con conteo semanal de horas. | **Sin Acceso** (403 en shell; sus asignaciones alimentan automáticamente Planilla Modo Excel). | **Sin Acceso** | **Sin Acceso** |
| `/intranet/horarios` (`HorariosEscolaresPanel`) | **Acceso Total** — Constructor Lunes–Viernes × Bloques, semilla de bloques estándar, validación `409 SCHEDULE_CONFLICT` y botón **Publicar Horarios en Web**. | **Solo Lectura** (*Mi Horario Semanal* consolidado con descarga CSV e impresión). | **Solo Lectura** (horario semanal del salón de su(s) hijo(s) vinculado(s) con consentimiento Ley 29733). | **Solo Lectura** (horario semanal de su salón matriculado). |
| `/intranet/docentes/jornada` (`JornadaDocentePanel`) | **Acceso Total** (`GET/POST/PATCH /attendance/teacher-shifts`) + pestaña/resumen **Planilla Horaria y Conteo de Horas Pedagógicas** con exportación CSV/Excel (sin cálculo salarial). | **Lectura / Marcación Propia** (`DOCENTE`, `DOCENTE_CONTRATADO`, `TUTOR_AULA`). | **Sin Acceso** | **Sin Acceso** |
| `/institucional/horarios` (`HorariosPublicView`) | **Público** (solo horarios con `publicado = true`, sin DNI ni datos sensibles). | **Público** | **Público** | **Público** |
| `/institucional/plana-docente` (`PlanaDocenteView`) | **Público** (solo docentes con `visible_en_portal = true`, especialidad, grado académico, cursos y tutoría; sin DNI). | **Público** | **Público** | **Público** |
| `POST /api/v1/media/upload` + `GET /api/v1/public/media/:tenantId/:categoria/:fileName` | **Acceso Total** (`avatars`, `teachers`, `news`, `credentials`, máx. 3 MB, JPG/PNG/WebP por firma binaria). | **Avatars propios** (`avatars`). | **Avatars propios** (`avatars`). | **Avatars propios** (`avatars`). |
