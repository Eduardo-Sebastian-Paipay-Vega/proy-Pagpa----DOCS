# Plan de Implementación — `SDD-2026-040`

1. Crear `frontend/modules/landing/components/LandingAndeanPatternBackground.tsx` (`'use client'`) con 2 guardas textiles laterales (`SideTextileBorder`) y 7 bandas pareadas (`top-[1.5%]` a `top-[91%]`) en line-art bicolor (`#6B1426` y `#B89352`/`#C5A467`), parallax sutil por scroll (`useScroll` + `useTransform` + `useReducedMotion`) y recorte interno (`absolute inset-0 overflow-hidden`).
2. Exportar `LandingAndeanPatternBackground` en `frontend/modules/landing/index.ts`.
3. Montar `<LandingAndeanPatternBackground />` en `frontend/app/(landing)/page.tsx` envolviendo `BentoSection` hasta `CarteleraDigitalSection` sobre `bg-[#FCFBF9]` (sin `overflow-hidden` en el wrapper externo para no romper `lg:sticky` en `DeliveryThemesSection`) y envolver las secciones en `relative z-10`.
4. Reemplazar los fondos opacos (`bg-white` / `bg-[#FAFAF9]`) por `bg-transparent` y retirar `<SubtleAndeanPattern />` de `BentoSection`, `AmbitionSection`, `FocusDriversSection`, `GameChangersSection`, `DeliveryThemesSection`, `StrengthsStatsSection` y `CarteleraDigitalSection`.
5. Ejecutar las compuertas de calidad (`audit_primereact.py`, `lint`, `worker:check`, `tsc --noEmit`, `build:vinext`) y registrar `TESTING.md`, `IMPLEMENTACION.md` y matrices de `SDD_VERSIONES/`.
