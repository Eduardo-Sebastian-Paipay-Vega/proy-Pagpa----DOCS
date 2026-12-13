# Registro de Implementación — `SDD-2026-051`

**Referencia Git:** Rama `dev` · Commit base previo: `3170092c` · Fecha: `2026-11-27`.

## 1. Archivos Creados / Modificados

| Capa | Archivo | Cambio aplicado |
|---|---|---|
| Base de Datos | `database/migrations/20261127000100_s1_s2_rbac_y_ficha_apoderado.sql` | Completa `rol_permisos_core`, actualiza `fn_seed_permisos_plantel()` y crea `fn_registrar_ficha_apoderado` (`SECURITY DEFINER`) |
| Backend Express | `backend/src/app.ts`, `services/auth.service.ts`, `middlewares/auth.middleware.ts` | `personaId`, `rolePermissions`, CORS + `X-Active-Role` |
| Backend Express | `backend/src/routes/{academics,analytics,attendance,credentials,documents,grades,guardians}.routes.ts` | `GET /enrollments/me`, `POST /enrollments/:id/guardian-ficha`, RLS `ESTUDIANTE`/`APODERADO`, `POST /attendance/:id/request-justification`, alineación de roles |
| Backend Worker | `backend/src/worker/{index.ts,auth/*,db/auth-repo.ts,db/privileged/provision-institution.ts}` | Paridad completa D1/Hono de `personaId`, `rolePermissions`, `X-Active-Role` y permisos semilla |
| Backend Worker | `backend/src/worker/routes/{academics,analytics,attendance,credentials,grades,guardians}.ts` | Paridad completa de endpoints, RLS y roles |
| Frontend Core | `frontend/modules/shared/api/client.ts`, `frontend/modules/squads/squad_1_core/{SessionProvider.tsx,types/auth.types.ts}` | `personaId`, `rolePermissions`, `X-Active-Role`, `getEffectivePermissions` |
| Frontend Shell | `frontend/modules/intranet/{config/navigation.config.ts,components/IntranetShell.tsx,services/hub-kpis.service.ts}` | `H-01`..`H-07` en menú lateral, guard Ficha 360°, `personaId` en KPIs |
| Frontend Squads 1–5 | `SelfServiceView.tsx`, `institucion.ts`, `CoreModuleView.tsx`, `UsersDirectoryPanel.tsx`, `RolesRbacPanel.tsx`, `GuardiansManagementPanel.tsx`, `admin-users.service.ts`, `NotificationsCenterPanel.tsx`, `AuditChainPanel.tsx`, `MyProfilePanel.tsx`, `AsistenciaModuleView.tsx`, `CarnesQrPanel.tsx`, `MatriculaPadronPanel.tsx`, `AsistenciaAulaPanel.tsx`, `matricula-aula.service.ts`, `CalificacionesModuleView.tsx`, `calificaciones.service.ts`, `MisCalificacionesPortalView.tsx`, `analitica.service.ts`, `ImpactoSsuCitasPanel.tsx`, `SecretariaModuleView.tsx`, `EmisionOficialPanel.tsx`, `TramitesSiagiePanel.tsx` | Selector táctil `Inicial`/`Primaria`/`Secundaria` en `/activar-apoderado`, acreditación de ficha desde matrícula, modo solo lectura por permiso, flujo justificación 48 h y aislamiento familiar/estudiantil |
| Documentación | `docs/MATRIZ_VISIONES_POR_RUTA.md`, `docs/AUDITORIA_FUNCIONAL_LOOP_2026-11-27.md` | Cierre de brechas `H-01`..`H-07`, tabla 50 rutas y checklist E2E |

## 2. Decisiones Clave
- Se conservó `REVOKE INSERT, UPDATE, DELETE ON fichas_apoderados_verificados FROM sms_app` canalizando la acreditación desde matrícula mediante `fn_registrar_ficha_apoderado` (`SECURITY DEFINER`).
- Se preservaron intactas las modificaciones previas del usuario en `.claude/launch.json` y `KioscoPorteriaView.tsx`.
