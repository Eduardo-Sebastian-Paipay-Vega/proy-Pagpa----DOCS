# Auditoría Funcional en Loop (50 Rutas / 4 Visiones) — `2026-11-27`

**Sistema:** Intranet Escolar — Planteles de Aplicación "Guamán Poma de Ayala" (UNSCH)  
**Expediente SDD:** [`SDD-2026-051`](../../09-control-versiones-sdd/MODULOS/transversal_plataforma/SDD-2026-051/SPEC.md) *(Ref. auditoría solicitada `SDD-2026-034`)*  
**Línea base:** [`docs/MATRIZ_VISIONES_POR_RUTA.md`](../../07-ui-ux-y-portal/matriz-visiones-por-ruta.md)  

---

## 1. Diagnóstico Fase 0 — Evidencia Exacta de los 4 Flujos Críticos

### 1.1 Creación de Cuentas, Roles y Gestión Dinámica de Vistas (`RF-04`, `RF-05`, `RF-06`, `RF-73`)
- **Hallazgo inicial:**
  1. `getAuthorizedNavItemsForRole` en `frontend/modules/intranet/config/navigation.config.ts:779-783` evaluaba `roleAllowed || (normalizedRole === 'SUPERADMIN' && hasPermission)`, ignorando permisos revocados en `/intranet/administracion/roles` para los 11 roles restantes (`H-07`).
  2. `SessionProvider.tsx` no enviaba la cabecera `X-Active-Role`, por lo que Express/Worker evaluaban la unión de todos los roles del usuario multirrol.
  3. `RolesRbacPanel.tsx` permitía manipular switches sin validar `roles:manage` / `users:assign-roles` (provocando `403` a `DIRECTIVO`), y `UsersDirectoryPanel.tsx` mostraba `Alta de Personal`, `Editar`, `Invitar` y `Ver DNI` a roles con solo `users:read` (`SECRETARIA`, `COORDINADOR_ACADEMICO`).
- **Corrección aplicada:**
  - Backend Express (`auth.service.ts`, `auth.middleware.ts`, `app.ts`) y Worker (`worker/db/auth-repo.ts`, `worker/auth/middleware.ts`, `worker/index.ts`): retornan `personaId` y `rolePermissions`, permiten `X-Active-Role` en CORS y acotan `req.user.roles` y `req.user.permissions` al rol activo.
  - Frontend (`SessionProvider.tsx`, `auth.types.ts`, `navigation.config.ts`, `IntranetShell.tsx`, `RolesRbacPanel.tsx`, `UsersDirectoryPanel.tsx`): propagan `X-Active-Role`, exigen `roleAllowed && hasPermission` en el menú lateral y ocultan controles de mutación sin permiso efectivo.

### 1.2 Activación de Personal (`/activar-cuenta`), Vínculo Familiar (`/activar-apoderado`) y Selector de Nivel Educativo (`RF-05`, `RF-67`, `RF-75`)
- **Hallazgo inicial:**
  1. `SelfServiceView.tsx` (`purpose="guardian"`) pedía teclear manualmente el `Código Modular` MINEDU (`0425892`).
  2. `fichas_apoderados_verificados` tiene `REVOKE INSERT, UPDATE, DELETE FROM sms_app`, por lo que Secretaría necesitaba una vía controlada `SECURITY DEFINER` desde Matrícula para acreditar la ficha antes de crear el vínculo en `/guardians/links`.
  3. `GET /api/v1/guardians/links` no devolvía `apoderado_ultimos4` ni sección del estudiante.
- **Corrección aplicada:**
  - En `frontend/modules/squads/squad_1_core/constants/institucion.ts` y `SelfServiceView.tsx`: se reemplazó el input manual de `Código Modular` por un selector táctil accesible (`role="radiogroup"`) con 3 botones: **Inicial**, **Primaria** y **Secundaria**, resolviendo automáticamente `codigoModular` (`0425892` o `?codigo=` de URL si viene informado).
  - En `database/migrations/20261127000100_s1_s2_rbac_y_ficha_apoderado.sql`, `academics.routes.ts` y `worker/routes/academics.ts`: se creó `fn_registrar_ficha_apoderado` (`SECURITY DEFINER`) y el endpoint `POST /api/v1/academics/enrollments/:id/guardian-ficha`.
  - Se enriqueció `GET /api/v1/guardians/links` y `GET /api/v1/guardians/students` con DNI enmascarado y grado/sección.

