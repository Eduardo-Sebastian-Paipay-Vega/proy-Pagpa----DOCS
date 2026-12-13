# Especificación del Cambio — `SDD-2026-051`

> Ref. auditoría funcional solicitada (`SDD-2026-034`). El ID correlativo `SDD-2026-051` continúa la secuencia acumulativa de `SDD_VERSIONES/CHANGELOG.md` sin sobrescribir expedientes previos.

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-051` |
| **Versión objetivo / asociada** | `v1.11.0-audit` (`MINOR`) |
| **Módulo real** | `transversal_plataforma` (Squads 1–5) |
| **Squad / Responsable** | Transversal / Coordinador de Auditoría Funcional en Loop |
| **RF / RNF / CU vinculados** | `RF-04`, `RF-05`, `RF-06`, `RF-15`, `RF-22`, `RF-26`, `RF-39`, `RF-57`, `RF-59`, `RF-61`, `RF-67`, `RF-73`, `RF-75`, `RF-77` |
| **Rama Git de trabajo** | `dev` |
| **Fecha de creación** | `2026-11-27` |
| **Estado** | `Verificado` |
| **Registro urgente posterior** | `No` |

---

## 2. Problema o Necesidad (Por qué se modifica)

La auditoría integral de las 50 rutas internas frente a las 4 visiones de usuario (`Administración`, `Profesor`, `Padre de Familia`, `Alumno`) documentada en `docs/MATRIZ_VISIONES_POR_RUTA.md` identificó brechas concretas (`H-01` a `H-07`) y fallos de extremo a extremo:
1. **Matriz RBAC dinámica ignorada (`H-07`):** `getAuthorizedNavItemsForRole` en `navigation.config.ts` evaluaba `roleAllowed || (SUPERADMIN && hasPermission)`, ignorando permisos revocados para los 11 roles restantes; además, `SessionProvider.tsx` no propagaba `X-Active-Role` al backend.
2. **Desajuste `usuarios.id` vs `personas.id`:** Para `ESTUDIANTE`, `hub-kpis.service.ts` y `calificaciones.service.ts` enviaban/comparaban `user.id` en lugar de `persona_id`, impidiendo cargar su boleta y carné QR.
3. **Flujo `/activar-apoderado` y vínculo familiar:** El padre de familia debía digitar manualmente el `Código Modular` MINEDU en lugar de elegir el nivel educativo (`Inicial`, `Primaria`, `Secundaria`); además faltaba un canal seguro en Matrícula para registrar `fichas_apoderados_verificados` (`SECURITY DEFINER`).
4. **Row-Level Security aplicativo y paridad 4 Visiones:** `APODERADO` y `ESTUDIANTE` necesitaban filtrado estricto en `/academics/enrollments`, `/attendance/records`, `/credentials`, `/analytics/appointments` y `/documents`, junto con la solicitud de justificación por apoderado (`RF-77`, `H-04`) y la alineación de permisos (`H-01`..`H-06`) en `rol_permisos_core`, Express y Worker.

---

## 3. Objetivo y Alcance (Qué cambiará)

- **Objetivo:** Verificar y corregir de extremo a extremo (BD PostgreSQL/D1 → Backend Express/Worker → Frontend Next.js) las 50 rutas internas para garantizar cumplimiento estricto de las 4 visiones de usuario sin falsos `403`/`404`/`500` ni fugas de datos entre familias o estudiantes.
- **Dentro del alcance:**
  - Migración SQL aditiva para completar `rol_permisos_core` y agregar `fn_registrar_ficha_apoderado` (`SECURITY DEFINER`), con paridad D1 en `provision-institution.ts`.
  - Propagación de `personaId`, `rolePermissions` y `X-Active-Role` en Express, Worker y `SessionProvider`.
  - Selector táctil de 3 niveles (`Inicial`, `Primaria`, `Secundaria`) en `SelfServiceView.tsx` (`purpose="guardian"`).
  - RLS aplicativo, guards UI y permisos alineados en Squads 1–5.
  - Actualización de `docs/MATRIZ_VISIONES_POR_RUTA.md` y creación de `docs/AUDITORIA_FUNCIONAL_LOOP_2026-11-27.md`.
- **Fuera del alcance:**
  - Cambios al protocolo de Kiosco Offline más allá de preservar intactos los ajustes previos del usuario en `KioscoPorteriaView.tsx`.
  - Modificación de migraciones SQL ya aplicadas.

---

## 4. Archivos Reales Afectados

| Capa | Ruta real del archivo | Tipo de cambio |
|---|---|---|
| Base de Datos | `database/migrations/20261127000100_s1_s2_rbac_y_ficha_apoderado.sql` | Crear |
| Backend Express | `backend/src/app.ts`, `middlewares/auth.middleware.ts`, `services/auth.service.ts`, `routes/{academics,analytics,attendance,credentials,documents,grades,guardians}.routes.ts` | Modificar |
| Backend Worker | `backend/src/worker/index.ts`, `auth/{middleware,types}.ts`, `db/auth-repo.ts`, `db/privileged/provision-institution.ts`, `routes/{academics,analytics,attendance,credentials,documents,grades,guardians}.ts` | Modificar |
| Frontend | `frontend/modules/intranet/{config/navigation.config.ts,components/IntranetShell.tsx,services/hub-kpis.service.ts}`, `frontend/modules/squads/squad_{1..5}_*/**` | Modificar |
| Documentación | `docs/MATRIZ_VISIONES_POR_RUTA.md`, `docs/AUDITORIA_FUNCIONAL_LOOP_2026-11-27.md` | Actualizar / Crear |

---

## 5. Requisitos y Criterios de Aceptación

1. **CA-01:** Cambios en `/intranet/administracion/roles` y cambio de rol en Topbar (`X-Active-Role`) afectan dinámicamente Sidebar y endpoints.
2. **CA-02:** `/activar-apoderado` usa selector táctil `Inicial` / `Primaria` / `Secundaria` y el ciclo completo de vínculo + activación funciona sin errores.
3. **CA-03:** `APODERADO` solo ve hijos vinculados y `ESTUDIANTE` solo sus propios registros (`personaId`) en boleta, carné, asistencia, citas y documentos.
4. **CA-04:** `migraciones.test.mjs`, `worker-parity-suite.test.mjs`, `backend npm test && npm run build && npm run worker:check`, `audit_primereact.py` y `frontend npm run lint && npm run build` pasan con código 0.
