# Plan Técnico de Implementación — `SDD-2026-036`

## 1. Estrategia Técnica

El plan detallado (7 etapas, compuertas y reversión) es [`docs/cloudflare/PLAN_MAESTRO_IMPLEMENTACION.md`](../../../../06-cloud-despliegue-y-operaciones/cloudflare/plan-maestro-implementacion.md); la arquitectura y los bindings, [`docs/cloudflare/00_arquitectura_integrada.md`](../../../../06-cloud-despliegue-y-operaciones/cloudflare/00-arquitectura-integrada.md). Este expediente registra su ejecución.

- **Convivencia:** el backend Express y las migraciones PostgreSQL siguen compilando y funcionando; el Worker se agrega con su propio punto de entrada (`backend/src/worker.ts`) y su propio `tsconfig` hasta completar el port.
- **Staging:** `staging.pagpa.org` (web) y su API por Service Binding. La zona `pagpa.org` no tenía registros DNS al iniciar (verificado 2026-11-23), por lo que no se afecta ningún servicio existente.
- **Datos:** solo datos sintéticos o de semilla hasta la Etapa 7.

## 2. Dependencias e Impacto Cruzado

- **Depende de:** cuenta Cloudflare autenticada (`cf auth whoami`), zona `pagpa.org` activa.
- **Impacta a:** los 5 squads (todas sus rutas pasan a `sms-api`), CI, despliegue y documentación de BD.

## 3. Riesgos y Mitigación

Ver `00_arquitectura_integrada.md` §5. Riesgos adicionales de ejecución:

| Riesgo | Prob./Impacto | Mitigación |
|---|---|---|
| Cuenta en plan Workers Free (CPU 10 ms/request, D1 500 MB) | Desconocida / Alta | Confirmar plan antes del primer despliegue con carga real; no fijar `limits.cpu_ms` si el plan es Free. |
| SSL de la zona en `full`, no `full (strict)` | Confirmada / Media | Cambiar en la Etapa 5 (no hay origen, el cambio no rompe nada). |

## 4. Plan de Pruebas Previsto

`wrangler d1 migrations apply --local/--remote`, `tsc` del Worker, `npm run lint`/`build` de backend y frontend, `curl` a `/api/v1/health` de staging, suite de aislamiento, `autopilot cf verificar --strict`.

## 5. Estrategia de Reversión

Rama `cloudflare` aislada; recursos Cloudflare nuevos y sin datos reales (se pueden eliminar); D1 Time Travel; `wrangler rollback`. `dev`/`main` y el sistema actual no se modifican.
