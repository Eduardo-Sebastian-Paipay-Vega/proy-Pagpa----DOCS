# Plan Técnico de Implementación — `SDD-2026-050`

## 1. Estrategia Técnica

- **Patrón:** probar con `sharp` solo la calidad (q40–q60: 533–588 KB, insuficiente), la calidad de alfa (416 KB) y la reducción de ancho (1254 px: 279 KB; 1003 px: 196 KB). Comparar compuestos sobre `#FCFBF9` al 24 % de opacidad. El CSS ya fija el ancho del mosaico (`clamp(480px, 55vw, 860px)`), así que reducir el archivo no cambia su tamaño en pantalla.
- **Portadas:** añadir `width={640} height={416}` (proporción aproximada de la caja), `loading="lazy"` y `decoding="async"`. Las clases `h-full w-full object-cover` siguen fijando el tamaño.
- **Escudo grabado:** 256 px de alto, WebP q82 con alfa q90.

## 2. Dependencias e Impacto Cruzado

- El escudo grabado `.webp` también se usa en la intranet (`IntranetShell`, `IntranetSidebar`, ≤ 32 px) y en `LoginView` (Squad 1). Ningún uso supera 64 px. Las credenciales usan el `.png`, que no cambia.
- Otras sesiones tienen cambios sin confirmar en el landing (`Footer.tsx`, `Navbar.tsx`, vistas); este expediente no toca esos archivos.

## 3. Riesgos y Mitigación

| Riesgo | Prob. / Impacto | Mitigación |
|---|---|---|
| El patrón pierde trazo | Baja / Media | Comparación visual a la opacidad real; se descartó la variante de 1003 px por verse más blanda |
| Logos borrosos | Baja / Baja | 256 px ≥ 128 px que pide `next/image` para 64 px a 2x |

## 4. Plan de Pruebas Previsto

- `eslint`, `tsc --noEmit`, auditor PrimeReact, `next build` y `build:vinext` en copia aislada.
- Tamaños servidos con `curl`; captura del patrón en `/niveles`; marcado de `<img>`.

## 5. Estrategia de Reversión en Git

- **Commit base:** `b4a4a0d3` (`dev`).
- **Reversión:** `git revert <commit>`.
