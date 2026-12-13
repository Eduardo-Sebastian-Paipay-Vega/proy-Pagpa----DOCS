# Contexto Vivo de Arquitectura — Sistema PAGPA (`school-management-system`)

**Última actualización:** 2026-12-13 · **Rama base:** `dev` · **Estado:** Documentación viva sincronizada con Developer Autopilot y publicada en [`proy-Pagpa----DOCS`](https://github.com/Eduardo-Sebastian-Paipay-Vega/proy-Pagpa----DOCS)  
**Fuentes de verdad relacionadas:** [`AGENTS.md`](../../00-gobernanza-y-alcance/directivas-agentes-y-squads.md) · [`PROJECT_PLAYBOOK.md`](../../00-gobernanza-y-alcance/project-playbook.md) · [`docs/REPOSITORIO_CENTRAL_DOCS.md`](../../00-gobernanza-y-alcance/repositorio-central-docs.md) · [`CONTRATO_WEB_A_MOVIL.md`](../../05-contratos-e-integracion-movil/contrato-web-a-movil.md)

---

## 1. Topología Real del Sistema (`CONFIRMADO`)

El sistema opera con una arquitectura desacoplada **Clean Architecture + Feature-First** en tres repositorios coordinados:
1. **`school-management-system`** (Web, APIs, Base de Datos y Contratos).
2. **`APP---school-management-system---pagpa`** (App Móvil Android Kotlin/Jetpack Compose offline-first).
3. **`proy-Pagpa----DOCS`** (Repositorio maestro estandarizado de documentación).

### 1.1 Runtime Dual de Backend
- **Backend Express (`backend/src/`):** Servidor Node.js/TypeScript con capas `routes/`, `controllers/`, `services/`, `middlewares/` (`authenticateJwt`, `requireRoles`, `requirePermission`) y `config/`.
- **Backend Cloudflare Workers (`backend/src/worker/`):** Worker `sms-api` aislado sin exposición pública directa (`workers_dev: false`, `preview_urls: false`), consumido por `sms-web` mediante Service Binding `API`, integrando Durable Objects (`AuthGuard`, `NotificationHub`), Queues (`sms-mail`, `sms-jobs`), R2 (`PRIVATE_BUCKET`, `PUBLIC_BUCKET`, `BACKUP_BUCKET`), KV (`CACHE`) y Workflows (`LibretasWorkflow`, `SiagieExportWorkflow`, `BackupWorkflow`).
- **Microservicio M8 (`backend/squad_3_calificaciones/`):** Servicio independiente ESM (`node:http`, `jose`, `pg`, `ws`) para la planilla de calificaciones Modo Excel y motor CNEB.

### 1.2 Capa de Datos Dual (PostgreSQL 16 + Cloudflare D1)
- **PostgreSQL 16 (`database/migrations/`):** Esquema multi-tenant con `tenant_id`, Row Level Security (RLS), triggers inmutables SHA-256 en auditoría y pruebas sobre PGlite.
- **Cloudflare D1 (`database/d1/migrations/`):** Bases separadas `core` (`sms-core`) y `audit` (`sms-audit`), con **83 tablas**, **263 relaciones FK** y **9 enums** inventariados en [`docs/bd/DICCIONARIO_BD.md`](../../04-base-de-datos/diccionario-bd.md) (`DB-0003`).

---

## 2. Módulos e Integraciones Recientes (`CONFIRMADO`)

- **Puente Turnstile Móvil (PR #18):** Ruta pública [`frontend/app/movil/turnstile/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/movil/turnstile/page.tsx) y componente [`MobileTurnstileBridge.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/shared/security/MobileTurnstileBridge.tsx) para validación Turnstile desde la app Android.
- **Horarios Escolares, Plana Docente, Matriz Curricular y Media Storage (WIP en `dev`):**
  - Frontend: `/institucional/*`, `/intranet/horarios`, `/intranet/administracion/cursos`, `HorariosEscolaresPanel.tsx`, `CurriculumCoursesMatrixPanel.tsx`, `ImageUploadDropzone`.
  - Backend: `/api/v1/schedules` (`schedules.routes.ts` / `worker/routes/schedules.ts`) y `/api/v1/media` (`media.routes.ts` / `worker/routes/media.ts`, `media-storage.service.ts`).
  - Migración: `database/migrations/20261127000300_horarios_plana_docente_storage.sql`.
- **Contrato Web ↔ Móvil:** Especificado en [`CONTRATO_WEB_A_MOVIL.md`](../../05-contratos-e-integracion-movil/contrato-web-a-movil.md) con paridad RBAC, flujos de portería, Turnstile y contratos pendientes marcados explícitamente.

---

## 3. Resumen Ejecutivo de Auditorías Autopilot (Corte 2026-12-13)

| Skill Autopilot | Artefactos Generados / Actualizados | Resultado Observado |
|---|---|---|
| `/routes-architect` (`autopilot rutas`) | `docs/arquitectura/routes-map.json`, `CATALOGO_RUTAS.md` | **82** rutas FE, **6** boundaries, **152** endpoints REST, **1** WS (`0` errores, `95` avisos por rutas internas sin RF/RBAC mapeado en metadata; 1 ambigüedad OpenAPI `PATCH /api/v1/users/me` vs `:id`) |
| `/db-guardian` (`autopilot bd`) | `docs/bd/db-schema.json`, `DICCIONARIO_BD.md`, `HISTORIAL_CAMBIOS_BD.md` (`DB-0003`) | **83** tablas, **263** FKs, **9** enums (`13` alertas históricas de `DROP`/`TRUNCATE` en migraciones base ya aplicadas, `164` avisos de índices/RLS) |
| `/design-tokens-source` (`autopilot tokens`) | `docs/diseno/design-tokens.json`, `DESIGN_TOKENS.md`, `design-tokens.generated.css` | **0** errores, contraste WCAG AA verificado (`17.85:1`, `7.58:1`, `6.7:1`), `818` avisos por hex en componentes y duplicados en `.agents`/`.claude` |
| `/busqueda` (`autopilot busqueda`) | `docs/seo/SEO_REPORT.md`, `robots.generated.txt`, `sitemap.generated.xml`, JSON-LD | **89/100**, **0** errores bloqueantes, **0** avisos |
| `/screen-spec-architect` (`autopilot pantallas`) | `docs/frontend/screens-spec.json`, `00_INDICE_PANTALLAS.md`, 27 módulos en `docs/frontend/modulos/` | **85** pantallas sembradas (**100 %** cobertura de rutas), `0` errores bloqueantes, `94` avisos |
| `/backend-architect` (`autopilot backend`) | `docs/backend/BACKEND_ARCHITECTURE.md`, `boundaries.json` | Contrato base inicializado y auditado |
| `/appsec-engineering` (`autopilot seguridad`) | `docs/seguridad/APPSEC_BASELINE.md` | Baseline AppSec generado y auditado |
| `/engineering-qa` (`autopilot qa`) | `docs/qa/QA_STRATEGY.md`, `qa-report.template.md` | Estrategia QA inicializada y auditada |
| `/infra-as-is-to-be` (`autopilot infra`) | `docs/infraestructura/{INFRA_AS_IS.md, INFRA_TO_BE.md, INFRA_GAP_ROADMAP.md, infra-baseline.json}` | **2011** archivos escaneados, `4` brechas detectadas |
| `/cl-flare` (`autopilot cf`) | `docs/cloudflare/*` (7/7 artefactos) | **0** errores bloqueantes, `1` aviso (rama `dev` vs recomendada `cloudflare`) |
| `/repo-playbook` (`autopilot playbook`) | `PROJECT_PLAYBOOK.md`, `docs/engineering/{baseline.json, adr/ADR-001.md}` | **0** errores bloqueantes, `1` aviso; `AGENTS.md` preservado intacto |

---

## 4. Flujo de Sincronización con `proy-Pagpa----DOCS`

Para regenerar la capa documental de Autopilot y sincronizarla con el repositorio central de documentación:

```bash
py scripts/sync-docs-repo.py --autopilot
py pagpa-docs-repo/scripts/validate_links.py
```
