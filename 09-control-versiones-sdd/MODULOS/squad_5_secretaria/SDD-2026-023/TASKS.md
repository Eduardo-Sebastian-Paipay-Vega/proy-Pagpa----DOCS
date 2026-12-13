# Tareas — `SDD-2026-023`

- [x] `portal-public.service.ts`: feed sin fallback ni rellenos; calendario cívico vacío en modo real; `getNoticiaBySlug` devuelve noticia y relacionadas del mismo feed.
- [x] `portal-public.types.ts`: `eventosCivicosDisponibles` reemplaza `fromFallback`.
- [x] `CarteleraDigitalSection.tsx`: estado inicial vacío, carga, error y vacío; aviso urgente de ejemplo solo en modo mock.
- [x] `app/(landing)/noticias/page.tsx` y `noticias/[slug]/page.tsx`: sin noticias de ejemplo; carga, error, no encontrada y relacionadas reales.
- [x] `app/(landing)/contacto/page.tsx`: calendario cívico vacío con aviso; formulario sin expediente inventado (enlace a Mesa de partes).
- [x] `mesa-partes.service.ts`: seguimiento sin catálogo de ejemplo ni caché en modo real; 404 vs. error; sin áreas inventadas.
- [x] `PublicMesaPartesView.tsx`: código vacío al inicio, estado de error, código de seguimiento en el comprobante, atajos solo en mock.
- [x] `PublicQrVerifierView.tsx` y `KioscoPorteriaView.tsx`: atajos de ejemplo solo en mock.
- [x] Verificación (`TESTING.md`).
- [ ] Round-trip real de Mesa de partes (registrar → seguir) contra BD aislada.
- [ ] Commit (solo con confirmación del líder).
