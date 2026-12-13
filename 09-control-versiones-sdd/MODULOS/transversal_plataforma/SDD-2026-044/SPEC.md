# Especificación del Cambio — `SDD-2026-044`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-044` |
| **Versión objetivo / asociada** | Sin liberar (`PATCH`: rendimiento y QA sin cambio funcional) |
| **Módulo real** | `transversal_plataforma` (layout raíz, CI, `tests/seo/`, `docs/`) |
| **Squad / Responsable** | Transversal / Agente (Claude Code) por encargo del equipo |
| **RF / RNF / CU vinculados** | RF-71 (portal web); RNF de rendimiento y calidad continua |
| **Rama Git de trabajo** | `dev` |
| **Fecha de creación** | 2026-11-27 |
| **Estado** | Verificado |
| **Registro urgente posterior** | No |

## 2. Problema o Necesidad

Fase 3 de la auditoría SEO `/busqueda` (2026-11-27), autorizada por el usuario:

- **SEO-CWV-001:** `app/layout.tsx` carga una hoja externa de Google Fonts (Roboto y Roboto Condensed) que bloquea el render, además de `next/font` (Inter, Outfit). Dos orígenes externos (`fonts.googleapis.com`, `fonts.gstatic.com`) en la ruta crítica.
- **SEO-QA-001:** no existe `tests/seo/` ni paso SEO en CI: las Fases 1–2 pueden regresar sin aviso.
- **SEO-CORE-001:** faltan `docs/seo/seo-config.json` y `docs/arquitectura/routes-map.json` (fuentes del toolkit); `autopilot busqueda auditar --strict` falla por ello.

## 3. Objetivo y Alcance

- **Dentro del alcance:**
  - Cargar Roboto y Roboto Condensed con `next/font/google` (autoalojadas, sin CSS bloqueante), conservando familias, pesos y nombres de variables `--font-roboto` / `--font-roboto-condensed`.
  - Suite `tests/seo/` (Node `node:test`, sin dependencias) que levanta el build y valida indexabilidad, metadatos, canonical, robots, sitemap, JSON-LD y 404; paso en el job `frontend` de CI.
  - `docs/seo/seo-config.json` fiel a lo implementado y `docs/arquitectura/routes-map.json` extraído del código.
  - Medición Lighthouse (laboratorio) antes/después en `/`.
- **Fuera del alcance:** rediseño visual, optimización de imágenes/JS del landing, `llms.txt` (convención no oficial, opcional), anotación RF/roles de las 73 rutas (tarea de `/routes-architect`).

## 4. Archivos Reales Afectados

| Capa | Ruta | Tipo |
|---|---|---|
| Frontend | `frontend/app/layout.tsx`, `frontend/app/globals.css` | Modificar |
| QA | `tests/seo/seo.test.mjs`, `tests/seo/README.md` | Crear |
| CI | `.github/workflows/ci.yml` | Modificar (paso SEO) |
| Docs | `docs/seo/seo-config.json`, `docs/arquitectura/routes-map.json` | Crear |
| CSP | `frontend/worker/index.ts`, `frontend/public/_headers` | Sin cambio (Google Fonts deja de usarse; se retira en un cambio aparte si se confirma) |

## 5. Criterios de Aceptación

1. **CA-01:** el HTML no contiene `fonts.googleapis.com` ni `fonts.gstatic.com`; `--font-roboto` y `--font-roboto-condensed` resuelven a familias autoalojadas.
2. **CA-02:** sin cambio visual en el landing (capturas antes/después y `font-family` computada).
3. **CA-03:** `node --test tests/seo/` pasa contra el build y falla si se rompe cualquier control de las Fases 1–2.
4. **CA-04:** CI ejecuta la suite tras `npm run build`.
5. **CA-05:** `autopilot busqueda auditar --strict` sin errores bloqueantes.
6. **Calidad:** lint, `tsc`, `worker:check`, `next build`, `build:vinext`, auditor PrimeReact.
