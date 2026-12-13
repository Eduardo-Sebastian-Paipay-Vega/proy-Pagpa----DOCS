# Especificación del Cambio — `SDD-2026-049`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-049` |
| **Versión objetivo / asociada** | Sin liberar (`MINOR`: nueva sección pública `/proyecto` con 3 sub-pestañas) |
| **Módulo real** | `squad_5_secretaria` (`frontend/app/(landing)/proyecto/`, `frontend/modules/landing/`) |
| **Squad / Responsable** | Squad 5 — Secretaría y Portal Web |
| **RF / RNF / CU vinculados** | `RF-71` (portal web institucional) |
| **Rama Git de trabajo** | `dev` |
| **Fecha de creación** | 2026-11-27 |
| **Estado** | Verificado |
| **Registro urgente posterior** | No |

## 2. Problema o Necesidad

El portal público contaba con páginas institucionales (`/niveles`, `/servicios`, `/admision`, `/noticias`, `/contacto`), pero carecía de una sección pública que explicara de forma clara y transparente:
1. El proyecto de transformación digital del Servicio Social Universitario IS-480 (2026-II).
2. El alcance operativo de la Intranet Escolar (`M1`–`M13`).
3. La hoja de ruta de la futura aplicación móvil de asistencias, diferenciándola explícitamente del piloto web 2026-II conforme a `limites_y_alcance_proyecto.md`.
4. La organización del equipo de desarrollo en 5 squads técnicos de la EPIS–UNSCH.

## 3. Objetivo y Alcance

- **Dentro del alcance:**
  - Ruta principal `/proyecto` (Visión General) y tres subrutas: `/proyecto/intranet`, `/proyecto/app-asistencias` y `/proyecto/equipo`.
  - Navegación secundaria compartida (`ProyectoSubNav.tsx`), integración en `Navbar.tsx` (menú desplegable en escritorio y grupo en `Sheet` móvil) y enlaces en `Footer.tsx`.
  - Metadatos SEO únicos, JSON-LD `BreadcrumbList`, registro en `sitemap.ts`, `tests/seo/seo.test.mjs`, `.claude/landing-design/scope.json` y `docs/arquitectura/routes-map.json`.
- **Fuera del alcance:** modificación de rutas privadas de intranet, cambios en backend/base de datos, descarga o publicación de app móvil nativa en el piloto 2026-II.

## 4. Archivos Reales Afectados

| Capa | Ruta | Tipo |
|---|---|---|
| Datos | `frontend/modules/landing/constants/proyecto.ts` | Crear |
| UI | `frontend/modules/landing/components/ProyectoSubNav.tsx` | Crear |
| UI | `frontend/modules/landing/views/ProyectoOverviewView.tsx` | Crear |
| UI | `frontend/modules/landing/views/ProyectoIntranetView.tsx` | Crear |
| UI | `frontend/modules/landing/views/ProyectoAppAsistenciasView.tsx` | Crear |
| UI | `frontend/modules/landing/views/ProyectoEquipoView.tsx` | Crear |
| Rutas | `frontend/app/(landing)/proyecto/{page,intranet/page,app-asistencias/page,equipo/page}.tsx` | Crear |
| UI | `frontend/modules/landing/components/{Navbar,Footer}.tsx` | Modificar |
| SEO / Docs | `frontend/app/sitemap.ts`, `tests/seo/seo.test.mjs`, `.claude/landing-design/scope.json`, `docs/arquitectura/routes-map.json` | Modificar |

## 5. Criterios de Aceptación

1. **CA-01:** `/proyecto` y sus 3 subrutas renderizan con la identidad visual del portal (`#FCFBF9`, `#6B1D2F`, `#FAF7F3`) usando `InstitutionalPageHeader`, `SectionContainer` y `shadcn/ui`.
2. **CA-02:** `/proyecto/app-asistencias` etiqueta explícitamente la app móvil como **Hoja de ruta · Fase 3 (Post-Piloto)** sin botones de descarga ni fechas inventadas.
3. **CA-03:** `Navbar.tsx` y `Footer.tsx` enlazan correctamente a `/proyecto` y sus subrutas sin anidar `<Link>` dentro de `<button>`.
4. **CA-04:** `audit_primereact.py`, `tsc --noEmit`, `npm run lint`, `npm run build`, `npm run build:vinext` y `tests/seo/seo.test.mjs` pasan sin errores.
