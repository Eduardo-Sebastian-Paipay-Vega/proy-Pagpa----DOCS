# Especificación del Cambio — `SDD-2026-056`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-056` |
| **Versión objetivo / asociada** | Sin liberar (`PATCH`: rendimiento del landing, `T-06` fase 1) |
| **Módulo real** | `squad_5_secretaria` (`frontend/modules/landing/`, `frontend/app/(landing)/`) |
| **Squad / Responsable** | Squad 5 — Secretaría y Portal Web / Agente (Claude Code) por encargo del equipo |
| **RF / RNF / CU vinculados** | `RF-71` (portal web institucional) |
| **Rama Git de trabajo** | `dev` |
| **Fecha de creación** | 2026-11-27 |
| **Estado** | Verificado |
| **Registro urgente posterior** | No |

## 2. Problema o Necesidad

Continuación de `SDD-2026-048` y `SDD-2026-050` según `docs/optimizacion/BLUEPRINT_F5.md` (`T-06`, LP-PERF-002), autorizada por el usuario el 2026-11-27 («Sí, fase 1»).

La portada de `staging.pagpa.org` descarga 71 scripts (910 699 B sin comprimir). El mayor bloque reducible es `framer-motion` (131 445 B en un solo chunk). Lo usan 10 componentes públicos; uno de ellos, `LandingScrollBar`, está en el layout público, así que el paquete completo se descarga en todas las páginas públicas.

## 3. Objetivo y Alcance

- **Dentro del alcance:**
  - Envolver el layout público en `LazyMotion` con `strict` y cargar `domAnimation` con `import()` diferido (chunk aparte, tras la hidratación).
  - Cambiar `motion.*` por `m.*` en los 10 componentes del landing que usan `framer-motion`.
  - Mantener idénticas las animaciones y el respeto a `prefers-reduced-motion`.
- **Fuera del alcance:** sustituir `whileInView` por CSS (`T-06` fase 2), componentes de servidor (`T-06` fase 3), la animación de tarjetas apiladas y la barra de progreso, React y el arranque de vinext.

## 4. Archivos Reales Afectados

| Capa | Ruta | Tipo |
|---|---|---|
| UI | `frontend/modules/landing/components/LandingMotionProvider.tsx` | Crear |
| UI | `frontend/modules/landing/components/landingMotionFeatures.ts` | Crear |
| UI | `frontend/app/(landing)/layout.tsx` | Modificar |
| UI | `frontend/modules/landing/components/{AmbitionSection,BentoSection,DeliveryThemesSection,HeroSection,Home,LandingScrollBar,SectionContainer,StatsSection,StrengthsStatsSection}.tsx` | Modificar |
| UI | `frontend/modules/landing/views/NoticiasView.tsx` | Modificar |

## 5. Criterios de Aceptación

1. **CA-01:** el JS que la portada carga de inicio (scripts del HTML) baja respecto de la base, medido sobre el mismo build de vinext.
2. **CA-02:** las animaciones se ven igual: misma altura de página, mismas capturas y mismo comportamiento con `prefers-reduced-motion: reduce`.
3. **CA-03:** ningún componente bajo el layout público usa `motion.*` (lo exige `strict`).
4. **CA-04:** sin regresiones: lint, `tsc`, auditor PrimeReact, `next build`, `build:vinext` y `seo-cli auditar --strict`.
