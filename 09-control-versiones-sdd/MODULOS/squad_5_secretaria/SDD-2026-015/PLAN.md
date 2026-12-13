# Plan Técnico de Implementación — `SDD-2026-015`

## 1. Estrategia Técnica (Cómo se realizará)
1. Convertir 17 fotos de `docs/Archivos_PAGPA/` a WebP (ancho máximo 2000 px, calidad 76) con `sharp`, en `frontend/public/campus/`.
2. Transcodificar 2 videos a MP4 H.264 de 1280 px (`crf 28`, `+faststart`) con `ffmpeg`, en `frontend/public/campus/videos/`.
3. Asignar a cada tarjeta la foto más fiel a su tema; agregar `img`/`imgAlt` a los datos de `FocusDriversSection` e `img` a `GameChangersSection`.
4. Reemplazar las simulaciones de video por elementos `<video controls>` con póster.

## 2. Dependencias e Impacto Cruzado
Solo afecta la zona pública. Los originales permanecen en `docs/Archivos_PAGPA/` como respaldo.

## 3. Riesgos y Mitigación
| Riesgo | Probabilidad / Impacto | Mitigación |
|---|---|---|
| Peso del repositorio y del despliegue | Media / Media | Optimización: ~4 MB de fotos y 5,8 MB de video, frente a ~95 MB y ~78 MB de los originales usados |
| Fotos que no ilustran exactamente el tema de la tarjeta | Alta / Baja | Registrar como pendientes las tomas faltantes (cultura, laboratorios UNSCH y preuniversitario) |

## 4. Plan de Pruebas Previsto
`npm run lint`, `npx tsc --noEmit` y recorrido en navegador (carga de imágenes y reproducción de videos).

## 5. Estrategia de Reversión en Git (Obligatoria)
`git restore --source d3bf75dc -- frontend/app/globals.css frontend/modules/landing/components/` y eliminar `frontend/public/campus/`.
