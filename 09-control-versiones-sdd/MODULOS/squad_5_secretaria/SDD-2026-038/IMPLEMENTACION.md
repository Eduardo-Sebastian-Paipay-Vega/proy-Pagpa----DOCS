# Registro de Implementación — `SDD-2026-038`

- **Rama base:** `dev` (commit base `74b17b61`).
- **Archivos modificados:**
  1. `frontend/modules/landing/components/DeliveryThemesSection.tsx`:
     - Tarjetas redimensionadas a formato compacto de tarjeta (`max-w-[332px] sm:max-w-[376px]`, `min-h-[224px] sm:min-h-[236px]`, `p-6 sm:p-8`) con rotaciones asimétricas suaves (`redRotate`, `yellowRotate`, `greenRotate`).
     - Jerarquía de apilamiento estricto: Roja (`PERSONAS`, `z-30`) arriba → Amarilla (`EXCELENCIA`, `z-20`) en medio, inicialmente apilada debajo de la roja (`y: -238 -> 0`) → Verde (`ENTORNO`, `z-10`) abajo, inicialmente apilada debajo de la amarilla (`y: -476 -> 0`).
     - Animación con física `useSpring` (`stiffness: 110, damping: 22`) sincronizada tanto con el progreso de scroll (`useScroll`, desktop y móvil táctil) como con `onMouseEnter`/`onTouchStart`, respetando `useReducedMotion`.
  2. `frontend/modules/landing/components/StrengthsStatsSection.tsx`:
     - Subcomponentes `AnimatedSectorRow` y `AnimatedNumberBoom` aplicados a las 3 subsecciones de *Áreas prioritarias / Nuestras Fortalezas* (*Impulsando la base académica y científica*, *Potenciando nuestros sectores de innovación y cultura*, *Sectores de oportunidad y proyección*).
     - Las barras horizontales se animan al hacer scroll (`useInView`) desde `scaleX: 0` hasta su porcentaje tope con rebote elástico y destello interior, mientras los contadores numéricos suben desde `0` hasta su tope numeral (`tabular-nums`) y rematan con un efecto "boom" (`scale: [1, 1.22, 0.95, 1.06, 1]`).
- **Reversión segura:** `git checkout -- frontend/modules/landing/components/DeliveryThemesSection.tsx frontend/modules/landing/components/StrengthsStatsSection.tsx` o `git revert <commit>`.
