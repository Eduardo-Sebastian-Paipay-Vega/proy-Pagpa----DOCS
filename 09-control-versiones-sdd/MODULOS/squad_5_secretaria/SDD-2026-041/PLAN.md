# Plan de Implementación — `SDD-2026-041`

1. Convertir `Patrón Andino Peruano en Línea Fina.png` mediante `sharp` a `frontend/public/patron-andino-linea-fina.webp` aplicando extracción de canal alfa sobre el papel base `(254, 252, 247)` y difuminado coseno en los bordes externos (`16px` horizontal, `10px` vertical) para bucle continuo sin costuras; verificar metadatos y retirar el archivo fuente de la raíz.
2. Actualizar `frontend/modules/landing/components/LandingAndeanPatternBackground.tsx` para usar `/patron-andino-linea-fina.webp` en `bg-repeat` con `opacity-[0.12] md:opacity-[0.15]`, `saturate-[0.82]`, velo horizontal central suave y difuminado superior/inferior.
3. Ejecutar `audit_primereact.py`, `npm run lint`, `npm run worker:check`, `tsc --noEmit` y `npm run build:vinext`, y registrar el expediente `SDD-2026-041`.
