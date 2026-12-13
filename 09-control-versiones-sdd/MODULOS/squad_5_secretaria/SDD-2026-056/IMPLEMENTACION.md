# Registro de Implementación — `SDD-2026-056`

## 1. Archivos afectados

| Archivo | Cambio |
|---|---|
| `frontend/modules/landing/components/LandingMotionProvider.tsx` | Nuevo. `<LazyMotion features={loadFeatures} strict>` con `import('./landingMotionFeatures')`. |
| `frontend/modules/landing/components/landingMotionFeatures.ts` | Nuevo. Reexporta `domAnimation` para que vinext lo separe en su propio chunk. |
| `frontend/app/(landing)/layout.tsx` | Envuelve el layout público en `LandingMotionProvider`. |
| `frontend/modules/landing/components/{AmbitionSection,BentoSection,DeliveryThemesSection,HeroSection,Home,LandingScrollBar,SectionContainer,StatsSection,StrengthsStatsSection}.tsx` | `motion` → `m` en el import y en las etiquetas. En `BentoSection`, el parámetro `m` de un `flatMap` pasa a `milestone` para no ocultar el import. |
| `frontend/modules/landing/views/NoticiasView.tsx` | `motion` → `m`. |

## 2. Decisiones

- **Carga diferida en lugar de síncrona:** con `features={domAnimation}` el JS inicial de `/` solo bajaba 43 592 B (−8 KB br); con `import()` baja 82 330 B (−22 KB br). La medición del hilo principal no distingue entre variantes (ver `TESTING.md` §3), así que se eligió la que menos JS carga de inicio.
- **`domAnimation`, no `domMax`:** el landing no usa `drag` ni `layout`.
- **Sin tocar hooks:** `useScroll`, `useSpring`, `useTransform`, `useInView` y `AnimatePresence` siguen igual; las animaciones ligadas al scroll no cambian.

## 3. Referencias Git

- **Base:** `3170092c` (`dev`).
- **Reversión:** `git revert <commit>`.