### 1.3 Aislamiento por Persona y Vínculo Familiar (Row-Level Security Aplicativo)
- **Hallazgo inicial:** `ESTUDIANTE` fallaba al consultar su boleta (`/intranet/mis-calificaciones`) y su carné (`/intranet`) porque `hub-kpis.service.ts` y `calificaciones.service.ts` usaban `usuarios.id` en lugar de `personas.id`. Además, `GET /academics/enrollments`, `GET /attendance/records`, `GET /credentials`, `GET /analytics/appointments` y `GET /documents` no filtraban por vínculo/persona en Express.
- **Corrección aplicada:**
  - Se expuso `personaId` en `UserPayload` y `GET /api/v1/academics/enrollments/me` (Express + Worker).
  - Se aplicó filtrado RLS aplicativo estricto en Express y Worker para `ESTUDIANTE` (`persona_id`) y `APODERADO` (`apoderados_estudiantes` activos con consentimiento Ley N.° 29733 vigente).

### 1.4 Resolución de Brechas `H-01` a `H-07`
- Migración `20261127000100` + `provision-institution.ts` completaron `rol_permisos_core` para `SECRETARIA`, `DOCENTE`, `DOCENTE_CONTRATADO`, `TUTOR_AULA`, `AUXILIAR`, `PRACTICANTE` y `PORTERIA`.
- `grades.routes.ts` alineado para `TUTOR_AULA` (`/batch`) y `DOCENTE_CONTRATADO` (`/publish`, `/conclusions`).
- `attendance.routes.ts` alineado para `SECRETARIA` (`/scan`, `/sync-batch`) y `APODERADO` (`POST /:id/request-justification` en plazo de 48 h).

---

## 2. Tabla de Verificación en Loop de las 50 Rutas

