# Plan Técnico de Implementación — `SDD-2026-051`

## 1. Estrategia Técnica

- **Base de Datos (ADR-003 / ADR-004):**
  - Migración aditiva `20261127000100_s1_s2_rbac_y_ficha_apoderado.sql` que amplía `fn_seed_permisos_plantel` idempotente (`ON CONFLICT DO NOTHING`) y crea `fn_registrar_ficha_apoderado` (`SECURITY DEFINER`, ejecutada por `sms_app`) para mantener intacto `REVOKE INSERT ON fichas_apoderados_verificados FROM sms_app`.
- **Backend Dual (Express + Cloudflare Worker):**
  - Propagar `personaId` y `rolePermissions` en `UserPayload` y evaluar `X-Active-Role` en `authenticateJwt` para acotar `req.user.roles` y `req.user.permissions` al rol activo.
  - Implementar RLS aplicativo en `academics`, `attendance`, `credentials`, `grades`, `analytics` y `documents` para `ESTUDIANTE` (`personaId`) y `APODERADO` (`apoderados_estudiantes` activos y confirmados), manteniendo paridad simétrica entre Express (`backend/src/routes/*.routes.ts`) y Worker (`backend/src/worker/routes/*.ts`).
- **Frontend (Feature-First, `shadcn/ui`, `primereact-guardian`):**
  - Enviar `X-Active-Role` desde `SessionProvider.tsx`, corregir `getAuthorizedNavItemsForRole` en `navigation.config.ts` (`roleAllowed && hasPermission`), y ejecutar el loop de corrección UI Squad 1 → Squad 5 ocultando controles de escritura a roles de solo lectura e implementando el selector táctil de Nivel Educativo en `SelfServiceView.tsx`.

## 2. Dependencias e Impacto Cruzado

- **Depende de:** `20261023190000_s1_rbac_y_cola.sql`, `20261103000200_s5_fuente_ficha_apoderados.sql`, `SessionProvider.tsx`, `navigation.config.ts`.
- **Impacta a:** los 5 squads funcionales, Worker Hono/D1, pruebas de paridad y auditoría de permisos.

## 3. Riesgos y Mitigación

| Riesgo | Probabilidad / Impacto | Mitigación |
|---|---|---|
| Desincronización Express vs Worker D1 | Media / Alta | Aplicar cada cambio de auth, RLS y rutas en ambos runtimes y correr `worker-parity-suite.test.mjs` |
| Ruptura de tests de migración RLS (`sms_app`) | Baja / Alta | Usar `SECURITY DEFINER` propiedad del rol de migración y verificar con `migraciones.test.mjs` |
| Pérdida de cambios previos en `KioscoPorteriaView.tsx` | Baja / Media | Preservar íntegramente el diff visual previo del usuario |

## 4. Plan de Pruebas Previsto

- `node --test database/tests/migraciones.test.mjs`
- `node --test database/tests/worker-parity-suite.test.mjs`
- `node --test database/tests/pg-to-d1.test.mjs`
- `node packages/contracts/scripts/check-inventory.mjs`
- `cd backend && npm run build && npm run worker:check && npm test`
- `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend`
- `cd frontend && npm run lint && npm run build`

## 5. Estrategia de Reversión en Git

- **Commit base antes del cambio:** `3170092c`
- **Reversión no destructiva:** `git restore --source 3170092c -- <ruta_archivo>` para archivos modificados o `git revert <commit_hash>` si se confirma en commit. Para la migración SQL, crear migración compensatoria en caso de requerir rollback en BD aplicada.
