# Plan de Ejecución — `SDD-2026-049`

1. Definir constantes tipadas en `frontend/modules/landing/constants/proyecto.ts` y crear `ProyectoSubNav.tsx`.
2. Implementar las 4 vistas (`ProyectoOverviewView`, `ProyectoIntranetView`, `ProyectoAppAsistenciasView`, `ProyectoEquipoView`).
3. Crear las 4 páginas Server Component en `frontend/app/(landing)/proyecto/` con `buildPublicMetadata` y `breadcrumbJsonLd`.
4. Integrar el menú desplegable de `Proyecto` en `Navbar.tsx` (desktop + móvil) y los enlaces en `Footer.tsx`.
5. Registrar las 4 rutas en `sitemap.ts`, `tests/seo/seo.test.mjs`, `scope.json` y `routes-map.json`.
6. Ejecutar compuertas de calidad (`audit_primereact.py`, `tsc`, `lint`, `build`, `build:vinext`, `tests/seo/seo.test.mjs`) y documentar resultados reales en `TESTING.md`.

## Reversión segura en Git
- Revertir `Navbar.tsx`, `Footer.tsx`, `sitemap.ts`, `tests/seo/seo.test.mjs`, `scope.json` y `routes-map.json` con `git restore`.
- Eliminar los archivos nuevos de `frontend/app/(landing)/proyecto/`, `frontend/modules/landing/constants/proyecto.ts`, `frontend/modules/landing/components/ProyectoSubNav.tsx` y `frontend/modules/landing/views/Proyecto*View.tsx`.
