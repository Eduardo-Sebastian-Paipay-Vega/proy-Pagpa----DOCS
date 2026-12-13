# Registro de Implementación — `SDD-2026-041`

- **Rama base:** `dev` (commit base `f7265b33`, sobre cambios previos de `SDD-2026-039` y `SDD-2026-040`).
- **Archivos afectados:**
  - `frontend/public/patron-andino-linea-fina.webp` (nuevo, `809626` bytes, `1672×941`, `webp`, `hasAlpha: true`): generado con `sharp` desde `Patrón Andino Peruano en Línea Fina.png` (retirado de la raíz) removiendo el papel `(254, 252, 247)` a transparencia alfa pura y suavizando bordes (`16px` izq/der, `10px` sup/inf) para repetición en mosaico sin cortes.
  - `frontend/modules/landing/components/LandingAndeanPatternBackground.tsx`: reemplazado el patrón SVG inline provisional por `<div style={{ backgroundSize: 'clamp(480px, 55vw, 860px) auto' }} className="absolute inset-0 bg-[url('/patron-andino-linea-fina.webp')] bg-repeat bg-top opacity-[0.20] md:opacity-[0.24] saturate-[0.88]" />` más velo editorial central (`rgba(252,251,249,0.16)`) y difuminado superior/inferior sobre `#FCFBF9`.
  - `frontend/modules/landing/components/{BentoSection,AmbitionSection,FocusDriversSection,GameChangersSection,DeliveryThemesSection,StrengthsStatsSection,CarteleraDigitalSection}.tsx`: retiro de los bordes divisorios `border-b border-neutral-200/80` (`border-t` en `CarteleraDigitalSection.tsx`) en los `<section>` raíz para evitar líneas horizontales atravesando el patrón ilustrado.
- **Reversión segura:** `git revert <commit>` o restaurar desde `f7265b33`.
