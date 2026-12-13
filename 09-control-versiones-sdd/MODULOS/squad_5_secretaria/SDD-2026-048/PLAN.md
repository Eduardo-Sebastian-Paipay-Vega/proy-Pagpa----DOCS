# Plan Técnico de Implementación — `SDD-2026-048`

## 1. Estrategia Técnica

- **T-01:** sustituir `motion.div` (`initial={{opacity:0,y:20}}`) por un `div` con las utilidades de `tailwindcss-animate` ya instaladas: `motion-safe:animate-in motion-safe:slide-in-from-bottom-5 motion-safe:duration-700` y `motion-safe:[animation-timing-function:cubic-bezier(0.22,1,0.36,1)]`. Sin cambio de opacidad: Chrome no considera candidato LCP un elemento con `opacity:0`.
- **T-02:** redimensionar con `sharp` (ya en `node_modules`) a 160 px de alto, WebP q82 con alfa. Cubre 32 px a DPR 3 (96 px) con margen.

## 2. Dependencias e Impacto Cruzado

- `emblema-unsch.webp` también se usa en `SystemPageFrame.tsx` (32 px), en el sondeo `HEAD` de `OfflineIndicator.tsx` y en `scripts/worker-web-e2e.mjs` (solo comprueba 200). Ningún uso necesita más de 160 px.
- Otra sesión tiene cambios sin confirmar en el landing (`SDD-2026-045`), ajenos a estos dos archivos.

## 3. Riesgos y Mitigación

| Riesgo | Prob. / Impacto | Mitigación |
|---|---|---|
| La entrada pierde suavidad sin el fundido | Media / Baja | Se conserva el desplazamiento y la curva; captura del hero |
| Logo borroso en pantallas de alta densidad | Baja / Baja | 160 px ≥ 96 px necesarios; revisión visual |

## 4. Plan de Pruebas Previsto

- `eslint`, `tsc --noEmit`, auditor PrimeReact, `next build` y `build:vinext` en copia aislada.
- Traza DevTools móvil (Slow 4G, CPU 4×) contra una copia base con `HEAD` de ambos archivos, mismo servidor.
- Inspección del HTML SSR y captura del hero.

## 5. Estrategia de Reversión en Git

- **Commit base:** `a30d26d4` (`dev`).
- **Reversión:** `git revert <commit>`.
