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

## 3. Sincronización y Validación

Para sincronizar cualquier actualización documental desde `school-management-system` (y el repositorio móvil hermano `../app - PAGPA`) hacia el clon vinculado `pagpa-docs-repo/`:

```bash
py scripts/sync-docs-repo.py
py pagpa-docs-repo/scripts/validate_links.py
```

Luego, dentro de `pagpa-docs-repo/`, revisar `git status` y publicar en `main` / `dev` hacia `https://github.com/Eduardo-Sebastian-Paipay-Vega/proy-Pagpa----DOCS.git`.
