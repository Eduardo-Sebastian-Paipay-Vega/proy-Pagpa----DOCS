# Especificación del Cambio — `SDD-2026-043`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-043` |
| **Versión objetivo / asociada** | Sin liberar (`MINOR`: nuevas capacidades SEO compatibles) |
| **Módulo real** | `transversal_plataforma` (metadatos App Router, Worker `sms-web`) + `frontend/modules/landing/` |
| **Squad / Responsable** | Transversal / Agente (Claude Code) por encargo del equipo |
| **RF / RNF / CU vinculados** | RF-71 (portal web), RF-84/RF-85 (noticias), CU-PUB-01, CU-PUB-02 |
| **Rama Git de trabajo** | `dev` |
| **Fecha de creación** | 2026-11-27 |
| **Estado** | Verificado (despliegue real pendiente) |
| **Registro urgente posterior** | No |

## 2. Problema o Necesidad

Fase 2 de la auditoría SEO `/busqueda` (2026-11-27), autorizada por el usuario:

- **SEO-TEC-001/002:** no existen `robots.txt` ni `sitemap.xml`.
- **SEO-TEC-003:** 7 páginas del landing son `'use client'` a nivel de `page.tsx` y no pueden exportar `metadata`: todas comparten título y descripción del layout raíz.
- **SEO-TEC-004:** sin `metadataBase` ni canonical; `pagpa.org` y `www.pagpa.org` sirven el mismo contenido sin 301.
- **SEO-FE-001 / SEO-BE-001:** `/noticias` y `/noticias/[slug]` cargan el contenido en el navegador; un slug inexistente responde 200 (soft-404).
- **SEO-SD-001, SEO-OG-001, SEO-INF-001:** sin JSON-LD, Open Graph/Twitter ni manifest.

## 3. Objetivo y Alcance

- **Dominio canónico asumido:** `https://pagpa.org` (rutas `wrangler.jsonc`), configurable con `NEXT_PUBLIC_SITE_URL`.
- **Dentro del alcance:** metadatos únicos + canonical + OG por página pública; `app/robots.ts`, `app/sitemap.ts`, `app/manifest.ts`; 301 `www.` → apex en el Worker; noticias con datos iniciales renderizados en servidor, `generateMetadata` y `notFound()` real; JSON-LD `EducationalOrganization` y `NewsArticle` + `BreadcrumbList`.
- **Fuera del alcance:** rediseño visual (el JSX de las vistas se mueve sin cambios salvo la carga inicial de noticias), CWV/fuentes, `tests/seo/` y `llms.txt` (Fase 3); `hreflang` (sitio monolingüe).

## 4. Archivos Reales Afectados

| Capa | Ruta | Tipo |
|---|---|---|
| Frontend | `frontend/lib/seo/site.ts`, `frontend/lib/seo/json-ld.tsx` | Crear |
| Frontend | `frontend/lib/server/api-fetch.ts` | Crear |
| Frontend | `frontend/modules/landing/services/portal-public.service.ts` | Modificar (extraer mapeo) |
| Frontend | `frontend/modules/landing/services/portal-public.server.ts` | Crear |
| Frontend | `frontend/modules/landing/views/*View.tsx` (9) | Crear (movidos desde `app/(landing)/*/page.tsx`) |
| Frontend | `frontend/app/(landing)/{niveles,admision,servicios,por-que-elegirnos,noticias,noticias/[slug],testimonios,contacto}/page.tsx`, `frontend/app/(landing)/page.tsx`, `frontend/app/(landing)/layout.tsx` | Modificar |
| Frontend | `frontend/app/layout.tsx`, `frontend/app/{robots,sitemap,manifest}.ts` | Modificar / Crear |
| Worker | `frontend/worker/index.ts` | Modificar (301) |

## 5. Criterios de Aceptación

1. **CA-01:** cada ruta pública tiene `<title>` y `description` propios (sin duplicados) y `<link rel="canonical">` absoluto a `https://pagpa.org<ruta>`.
2. **CA-02:** `/robots.txt` 200 con `Sitemap:`; `/sitemap.xml` 200, XML válido con las 8 rutas públicas indexables (+ noticias si la API responde) y sin rutas privadas.
3. **CA-03:** `og:title`, `og:description`, `og:url`, `og:image` y `twitter:card` presentes en rutas públicas.
4. **CA-04:** JSON-LD válido (`EducationalOrganization` en el landing; `NewsArticle` + `BreadcrumbList` en noticias).
5. **CA-05:** `/noticias/<slug-inexistente>` → HTTP 404 cuando la API responde; si la API falla no se devuelve 404.
6. **CA-06:** `www.<host>` → 301 a `<host>` conservando ruta y query.
7. **CA-07:** sin regresión: las rutas de la Fase 1 siguen `noindex`; la UI de las vistas no cambia.
8. **Calidad:** `npm run lint`, `npm run build`, `npm run worker:check`, `npm run build:vinext`, auditor PrimeReact.
