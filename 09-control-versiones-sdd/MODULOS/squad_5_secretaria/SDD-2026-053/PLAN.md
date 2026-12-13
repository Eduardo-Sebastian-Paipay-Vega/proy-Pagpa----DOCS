# Plan de Ejecución — `SDD-2026-053`

1. Añadir `INTRANET_MOCKUPS` y `APP_ASISTENCIAS_MOCKUPS` en `frontend/modules/landing/constants/proyecto.ts`.
2. Crear `frontend/modules/landing/components/DeviceMockups.tsx` con `m` de `framer-motion` y `Dialog` de `shadcn/ui`.
3. Integrar los mockups en `ProyectoOverviewView.tsx`, `ProyectoIntranetView.tsx` y `ProyectoAppAsistenciasView.tsx`.
4. Ejecutar compuertas de calidad (`audit_primereact.py`, `tsc`, `lint`, `build`, `build:vinext`, `tests/seo/seo.test.mjs`) y registrar evidencia en `TESTING.md`.
