# Especificación del Cambio — `SDD-2026-036`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-036` |
| **Versión objetivo / asociada** | `Sin liberar / v0.2.0` (`MINOR`: cambio de plataforma sin cambio de contrato funcional) |
| **Módulo real** | `transversal_plataforma` (frontend, backend, base de datos, almacenamiento) |
| **Squad / Responsable** | Líder de proyecto (Squad 2) / Agente Claude Code (`/cl-flare #subida`) |
| **RF / RNF / CU vinculados** | Transversal a `RF-01`…`RF-89`; críticos: `RF-01`, `RF-03`, `RF-26`, `RF-27`, `RF-38`, `RF-59`, `RF-60`, `RF-71` |
| **Rama Git de trabajo** | `cloudflare` (creada desde `sebas`, base `6ee191ee`) |
| **Fecha de creación** | `2026-11-23` |
| **Estado** | `En ejecución` |
| **Registro urgente posterior** | `No` |

---

## 2. Problema o Necesidad

El sistema depende de cinco proveedores (Vercel, PostgreSQL en Supabase, Redis, Supabase Storage y SMTP). El líder decidió consolidar **toda** la plataforma en Cloudflare (D1, R2, KV, Workers, Durable Objects) con el dominio institucional `pagpa.org`. La evaluación y el diseño están en `docs/cloudflare/` (`00`…`05` y `PLAN_MAESTRO_IMPLEMENTACION.md`), aprobados el 2026-11-23.

---

## 3. Objetivo y Alcance

- **Objetivo:** ejecutar las Etapas 1–6 del Plan Maestro en la rama `cloudflare`, con despliegue en **staging** bajo `pagpa.org`, sin afectar el sistema actual.
- **Dentro del alcance:** aprovisionamiento (D1, KV, R2, Queues), `wrangler.jsonc`, esquema D1 y migraciones, Worker `sms-api` (Hono) con Durable Objects, port de routers, frontend en Workers (vinext), seguridad de zona.
- **Fuera del alcance:** corte de producción y migración de datos reales (Etapa 7, requiere autorización separada del líder); retirar Vercel/Supabase; cambios funcionales de RF.

---

## 4. Archivos Reales Afectados

| Capa | Ruta | Tipo |
|---|---|---|
| Configuración | `.gitignore` | Modificar (`.dev.vars*`) |
| Backend | `backend/wrangler.jsonc`, `backend/src/worker.ts`, `backend/src/db/**`, `backend/src/do/**`, `backend/package.json` | Crear / Modificar |
| Base de Datos | `database/d1/migrations/{core,audit}/*.sql`, `database/d1/scripts/*` | Crear (las migraciones PostgreSQL no se editan) |
| Frontend | `frontend/wrangler.jsonc`, `frontend/public/_headers`, configuración vinext | Crear / Modificar |
| Documentación | `docs/cloudflare/*`, `docs/bd/*` | Actualizar |

---

## 5. Criterios de Aceptación

1. **CA-01:** Recursos D1/KV/R2/Queues creados en la cuenta de `pagpa.org` y referenciados en `wrangler.jsonc` sin secretos en `vars`.
2. **CA-02:** Migraciones D1 aplican sin errores en local y remoto.
3. **CA-03:** `sms-api` responde `GET /api/v1/health` en staging con D1 y KV conectados.
4. **CA-04:** Suite de aislamiento multi-tenant en verde antes de exponer endpoints con datos.
5. **CA-05:** `autopilot cf verificar --strict` sin errores; `npm run lint` y `npm run build` en `backend/` y `frontend/` sin errores.
