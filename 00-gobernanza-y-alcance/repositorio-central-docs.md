# Repositorio Central de Documentación — Ecosistema PAGPA

> **Repositorio oficial de documentación estandarizada:** [`https://github.com/Eduardo-Sebastian-Paipay-Vega/proy-Pagpa----DOCS`](https://github.com/Eduardo-Sebastian-Paipay-Vega/proy-Pagpa----DOCS)  
> **Clon local vinculado:** `pagpa-docs-repo/` (ignorado en `.gitignore` del repositorio principal para no duplicar activos multimedia ni interferir con builds de Vercel/Cloudflare).

---

## 1. Ecosistema de Repositorios Relacionados

| Repositorio | Rol en el ecosistema PAGPA | Rama principal | URL |
|---|---|---|---|
| **Documentación Maestra (`proy-Pagpa----DOCS`)** | Fuente centralizada, estandarizada y navegable de toda la documentación (Fases 1–3, 89 RF, 89 CU, 20 RNF, ADRs, SDDs, OpenAPI, Sprints, `SDD_VERSIONES` y evidencias visuales) | `main` / `dev` | [`Eduardo-Sebastian-Paipay-Vega/proy-Pagpa----DOCS`](https://github.com/Eduardo-Sebastian-Paipay-Vega/proy-Pagpa----DOCS) |
| **Plataforma Web, Backend & BD (`school-management-system`)** | Código fuente del sistema web (Next.js 15 + React 19), APIs (Express/TypeScript + Cloudflare Workers), base de datos (PostgreSQL 16 + D1) y contratos | `dev` / `main` | [`Eduardo-Sebastian-Paipay-Vega/school-management-system`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system) |
| **Aplicación Móvil (`APP---school-management-system---pagpa`)** | Cliente móvil Android Kotlin/Compose offline-first para control de portería, asistencias y sincronización | `main` | [`Eduardo-Sebastian-Paipay-Vega/APP---school-management-system---pagpa`](https://github.com/Eduardo-Sebastian-Paipay-Vega/APP---school-management-system---pagpa) |

---

## 2. Correspondencia Estandarizada de Carpetas

| Origen en `school-management-system` / `app - PAGPA` | Dominio estandarizado en `proy-Pagpa----DOCS` |
|---|---|
| `README.md`, `AGENTS.md`, `PLAN.md`, `D - Base 1 - 01092026/plan_trabajo.md`, `limites_y_alcance_proyecto.md`, `.agents/rules/*`, plantilla SDD | `00-gobernanza-y-alcance/` |
| `D - Base 1 - 01092026/Fase 1/**` | `01-fase1-antecedentes-y-c4/` |
| `D - Base 1 - 01092026/Fase 2/{README.md, Requisitos Funcionales/, Requisitos No Funcionales/, Casos de uso/}`, `docs/requirements/**` | `02-ingenieria-requisitos/` |
| `D - Base 1 - 01092026/Fase 2/{stack_tecnologico_proyecto.md, Arquitectura/}`, `docs/architecture/**`, `docs/arquitectura/`, `docs/F0_*`, `docs/F1A_*`, `docs/seguridad/**` | `03-arquitectura-y-diseno/` |
| `modelo_datos_canonico.md`, `database/README.md`, `docs/bd/**`, `database/d1/REPORTE_CONVERSION.md` | `04-base-de-datos/` |
| `CONTRATO_WEB_A_MOVIL.md`, `AUDITORIA_ARQUITECTURA_WEB_MOBILE_OFFLINE.md`, `packages/contracts/openapi/**`, `../app - PAGPA/{README.md, PLAN_IMPLEMENTACION_MOVIL.md, docs/}` | `05-contratos-e-integracion-movil/` |
| `docs/cloudflare/**`, `docs/deployment/**`, `docs/saas/**`, `docs/optimizacion/**`, `docs/seo/**`, `tests/seo/README.md` | `06-cloud-despliegue-y-operaciones/` |
| `frontend/{README.md, GEMINI.md}`, `docs/diseno/`, `docs/design-tokens.json`, `docs/MATRIZ_VISIONES_POR_RUTA.md`, `docs/planeación/**`, auditoría visual | `07-ui-ux-y-portal/` |
| `docs/core/**`, `docs/project-health/**`, `docs/AUDITORIA_*.md`, `tests/auditoria/README.md`, informes 16 criterios | `08-ejecucion-sprints-y-auditorias/` |
| `SDD_VERSIONES/**` | `09-control-versiones-sdd/` |
| `docs/screenshots/**`, `docs/Archivos_PAGPA/**` | `10-activos-multimedia-y-evidencias/` |

---

## 3. Sincronización, Autopilot y Validación

Para regenerar la capa documental viva con **Developer Autopilot** (`rutas`, `bd`, `tokens`, `busqueda`, `pantallas`, `backend`, `seguridad`, `qa`, `infra`, `playbook`) y sincronizarla automáticamente desde `school-management-system` (y el repositorio móvil hermano `../app - PAGPA`) hacia el clon vinculado `pagpa-docs-repo/`:

```bash
# Solo sincronizar documentación existente:
py scripts/sync-docs-repo.py

# Regenerar capa documental Autopilot + sincronizar hacia pagpa-docs-repo:
py scripts/sync-docs-repo.py --autopilot

# Validar 0 enlaces rotos, 0 file:/// y 0 secretos:
py pagpa-docs-repo/scripts/validate_links.py
```

### Artefactos Autopilot Conectados

| Skill Autopilot | Artefactos en `school-management-system` | Destino en `proy-Pagpa----DOCS` |
|---|---|---|
| `/routes-architect` | `docs/arquitectura/{routes-map.json, CATALOGO_RUTAS.md, contexto-proyecto.md}` | `03-arquitectura-y-diseno/arquitectura-aplicada/` |
| `/db-guardian` | `docs/bd/{db-schema.json, DICCIONARIO_BD.md, HISTORIAL_CAMBIOS_BD.md}` | `04-base-de-datos/` |
| `/design-tokens-source` | `docs/diseno/{design-tokens.json, DESIGN_TOKENS.md, design-tokens.generated.css, TOKENS_DISENO.md}` | `07-ui-ux-y-portal/diseno-y-tokens/` |
| `/screen-spec-architect` | `docs/frontend/{screens-spec.json, 00_INDICE_PANTALLAS.md, modulos/*.md}` | `07-ui-ux-y-portal/especificacion-pantallas-sdd/` |
| `/busqueda` | `docs/seo/{SEO_REPORT.md, robots.generated.txt, sitemap.generated.xml, ...}` | `06-cloud-despliegue-y-operaciones/optimizacion-y-seo/` |
| `/infra-as-is-to-be` | `docs/infraestructura/{INFRA_AS_IS.md, INFRA_TO_BE.md, INFRA_GAP_ROADMAP.md, infra-baseline.json}` | `06-cloud-despliegue-y-operaciones/infraestructura-as-is-to-be/` |
| `/backend-architect`, `/appsec-engineering`, `/engineering-qa` | `docs/backend/*`, `docs/seguridad/APPSEC_BASELINE.md`, `docs/qa/*` | `03-arquitectura-y-diseno/`, `08-ejecucion-sprints-y-auditorias/` |
| `/repo-playbook` | `PROJECT_PLAYBOOK.md`, `toolkit.config.json`, `docs/engineering/*` | `00-gobernanza-y-alcance/`, `03-arquitectura-y-diseno/engineering-playbook/` |

Luego, dentro de `pagpa-docs-repo/`, revisar `git status` y publicar en `main` / `dev` hacia `https://github.com/Eduardo-Sebastian-Paipay-Vega/proy-Pagpa----DOCS.git`.
