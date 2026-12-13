# Implementación — `SDD-2026-023`

## Archivos afectados

| Archivo | Cambio |
|---|---|
| `frontend/modules/landing/services/portal-public.service.ts` | Feed sin fallback ni rellenos; calendario cívico vacío en modo real; `getNoticiaBySlug` → `{ noticia, relacionadas }` |
| `frontend/modules/landing/types/portal-public.types.ts` | `eventosCivicosDisponibles` en lugar de `fromFallback` |
| `frontend/modules/landing/components/CarteleraDigitalSection.tsx` | Carga, error y vacío; aviso urgente de ejemplo solo en mock |
| `frontend/app/(landing)/noticias/page.tsx` | Carga, error y vacío reales |
| `frontend/app/(landing)/noticias/[slug]/page.tsx` | Sin noticia de ejemplo; relacionadas del feed |
| `frontend/app/(landing)/contacto/page.tsx` | Calendario cívico con aviso; formulario remite a la Mesa de partes en modo real |
| `frontend/modules/squads/squad_5_secretaria/services/mesa-partes.service.ts` | Seguimiento: 404 vs. error, sin catálogo de ejemplo ni caché en modo real; sin áreas inventadas |
| `frontend/modules/squads/squad_5_secretaria/components/PublicMesaPartesView.tsx` | Estado de error, código de seguimiento en el comprobante, sin código ni atajos de ejemplo en modo real |
| `frontend/modules/squads/squad_5_secretaria/components/PublicQrVerifierView.tsx` | Tokens de ejemplo solo en mock |
| `frontend/modules/squads/squad_2_asistencia/components/KioscoPorteriaView.tsx` | Carnés de prueba solo en mock |

## Decisiones

- El seguimiento público no devuelve nombre ni documento del solicitante: se muestran como "Protegido (Ley N.° 29733)".
- La autoría de publicaciones es genérica ("Planteles de Aplicación — UNSCH") porque el backend no informa la oficina emisora.
- La imagen institucional `/hero-pabellon.webp` se mantiene solo como recurso visual cuando una noticia no tiene portada.

## Decisiones pendientes del líder

- Endpoint público del calendario cívico (`RF-70`).
- Documentos de menos de 8 dígitos en Mesa de partes: el frontend los rellena con ceros porque el backend exige DNI de 8 dígitos.

## Referencias Git

Base `f9f7d89b` (`sebas`). Sin commit: pendiente de confirmación explícita.