| N° | Squad | Ruta | Estado Inicial | Acción Ejecutada | Estado Final Verificado |
|---:|---|---|---|---|---|
| 01 | S1 | `/login` | Operativa | Sin cambios necesarios; compatible con `personaId` y `rolePermissions` | **Verificada** |
| 02 | S1 | `/recuperar-clave` | Operativa | Verificada consistencia en `SelfServiceView.tsx` | **Verificada** |
| 03 | S1 | `/restablecer-clave` | Operativa | Verificada consistencia en `SelfServiceView.tsx` | **Verificada** |
| 04 | S1 | `/activar-cuenta` | Operativa | Verificada activación de personal con token de un uso | **Verificada** |
| 05 | S1 | `/activar-apoderado` | Input manual `Código Modular` | Selector táctil `Inicial` / `Primaria` / `Secundaria` (`UNSCH_EDUCATIONAL_LEVELS`) | **Verificada** |
| 06 | S1 | `/intranet` | `ESTUDIANTE` usaba `user.id` en QR/asistencia | Actualizado `hub-kpis.service.ts` para usar `user.personaId` | **Verificada** |
| 07 | S1 | `/intranet/administracion` | Pestañas visibles sin permiso | Pestañas y enlaces filtrados por permisos efectivos en `CoreModuleView.tsx` | **Verificada** |
| 08 | S1 | `/intranet/administracion/usuarios` | Botones de escritura visibles a roles `read` | Botones `Alta`, `Editar`, `Invitar`, `Baja`, `Importar`, `Ver DNI` acotados por permiso | **Verificada** |
| 09 | S1 | `/intranet/administracion/roles` | Switches activos para `DIRECTIVO` (daba `403`) | Modo Solo Lectura cuando falta `roles:manage` / `users:assign-roles` + `X-Active-Role` | **Verificada** |
| 10 | S1 | `/intranet/administracion/apoderados` | Faltaba DNI/sección y ficha desde matrícula | Enriquecido `GET /guardians/links` + endpoint `POST /academics/enrollments/:id/guardian-ficha` | **Verificada** |
| 11 | S1 | `/intranet/administracion/anio-escolar` | Operativa con guard `school:manage` | Verificado modo lectura para `SECRETARIA` y escritura para `DIRECTIVO`/`COORDINADOR` | **Verificada** |
| 12 | S1 | `/intranet/configuracion/anio-escolar` | Alias `permanentRedirect` | Redirección verificada hacia Ruta 11 | **Verificada** |
| 13 | S1 | `/intranet/administracion/escalas` | Operativa con guard `school:manage` | Verificado modo lectura para `SECRETARIA` | **Verificada** |
| 14 | S1 | `/intranet/configuracion/escalas` | Alias `permanentRedirect` | Redirección verificada hacia Ruta 13 | **Verificada** |
| 15 | S1 | `/intranet/notificaciones` | `hasPermission` sin `activeRole` | Actualizado a `hasPermission(user, 'notifications:send', activeRole)` | **Verificada** |
| 16 | S1 | `/intranet/auditoria` | `hasPermission` sin `activeRole` | Actualizado a `hasPermission(user, 'audit:read'/'audit:export', activeRole)` | **Verificada** |
| 17 | S1 | `/intranet/perfil` | Sin resumen de hijos o matrícula | Añadido bloque de hijos vinculados (`APODERADO`) y matrícula activa (`ESTUDIANTE`) | **Verificada** |
| 18 | S1 | `/intranet/mi-perfil` | Alias `permanentRedirect` | Redirección verificada hacia Ruta 17 | **Verificada** |
| 19 | S2 | `/intranet/asistencia` | Mostraba Kiosco/Aula a roles sin acceso | Filtradas `QUICK_ACCESS_CARDS` y botón Kiosco por `effectiveRole` | **Verificada** |
| 20 | S2 | `/intranet/matricula` | Botones de alta/SIAGIE/estado visibles a docentes | Ocultados controles de escritura fuera de `SUPERADMIN`/`DIRECTIVO`/`SECRETARIA` | **Verificada** |
| 21 | S2 | `/intranet/matricula/nominas` | Igual que Ruta 20 | Reutiliza `MatriculaPadronPanel` con guard de escritura | **Verificada** |
| 22 | S2 | `/intranet/asistencia/aula` | Guardado visible a roles de solo consulta | Ocultos botones de guardado masivo para roles sin permiso de registro | **Verificada** |
| 23 | S2 | `/intranet/asistencia/justificaciones` | Sin flujo de solicitud para `APODERADO` (`H-04`) | Añadido `POST /attendance/:id/request-justification` (48 h) y vista dedicada para `APODERADO` | **Verificada** |
| 24 | S2 | `/intranet/asistencia/carnes` | `403` para `ESTUDIANTE`/`APODERADO`/`TUTOR_AULA` (`H-02`) | Lectura acotada en `GET /credentials` + ocultamiento de emisión/foto/lote en `CarnesQrPanel` | **Verificada** |
| 25 | S2 | `/intranet/practicantes/fichas` | Operativa | Verificado alcance de validación para tutoría/coordinación | **Verificada** |
| 26 | S2 | `/intranet/practicantes/horas` | Operativa | Verificada lectura/registro de horas SSU | **Verificada** |
| 27 | S2 | `/intranet/docentes/jornada` | Operativa | Verificada tabla `asistencias_docentes` y check-in/out | **Verificada** |
| 28 | S2 | `/kiosco` | `SECRETARIA` excluida en backend (`H-03`) | Añadida `SECRETARIA` a `/scan` y `/sync-batch` preservando cambios previos en `KioscoPorteriaView.tsx` | **Verificada** |
| 29 | S3 | `/intranet/calificaciones` | Mostraba todas las tarjetas a cualquier rol | Filtradas `SQUAD3_ROUTES` por `effectiveRole` (`CalificacionesModuleView.tsx`) | **Verificada** |
| 30 | S3 | `/intranet/calificaciones/planilla` | `TUTOR_AULA` excluido en `PATCH /batch` | Añadido `TUTOR_AULA` en Express y Worker `PATCH /grades/batch` | **Verificada** |
| 31 | S3 | `/intranet/calificaciones/conclusiones` | `DOCENTE_CONTRATADO` excluido en `PUT /conclusions` | Añadido `DOCENTE_CONTRATADO` en Express y Worker `PUT /grades/conclusions` | **Verificada** |
| 32 | S3 | `/intranet/calificaciones/actividades` | Operativa | Verificados permisos docentes y consulta familiar | **Verificada** |
| 33 | S3 | `/intranet/calificaciones/rectificaciones` | Operativa | Verificado guard `canApprove` (`DIRECTIVO`/`SUPERADMIN`) y `canRequest` | **Verificada** |
| 34 | S3 | `/intranet/mis-calificaciones` | `ESTUDIANTE` sin `matricula_id`; visible en menú a staff (`H-05`) | Añadido `/academics/enrollments/me`, `personaId`, y restringido menú a `ESTUDIANTE`/`APODERADO` | **Verificada** |
| 35 | S4 | `/intranet/analitica` | `APODERADO` en `allowedRoles` y `SECRETARIA`/`TUTOR_AULA` sin `reports:read` (`H-01`) | Retirado `APODERADO`, otorgado `reports:read` en BD/D1 | **Verificada** |
| 36 | S4 | `/intranet/analitica/mapas-calor` | `403` para `SECRETARIA`/`TUTOR_AULA` | Resuelto con `reports:read` en migración `20261127000100` | **Verificada** |
| 37 | S4 | `/intranet/analitica/tablero-directivo` | `403` para `SECRETARIA`/`TUTOR_AULA` | Resuelto con `reports:read` en migración `20261127000100` | **Verificada** |
| 38 | S4 | `/intranet/analitica/desercion` | `403` para `SECRETARIA`/`TUTOR_AULA` | Resuelto con `reports:read` en migración `20261127000100` | **Verificada** |
| 39 | S4 | `/intranet/analitica/impacto-ssu` | Operativa | Guard de edición exclusivo `SUPERADMIN`/`DIRECTIVO` | **Verificada** |
| 40 | S4 | `/intranet/analitica/estudiante/[id]/360` | Sin guard en `IntranetShell` para familias | Bloqueo explícito en `IntranetShell.tsx` para `APODERADO`/`ESTUDIANTE`/auxiliares | **Verificada** |
| 41 | S4 | `/intranet/citas` | `APODERADO` veía pestaña SSU y fallaba `loadStudentOptions` | Ocultada pestaña SSU sin `reports:read`, `loadStudentOptions` vía `/guardians/students` y RLS en `/appointments` | **Verificada** |
| 42 | S5 | `/intranet/secretaria` | `APODERADO`/`ESTUDIANTE` veían tarjetas y KPIs administrativos | Filtradas tarjetas por rol y omitido `listExpedientes` fuera de Secretaría/Dirección | **Verificada** |
| 43 | S5 | `/intranet/secretaria/libretas` | Familias excluidas en `navigation.config.ts` y `EmisionOficialPanel` | Incluidos en navegación, RLS en `GET /documents`, y vista directa `Repositorio emitido` sin botones de emisión | **Verificada** |
| 44 | S5 | `/intranet/secretaria/actas` | Operativa | Verificada vista por rol y permisos de emisión | **Verificada** |
| 45 | S5 | `/intranet/secretaria/cuadro-merito` | `403` para `SECRETARIA`/`TUTOR_AULA` | Resuelto con `reports:read` | **Verificada** |
| 46 | S5 | `/intranet/secretaria/mesa-partes` | Operativa | Verificado acceso exclusivo de oficina | **Verificada** |
| 47 | S5 | `/intranet/secretaria/certificados` | Botones de resolución visibles y nómina por ranking | Selector adaptado (`guardians/students`, `enrollments/me`) y botones `Aprobar`/`Observar`/`Rechazar` ocultos sin rol de oficina | **Verificada** |
| 48 | S5 | `/intranet/secretaria/siagie` | Operativa | Verificado acceso exclusivo de Secretaría/Dirección/Coordinación | **Verificada** |
| 49 | S5 | `/intranet/secretaria/portal` | Operativa | Verificado flujo editorial CMS | **Verificada** |
| 50 | S5 | `/intranet/libretas` | Alias `permanentRedirect` | Redirección verificada hacia Ruta 43 | **Verificada** |

