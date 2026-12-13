# Registro de Implementación — `SDD-2026-005`

## 1. Resumen de lo Implementado

Se evolucionaron las secciones dinámicas de la Zona Pública del Portal Web Institucional (`/`, `/noticias`, `/noticias/[slug]`, `/contacto` — `RF-69`, `RF-70`, `RF-84`, `RF-85`) bajo arquitectura Frontend-First con contrato dual (`API Real` hacia `GET /api/v1/public/portal/:codigoModular` mediante `publicGet` + fallback automático a `portal-public.mock.ts`), respetando estrictamente la identidad visual protegida por `landing-design-guardian` y eliminando los 3 warnings de ESLint en `Home.tsx`.

---

## 2. Archivos Modificados, Creados o Eliminados

| Acción | Ruta real del archivo | Detalle del cambio |
|---|---|---|
| Creado | `frontend/modules/landing/types/portal-public.types.ts` | Contratos `ComunicadoPublico`, `NoticiaPublica`, `GaleriaImagenNoticia`, `EventoCivicoEscolar` y `PublicPortalFeedData`. |
| Creado | `frontend/modules/landing/mocks/portal-public.mock.ts` | Comunicados oficiales UNSCH, noticias con `slug` y galería local (`/hero-pabellon.webp`, `/emblema-unsch-grabado.webp`, `/emblema-unsch.webp`), y calendario cívico escolar de Ayacucho / UNSCH. |
| Creado | `frontend/modules/landing/services/portal-public.service.ts` | Servicio adaptador dual hacia `GET /api/v1/public/portal/0425892` (`publicGet`) con fallback resiliente garantizado. |
| Creado | `frontend/modules/landing/components/PortalPublicDemoSimulator.tsx` | Barra flotante QA en `NODE_ENV === 'development'` para alternar `API Real (Fallback)` vs `Simulación Frontend` y previsualizar comunicados urgentes. |
| Creado | `frontend/modules/landing/components/CarteleraDigitalSection.tsx` | Sección de Cartelera Digital (`RF-69`) con filtros por categoría y modal de lectura íntegra. |
| Modificado | `frontend/app/(landing)/page.tsx` | Integración de `<CarteleraDigitalSection />` al cierre de Inicio (`/`) conservando intactas las 7 secciones previas. |
| Modificado | `frontend/modules/landing/components/Home.tsx` | Eliminación de los 3 imports no utilizados (`Award`, `BookOpen`, `ShieldCheck`) dejando 0 warnings de ESLint en el archivo. |
| Modificado | `frontend/app/(landing)/noticias/page.tsx` | Conexión al servicio dual `getPublicPortalFeed`, enlace a `/noticias/[slug]`, enlace al feed oficial de Facebook y vista rápida en modal. |
| Creado | `frontend/app/(landing)/noticias/[slug]/page.tsx` | Ruta dinámica de detalle de noticia con visor de galería fotográfica institucional y botón *"Ver publicación en Facebook oficial"* (`RF-84`, `RF-85`). |
| Modificado | `frontend/app/(landing)/contacto/page.tsx` | Inclusión del bloque interactivo de **Calendario Cívico y Días No Lectivos (`RF-70`)** filtrable por mes y nivel educativo. |

---

## 3. Decisiones Técnicas y Notas de Integración

- Todas las imágenes de portada y galería emplean activos reales existentes en `frontend/public/` (`/hero-pabellon.webp`, `/emblema-unsch-grabado.webp`, `/emblema-unsch.webp`) para garantizar 0 enlaces rotos.
- En modo `API Real`, si el backend aún no cuenta con comunicados o noticias sembradas en PostgreSQL para el código modular `0425892`, `getPublicPortalFeed` retorna de forma transparente el catálogo institucional para que el portal público nunca muestre secciones vacías.

---

## 4. Referencias Git y Recuperación

| Campo | Valor observado |
|---|---|
| **Rama** | `dev` |
| **Commit previo (base)** | `b28e9b51` |
| **Commit del cambio** | Pendiente de commit local en `dev` |
| **Comando de comparación** | `git diff b28e9b51 -- frontend/app/(landing)/ frontend/modules/landing/` |
| **Comando de reversión segura** | `git restore --source b28e9b51 -- frontend/app/(landing)/page.tsx frontend/app/(landing)/noticias/page.tsx frontend/app/(landing)/contacto/page.tsx frontend/modules/landing/components/Home.tsx` |
