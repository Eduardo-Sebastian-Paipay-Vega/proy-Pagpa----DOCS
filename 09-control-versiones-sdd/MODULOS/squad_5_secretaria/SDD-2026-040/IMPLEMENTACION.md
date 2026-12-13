# Registro de Implementación — `SDD-2026-040`

- **Rama base:** `dev` (commit base `f7265b33`, sobre cambios previos de `SDD-2026-039`).
- **Archivos afectados:**
  - `frontend/modules/landing/components/LandingAndeanPatternBackground.tsx` (nuevo): componente `'use client'` global continuo en estilo *line-art* minimalista (`fill="none"`, `strokeLinecap="round"`, `strokeLinejoin="round"`, `strokeWidth` `1.2`–`1.5`, `pointer-events-none select-none z-0`), con paleta bicolor `#6B1426` y `#B89352`/`#C5A467`, opacidad en márgenes laterales (`opacity-[0.10]` + `scale-75` en `<768px`, `md:opacity-[0.16]`–`[0.18]` + `md:scale-100` en escritorio), 2 guardas textiles laterales continuas (`SideTextileBorder`), 7 bandas pareadas (`top-[1.5%]` a `top-[91%]`) y parallax sutil con `framer-motion` (`useScroll`, `useTransform`, `useReducedMotion`, `will-change-transform`).
  - `frontend/modules/landing/index.ts`: exportación de `LandingAndeanPatternBackground`.
  - `frontend/app/(landing)/page.tsx`: `.bbd-page` con `bg-[#FCFBF9]` y contenedor `<div className="relative w-full bg-[#FCFBF9]"><LandingAndeanPatternBackground /><div className="relative z-10">...</div></div>` envolviendo las 7 secciones claras (sin `overflow-hidden` en el contenedor externo para preservar `lg:sticky` en `DeliveryThemesSection.tsx`).
  - `frontend/modules/landing/components/{BentoSection,AmbitionSection,FocusDriversSection,GameChangersSection,DeliveryThemesSection,StrengthsStatsSection,CarteleraDigitalSection}.tsx`: retiro de `<SubtleAndeanPattern />` y su importación, y cambio de fondo de `bg-white`/`bg-[#FAFAF9]` a `bg-transparent` sin alterar textos, botones, tarjetas, tipografía, navbar ni footer.
- **Reversión segura:** `git revert <commit>` o restaurar desde `f7265b33`.
