# Registro de Implementación — `SDD-2026-050`

## 1. Archivos afectados

| Archivo | Cambio |
|---|---|
| `frontend/public/patron-andino-linea-fina.webp` | 1672×941, 809 626 B → 1254×706, 285 782 B (WebP q55, alfa q60). |
| `frontend/public/emblema-unsch-grabado.webp` | 1146×1373, 621 994 B → 214×256, 33 306 B (WebP q82, alfa q90). |
| `frontend/modules/landing/components/Home.tsx` | `<img>` de portadas de noticias: `width={640}`, `height={416}`, `loading="lazy"`, `decoding="async"`. |

## 2. Decisiones

- **No se alcanzó el objetivo de 150 KB del blueprint:** el patrón es arte de línea con alfa y su peso está en el trazo fino. La variante de 1003 px (196 KB) se veía más blanda; se eligió 1254 px (−65 %), que cubre el ancho máximo de 860 px CSS hasta DPR ≈ 1,5.
- **LP-CLS-001 era un riesgo bajo:** la caja `h-52` ya fija la altura. La mejora útil es la carga diferida, porque las portadas están bajo el pliegue.
- **Escudo grabado incluido:** mismo criterio que `SDD-2026-048`; el `.png` de las credenciales no se toca.

## 3. Referencias Git

- **Base:** `b4a4a0d3` (`dev`).
- **Reversión:** `git revert <commit>`.
