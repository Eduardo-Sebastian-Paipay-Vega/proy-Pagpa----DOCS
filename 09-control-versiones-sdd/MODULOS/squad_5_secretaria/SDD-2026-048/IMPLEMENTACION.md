# Registro de Implementación — `SDD-2026-048`

## 1. Archivos afectados

| Archivo | Cambio |
|---|---|
| `frontend/modules/landing/components/HeroSection.tsx` | El contenedor de badges, `h1`, párrafo y CTAs pasa de `motion.div` (`initial={{opacity:0,y:20}}`) a `div` con entrada CSS solo de desplazamiento (`motion-safe:animate-in`, `slide-in-from-bottom-5`, `duration-700`, curva `cubic-bezier(0.22,1,0.36,1)`). El indicador de scroll sigue con `framer-motion`. |
| `frontend/public/emblema-unsch.webp` | 1146×1373, 920 552 B → 134×160, 20 146 B (WebP q82, alfa q90, `sharp`). |

## 2. Decisiones

- **Sin fundido de opacidad:** un fundido CSS desde 0 seguiría retrasando el LCP; se conserva el desplazamiento, que no afecta al LCP.
- **Curva como propiedad arbitraria:** la utilidad `ease-[cubic-bezier(...)]` no se generó con `motion-safe:`; se usó `motion-safe:[animation-timing-function:...]`, comprobada en el CSS compilado.
- **Emblema en origen, no en el código:** el `preload` del `src` original lo emite el shim de `Image` de vinext; reducir el archivo resuelve el coste sin tocar `Navbar.tsx` ni dependencias.
- **No incluido:** `emblema-unsch-grabado.webp` (607 KB) se usa en el navbar al hacer scroll y en el pie; queda para una tarea posterior.

## 3. Referencias Git

- **Base:** `a30d26d4` (`dev`).
- **Reversión:** `git revert <commit>`.
