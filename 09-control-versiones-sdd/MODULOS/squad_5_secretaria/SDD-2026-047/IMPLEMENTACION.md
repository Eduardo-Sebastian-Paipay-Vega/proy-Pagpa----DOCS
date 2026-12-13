# Registro de Implementación — `SDD-2026-047`

## 1. Archivos afectados

| Archivo | Cambio |
|---|---|
| `frontend/modules/landing/components/Footer.tsx` | Tarjeta `#F9A7B1` → marfil `#FAF7F3`; textos `#290006`/`#241719` → borgoña `#4F000B`; lema `#9B2226` → guinda `#6B1D2F`; borde `ring-1` en el botón blanco; bloque `GP` sustituido por el escudo (`emblema-unsch-grabado.webp`); lema y nueva barra de créditos (`#6B1D2F`, texto marfil, guiño `</>` en dorado claro) agrupados en un mismo contenedor. |

## 2. Decisiones

- **Marfil institucional:** elegido por el usuario entre marfil y borgoña oscuro (2026-11-27). Coincide con `--accent-colors-ivory` y con el navbar claro; contrasta con la franja guinda del CTA.
- **Escudo compartido:** los Planteles usan el escudo de la UNSCH, con texto alternativo propio («Escudo de los Planteles de Aplicación Guamán Poma de Ayala»).
- **Créditos sin enlace:** el repositorio es privado; el texto nombra a estudiantes de Ingeniería de Sistemas de la UNSCH y el Servicio Social Universitario IS-480 (2026-II), sin datos personales. El símbolo `</>` es decorativo (`aria-hidden`).
- **Sin cambios** en la franja CTA superior ni en los destinos de los iconos sociales.

## 3. Referencias Git

- **Base:** `b2657f49` (`dev`).
- **Reversión:** `git revert <commit>`.
