# Especificación del Cambio — `SDD-2026-015`

## 1. Metadatos
| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-015` |
| **Versión objetivo / asociada** | `Sin liberar / v0.1.0` (`PATCH`) |
| **Módulo real** | `squad_5_secretaria` (Portal Web — `frontend/modules/landing/`) |
| **Squad / Responsable** | Squad 5 / Agente Claude Code a pedido del líder de proyecto |
| **RF / RNF / CU vinculados** | `RF-71` (Portal Web Institucional), `RF-84`, `RF-85` |
| **Rama Git de trabajo** | `sebas` |
| **Fecha de creación** | `2026-11-22` |
| **Estado** | `Verificado` |
| **Registro urgente posterior** | `No` |

## 2. Problema o Necesidad (Por qué se modifica)
La portada pública (`/`) usaba una sola imagen genérica (`/hero-pabellon.webp`) en todas sus secciones y mostraba un video simulado. La rama `docs/catalogo-fotografico` aportó el catálogo `docs/Photos.md` y las fotos y videos reales de los Planteles (`docs/Archivos_PAGPA/`).

## 3. Alcance
- Reemplazar la imagen genérica por fotos reales del catálogo en `HeroSection`, `BentoSection`, `AmbitionSection`, `FocusDriversSection`, `GameChangersSection` y `StrengthsStatsSection`, y en los fondos `.hero-two` / `.hero-three` de `globals.css`.
- Reproducir videos reales (VID-01 entrada y VID-02 vista general) con controles visibles.
- Usar los textos alternativos propuestos por el catálogo.

**Fuera de alcance:** portadas de noticias simuladas (`portal-public.mock.ts`) y el valor por defecto de `portal-public.service.ts`, que dependen del contenido publicado por Secretaría.

## 4. Criterios de Aceptación
- La portada no referencia `/hero-pabellon.webp`.
- Las imágenes y videos nuevos responden `200` y se reproducen en el navegador.
- `npm run lint` sin errores y `tsc --noEmit` sin errores.
