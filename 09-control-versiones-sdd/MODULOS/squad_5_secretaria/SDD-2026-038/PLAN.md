# Plan de Implementación — `SDD-2026-038`

## 1. Estrategia Técnica

1. **`DeliveryThemesSection.tsx`:**
   - Convertir el componente a `'use client'` e integrar `useScroll`, `useTransform`, `useSpring` y `useReducedMotion` de `framer-motion`, además de estado interactivo `isHovered` para que tanto el scroll (rueda de mouse o dedo en pantalla táctil móvil) como el paso del cursor desplieguen suavemente el mazo.
   - Reducir el tamaño de las tarjetas (`max-w-[360px] sm:max-w-[388px]`, `min-h-[228px] sm:min-h-[248px]`, padding compacto `p-6 sm:p-8`) para que luzcan como tarjetas físicas inclinadas:
     - **Roja (`PERSONAS`):** arriba, `z-30`, ligera inclinación `-2.5deg`.
     - **Amarilla (`EXCELENCIA`):** en medio, `z-20` (debajo de la roja), inclinación `+3.5deg`. Inicialmente apilada debajo de la roja (`y` negativo compensando su posición) y descendiendo suavemente conforme avanza el scroll o al pasar el cursor.
     - **Verde (`ENTORNO`):** abajo, `z-10` (debajo de la amarilla), inclinación `-3deg`. Inicialmente apilada debajo de la amarilla y la roja, y descendiendo suavemente hasta su posición final.
2. **`StrengthsStatsSection.tsx`:**
   - Crear un subcomponente `AnimatedSectorRow` con `useInView` (`amount: 0.35`, `once: false` o activación al bajar por la sección) y un contador numérico `AnimatedCounter` basado en `requestAnimationFrame` con curva `easeOutExpo` que interpola desde `0` hasta el tope numérico (`820`, `140`, `62`, `850`, `320`, `100%`, `1,250`, `800+`, `1,500+`, `95%`, etc.) preservando separadores de miles y sufijos (`+`, `%`).
   - Animar las barras horizontales con `motion.div` (`scaleX` de `0` a `1` con `origin-left` sobre el ancho objetivo) y aplicar un efecto "boom" (`scale` elástico + destello sutil) tanto en la barra como en los números cuando alcanzan su tope numeral.
3. **Verificación:**
   - Ejecutar `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend`, `npm --prefix frontend run lint` y `npm --prefix frontend run build`.

## 2. Riesgos y Reversión Segura

- **Riesgo:** Saltos de layout en pantallas móviles de 375 px por rotaciones o anchos de tarjetas.
  - **Mitigación:** Limitar el ancho de las tarjetas con `w-full max-w-[340px] sm:max-w-[388px]` y `tabular-nums` en los contadores para evitar reflujo horizontal.
- **Reversión en Git:** `git checkout -- frontend/modules/landing/components/DeliveryThemesSection.tsx frontend/modules/landing/components/StrengthsStatsSection.tsx` (o `git revert <commit>` si se confirma).