---

## 3. Checklist E2E Ejecutable (4 Visiones)

1. **Visión 1 — Administración (`SUPERADMIN` / `DIRECTIVO` / `SECRETARIA`):**
   - Iniciar sesión en `/login` y verificar en `/intranet/administracion/roles` que solo `SUPERADMIN` edita la matriz RBAC (`DIRECTIVO` ve modo Solo Lectura sin `403`).
   - Revocar un permiso de un rol, iniciar sesión con ese rol y comprobar que la opción desaparece del Sidebar y el endpoint responde `403`.
   - En `/intranet/matricula`, registrar o seleccionar una matrícula y acreditar la ficha del apoderado (`POST /academics/enrollments/:id/guardian-ficha`), luego crear el vínculo en `/intranet/administracion/apoderados` y enviar invitación.
2. **Visión 2 — Profesor (`DOCENTE` / `DOCENTE_CONTRATADO` / `TUTOR_AULA`):**
   - Conmutar de rol en el Topbar (si es multirrol) y verificar en Network que todas las peticiones envían `X-Active-Role`.
   - Registrar asistencia en `/intranet/asistencia/aula`, notas en `/intranet/calificaciones/planilla` y conclusiones en `/intranet/calificaciones/conclusiones` sin errores `403`.
3. **Visión 3 — Padre de Familia (`APODERADO`):**
   - Abrir `/activar-apoderado`, seleccionar el nivel educativo con el selector táctil (**Inicial**, **Primaria** o **Secundaria**), aceptar el consentimiento Ley N.° 29733 y activar la cuenta.
   - Iniciar sesión y comprobar que `/intranet/perfil`, `/intranet/mis-calificaciones`, `/intranet/citas`, `/intranet/asistencia/justificaciones`, `/intranet/asistencia/carnes` y `/intranet/secretaria/libretas` muestran **únicamente a sus hijos vinculados**.
   - Solicitar una justificación (<48 h) en `/intranet/asistencia/justificaciones` y confirmar que queda pendiente hasta aprobación del auxiliar/tutor.
