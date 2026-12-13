# Plan de Implementación — `SDD-2026-039`

1. Crear `frontend/modules/landing/components/LandingScrollBar.tsx`:
   - Sincronizar el atributo `data-landing-scroll="true"` en `document.documentElement` mientras el usuario navega cualquier ruta dentro de `(landing)/layout.tsx` (y limpiarlo al desmontar hacia la intranet).
   - Renderizar la barra superior de progreso de scrolling (`useScroll` + `useSpring`) con la paleta del landing (`#7A1E30`, `#C32942`, `#ED7B32`) y un indicador lateral interactivo con porcentaje y botón de ascenso rápido cuando el usuario desciende en páginas largas.
2. Actualizar `frontend/app/globals.css`:
   - Habilitar la barra de desplazamiento vertical personalizada para `html[data-landing-scroll='true']` y `html:has(.bbd-page)` (tanto en WebKit/Chromium como en Firefox con `scrollbar-color: #7A1E30 #F1ECEA`), conservando `scrollbar-width: none` en `.sidebar-scroll` y fuera del landing.
3. Montar `<LandingScrollBar />` en `frontend/app/(landing)/layout.tsx` para que sea general en todas las rutas del landing.
4. Ejecutar `audit_primereact.py`, `npm run lint`, `npm run worker:check` y `npm run build`.
