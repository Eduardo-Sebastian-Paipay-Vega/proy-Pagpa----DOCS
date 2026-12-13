# Registro de Implementación — `SDD-2026-015`

## 1. Resumen de lo Implementado
Fotos y videos reales del catálogo `docs/Photos.md` en la portada pública, en lugar de la imagen genérica `hero-pabellon.webp`.

## 2. Archivos Modificados, Creados o Eliminados
| Acción | Ruta real del archivo | Detalle del cambio |
|---|---|---|
| Creado | `frontend/public/campus/*.webp` (17) | Fotos optimizadas desde `docs/Archivos_PAGPA/` |
| Creado | `frontend/public/campus/videos/{entrada-planteles,vista-general-planteles}.mp4` | VID-01 y VID-02 en 720p |
| Modificado | `frontend/app/globals.css` | `.hero-two` → `vista-general.webp`; `.hero-three` → `patio-principal.webp` |
| Modificado | `frontend/modules/landing/components/HeroSection.tsx` | Fondo `vista-general.webp` (INF-01) |
| Modificado | `frontend/modules/landing/components/BentoSection.tsx` | Folletos con `entrada-principal`, tarjeta deportiva con `losa-futbol-completa`, modal con `<video>` VID-02 |
| Modificado | `frontend/modules/landing/components/AmbitionSection.tsx` | 6 fotos distintas, una por tarjeta |
| Modificado | `frontend/modules/landing/components/FocusDriversSection.tsx` | Campos `img` / `imgAlt` por impulsor |
| Modificado | `frontend/modules/landing/components/GameChangersSection.tsx` | Campo `img` por proyecto |
| Modificado | `frontend/modules/landing/components/StrengthsStatsSection.tsx` | Póster `patio-principal` y `<video>` VID-01 |

## 3. Decisiones Técnicas y Notas de Integración
- Las tarjetas sin foto propia usan la toma real más cercana. Quedan pendientes: Identidad Cultural / CULTURA (se usa el patio principal), laboratorios UNSCH / CIENCIA (se usa la sala de cómputo) y Liderazgo Preuniversitario (se usa el pabellón de Secundaria).
- `docs/Photos.md` cita `Videos/Horizontal_Actividades_Recreativas.mp4` (VID-07), pero el archivo no existe en la rama.
- `hero-pabellon.webp` se conserva en `public/` porque lo siguen usando las noticias simuladas y el servicio del portal.

## 4. Referencias Git y Recuperación
| Campo | Valor observado |
|---|---|
| **Rama** | `sebas` |
| **Commit previo (base)** | `d3bf75dc` |
| **Commit del cambio** | Pendiente de commit local |
| **Comando de comparación** | `git diff d3bf75dc -- frontend/app/globals.css frontend/modules/landing/components/` |
