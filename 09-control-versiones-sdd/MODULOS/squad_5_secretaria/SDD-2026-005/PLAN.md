# Plan Técnico de Implementación — `SDD-2026-005`

## 1. Estrategia Técnica (Cómo se realizará)

- **Contrato Dual y Resiliencia (`portal-public.types.ts`, `portal-public.mock.ts`, `portal-public.service.ts`):**
  - En modo `API Real`, `getPublicPortalFeed()` consulta `GET /api/v1/public/portal/0425892` usando `publicGet` de `frontend/modules/shared/api/client.ts`. Si el backend devuelve listas vacías o ocurre un error de conexión, retorna de forma transparente el dataset institucional de `portal-public.mock.ts` para que el portal público nunca luzca vacío.
- **Integración Visual Respetando `landing-design-guardian`:**
  - En `/` (`frontend/app/(landing)/page.tsx`), se añade `<CarteleraDigitalSection />` respetando las clases `.bbd-*`, paleta borgoña `#4F000B`, marfil `#FAF7F3` y dorado `#AF8846`.
  - En `frontend/modules/landing/components/Home.tsx`, se eliminan los 3 imports sin uso (`Award`, `BookOpen`, `ShieldCheck`).
  - En `/noticias` y `/noticias/[slug]`, se enlazan las tarjetas tanto al modal de lectura rápida como a la ruta dedicada `/noticias/[slug]` con galería interactiva y enlace externo a Facebook oficial (`RF-85`).
  - En `/contacto`, se incorpora la sección de **Calendario Cívico y Días No Lectivos (`RF-70`)** con filtros por mes y por nivel educativo.

---

## 2. Dependencias e Impacto Cruzado

- **Depende de:** `frontend/modules/shared/api/client.ts` (`publicGet`), `frontend/components/ui/*`, `lucide-react`, `framer-motion`.
- **Impacta a:** `frontend/app/(landing)/{page.tsx,noticias/page.tsx,noticias/[slug]/page.tsx,contacto/page.tsx}` y `frontend/modules/landing/`.

---

## 3. Riesgos y Mitigación

| Riesgo | Probabilidad / Impacto | Mitigación |
|---|---|---|
| Imágenes externas rotas en galería de noticias | Media / Media | Utilizar exclusivamente activos locales verificados en `frontend/public/` (`/hero-pabellon.webp`, `/emblema-unsch-grabado.webp`, `/emblema-unsch.webp`). |
| Alteración de estilos base del landing | Baja / Alta | Mantener intactos `Navbar.tsx`, `Footer.tsx` y las 7 secciones de `app/(landing)/page.tsx`. |

---

## 4. Plan de Pruebas Previsto

- `cd frontend && npx tsc --noEmit`
- `cd frontend && npm run lint`
- `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend`

---

## 5. Estrategia de Reversión en Git (Obligatoria)

- **Commit base antes del cambio:** `b28e9b51` (rama `dev`)
- **Reversión no destructiva recomendada:**
  - `git restore --source b28e9b51 -- frontend/app/(landing)/page.tsx frontend/app/(landing)/noticias/page.tsx frontend/app/(landing)/contacto/page.tsx frontend/modules/landing/components/Home.tsx`