4. **Visión 4 — Alumno (`ESTUDIANTE`):**
   - Iniciar sesión como `ESTUDIANTE` y verificar que `/intranet` (KPIs), `/intranet/perfil`, `/intranet/mis-calificaciones`, `/intranet/asistencia/carnes` y `/intranet/secretaria/libretas` resuelven su `personaId` / matrícula propia sin `403` ni exposición de compañeros.

---

## 4. Evidencia de Pruebas y Compilación

- `node packages/contracts/scripts/check-inventory.mjs`: **PASS** (`49 paths y 61 operaciones preservados`).
- `node --test database/tests/migraciones.test.mjs database/tests/worker-parity-suite.test.mjs database/tests/d1-tenant-isolation.test.mjs`: **PASS (48/48)**.
- `node --test database/tests/pg-to-d1.test.mjs`: **PASS (10/10)**.
- `backend npm run build && npm run worker:check && npm test`: **PASS (23/23)**, 0 errores TypeScript en Express y Worker.
- `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend`: **PASS** (`0 error(es), 0 aviso(s)`).
- `frontend npm run lint`: **PASS** (`0 errors`, 1 warning preexistente en `kiosco-staff.service.ts`).
- `frontend npm run build`: **PASS** (compilación TypeScript y 77/77 páginas Next.js generadas sin errores).
