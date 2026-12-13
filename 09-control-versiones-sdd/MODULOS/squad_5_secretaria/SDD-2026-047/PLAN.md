# Plan Técnico de Implementación — `SDD-2026-047`

## 1. Estrategia Técnica

- **Color:** `bg-[#F9A7B1]` → `bg-[#FAF7F3]`; `text-[#290006]`/`#241719` → `#4F000B`; lema gigante `#9B2226` → `#6B1D2F`. El botón blanco «Habla con nuestro equipo» recibe un borde sutil (`ring`) para no perderse sobre marfil. Iconos sociales `#9B2226` sin cambio.
- **Marca:** el bloque `GP` se sustituye por el escudo (`emblema-unsch-grabado.webp`) con el mismo tratamiento que el de la UNSCH (recuadro blanco). Texto alternativo propio.
- **Crédito:** línea final bajo el lema, en tipografía pequeña: «`</>` Desarrollado por estudiantes de Ingeniería de Sistemas · Servicio Social Universitario IS-480 (2026-II) · UNSCH». Sin enlace (el repositorio es privado).

## 2. Dependencias e Impacto Cruzado

- Solo `Footer.tsx`, compartido por todas las páginas del landing. Otra sesión trabaja en paralelo en el portal (`SDD-2026-045`), sin tocar este archivo.

## 3. Riesgos y Mitigación

| Riesgo | Prob. / Impacto | Mitigación |
|---|---|---|
| Contraste insuficiente en textos secundarios (`/80`) | Baja / Media | Borgoña `#4F000B` sobre marfil supera 12:1; Lighthouse `color-contrast` |
| Lema gigante corta la línea de crédito | Media / Baja | Crédito en bloque propio tras el SVG; captura en escritorio y móvil |

## 4. Plan de Pruebas Previsto

- `npm run lint`, `npx tsc --noEmit`, auditor PrimeReact.
- `next build` + `node --test tests/seo/` y `build:vinext` en copia aislada.
- Lighthouse móvil en `/contacto`; capturas escritorio y móvil del pie.

## 5. Estrategia de Reversión en Git

- **Commit base:** `b2657f49` (`dev`).
- **Reversión:** `git revert <commit>`.
