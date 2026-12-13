# Plan Técnico de Implementación — `SDD-2026-056`

## 1. Estrategia Técnica

- **Proveedor:** `LandingMotionProvider` (`'use client'`) envuelve el contenido de `app/(landing)/layout.tsx` con `<LazyMotion features={loadFeatures} strict>`. `loadFeatures` importa `landingMotionFeatures.ts`, que reexporta `domAnimation`.
- **`domAnimation` basta:** incluye animaciones, variantes, salida, hover, tap, focus e `inView` (verificado en `framer-motion` 14.2.0, `dist/es/render/dom/features-animation.mjs`). El landing no usa `drag` ni `layout`, que necesitarían `domMax`.
- **Componentes:** `motion.*` → `m.*` en las etiquetas y en el import. Los hooks (`useScroll`, `useSpring`, `useTransform`, `useInView`, `useReducedMotion`) y `AnimatePresence` no cambian.
- **Cobertura:** los componentes del landing que se usan fuera de `modules/landing` (`SectionContainer` en las vistas públicas del Squad 5) solo se enrutan bajo `app/(landing)/`, así que quedan dentro del proveedor.

## 2. Dependencias e Impacto Cruzado

- Otra sesión (`SDD-2026-053`) creó `DeviceMockups.tsx` y modificó las vistas de `/proyecto`; ya usa `m.div`, compatible con este cambio.
- El aviso de `strict` de `framer-motion` solo se lanza en desarrollo (`process.env.NODE_ENV !== "production"`); en producción un `motion.*` olvidado no rompe, pero vuelve a cargar el paquete completo.

## 3. Riesgos y Mitigación

| Riesgo | Prob. / Impacto | Mitigación |
|---|---|---|
| Elementos que quedan con `opacity: 0` si las funciones llegan tarde | Baja / Media | El HTML del servidor ya traía el estado inicial antes del cambio; comparación de capturas y conteo de elementos ocultos contra la base |
| Un componente nuevo usa `motion.*` | Media / Baja | `strict` lo detecta en desarrollo; `grep '<motion\.'` en la verificación |
| Más trabajo en el hilo principal al arrancar todas las animaciones juntas | Media / Baja | Medición A/B de tiempo de bloqueo con CPU 4× |

## 4. Plan de Pruebas Previsto

- `eslint`, `tsc --noEmit`, auditor PrimeReact, `next build` y `build:vinext` en copias aisladas (base y cambio).
- Suma de los scripts del HTML de `/`, `/niveles` y `/noticias` servidos por `vite preview` (runtime de vinext).
- Variantes síncrona (`features={domAnimation}`) y diferida, para elegir.
- Capturas en escritorio 1440×900 y móvil 390×844 con `prefers-reduced-motion: reduce`, comparadas píxel a píxel con la base.
- `seo-cli.mjs auditar --strict`.

## 5. Estrategia de Reversión en Git

- **Commit base:** `3170092c` (`dev`).
- **Reversión:** `git revert <commit>`.
