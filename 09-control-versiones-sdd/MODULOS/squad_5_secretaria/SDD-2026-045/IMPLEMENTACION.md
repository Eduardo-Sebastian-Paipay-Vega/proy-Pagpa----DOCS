# Registro de Implementación — `SDD-2026-045` (`SDD-2026-010`)

## 1. Primitivas Compartidas y Lienzo Global
- `frontend/modules/landing/components/InstitutionalPageHeader.tsx`: Cabecera compacta (`pt-24 sm:pt-28 pb-10 md:pb-12`) con `breadcrumbs` accesibles, `Badge` institucional `#6B1D2F`, `h1` `text-3xl md:text-4xl font-bold`, subtítulo `max-w-2xl`, y slots opcionales `meta` y `actions`.
- `frontend/modules/landing/components/SectionContainer.tsx`: Contenedor estándar (`py-14 md:py-20` o `compact` `py-10 md:py-14`, `max-w-7xl`/`5xl`/`4xl`/`3xl`/`2xl`), `SectionHeading` y `FadeUp` con soporte de `useReducedMotion()`.
- `frontend/app/(landing)/layout.tsx` y `frontend/app/(landing)/page.tsx`: `LandingAndeanPatternBackground` montado una sola vez en el layout sobre `bg-[#FCFBF9]`, manteniendo `/` sin cambios visuales.

## 2. Migración de Vistas por Lotes
- **Lote A (Institucional):** `PorQueElegirnosView.tsx`, `NivelesView.tsx` (con `Tabs` de `shadcn/ui`), `ServiciosView.tsx` y `AdmisionView.tsx` (con `Input`, `Label`, `Textarea`, `Button` y acordeón FAQ accesible).
- **Lote B (Comunidad y Editorial):** `NoticiasView.tsx` (tarjetas `aspect-video` y modal rápido), `NoticiaDetailView.tsx` (lectura `max-w-3xl` + galería), `TestimoniosView.tsx` (avatares circulares uniformes + formulario) y `ContactoView.tsx` (4 canales + grid `1.2fr / 1fr`).
- **Lote C (Transaccional y Verificación RF-60):** `PublicMesaPartesView.tsx`, `PublicQrVerifierView.tsx` y `PublicCredentialVerifierView.tsx` unificados bajo `InstitutionalPageHeader`, `SectionContainer` y tarjetas `bg-white/95 backdrop-blur-sm border-neutral-200/80 rounded-xl shadow-sm`, conservando al 100 % la lógica, validación Zod, `TurnstileField`, `window.print()`, `print:hidden` y todos los `data-testid`.
