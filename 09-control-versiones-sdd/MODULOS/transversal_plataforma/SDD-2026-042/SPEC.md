# Especificación del Cambio — `SDD-2026-042`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-042` |
| **Versión objetivo / asociada** | Sin liberar (`PATCH`: corrección de privacidad/indexabilidad compatible) |
| **Módulo real** | `transversal_plataforma` (Worker `sms-web` + metadatos App Router) |
| **Squad / Responsable** | Transversal / Agente (Claude Code) por encargo del equipo |
| **RF / RNF / CU vinculados** | RF-60 (verificador público QR), RF-71 (portal web), RF-72/RF-73 (Ley N.° 29733), CU de Mesa de Partes pública |
| **Rama Git de trabajo** | `dev` |
| **Fecha de creación** | 2026-11-27 |
| **Estado** | Verificado (CA-03 en Cloudflare pendiente) |
| **Registro urgente posterior** | No |

---

## 2. Problema o Necesidad (Por qué se modifica)

Auditoría SEO `/busqueda` (modos 01–03, solo lectura, 2026-11-27) — Fase 1 autorizada por el usuario:

- **SEO-SEC-001 (Crítica):** `/verificar/[token]`, `/verificar/credencial/[codigo]` y `/tramites/consulta` muestran nombre del estudiante, DNI enmascarado y calificaciones (`PublicQrVerifierView.tsx`) sin `noindex`. En producción el Worker sólo emite `X-Robots-Tag` cuando `APP_ENV !== 'production'`, por lo que esas URL (que circulan impresas en QR) son indexables. El token viaja en la URL y la política `strict-origin-when-cross-origin` no impide su filtración a terceros del mismo origen.
- **SEO-SEC-002 (Alta):** `/intranet/*`, `/kiosco`, `/login`, `/activar-cuenta`, `/activar-apoderado`, `/recuperar-clave` y `/restablecer-clave` no declaran `noindex` en producción; dependen solo de la autenticación.

---

## 3. Objetivo y Alcance (Qué cambiará)

- **Objetivo:** que ninguna ruta privada, de autoservicio o de verificación con datos personales sea indexable en ningún entorno, con doble capa (metadatos HTML + cabecera HTTP).
- **Dentro del alcance:**
  - Fuente única de prefijos no indexables para el Worker.
  - `robots` en metadatos: layout `(intranet)`, `/kiosco`, nuevos layouts `verificar/` y `tramites/`.
  - `/login`: `noindex, follow` (decisión por defecto; pendiente de confirmación del usuario).
  - Worker: `X-Robots-Tag: noindex, nofollow` en prefijos privados y en `/api/v1/*`; `Referrer-Policy: no-referrer` en rutas con token.
- **Fuera del alcance (fases posteriores del plan SEO):**
  - Soft-404 de `/noticias/[slug]` (SEO-BE-001): requiere convertir la página a componente servidor (Fase 2, SEO-FE-001).
  - `robots.txt`, `sitemap.xml`, canonical, Open Graph, JSON-LD (Fase 2).
  - Cambios de UI, de autenticación, RBAC o contratos de API.

---

## 4. Archivos Reales Afectados

| Capa | Ruta real del archivo | Tipo de cambio |
|---|---|---|
| Frontend | `frontend/lib/seo/indexing-rules.ts` | Crear (reglas sin dependencias, usadas por el Worker) |
| Frontend | `frontend/lib/seo/noindex-metadata.ts` | Crear (constantes `Metadata` reutilizables) |
| Frontend | `frontend/app/(intranet)/layout.tsx` | Modificar (export `metadata.robots`) |
| Frontend | `frontend/app/(intranet)/login/page.tsx` | Modificar (`robots: noindex, follow`) |
| Frontend | `frontend/app/kiosco/page.tsx` | Modificar (`robots`) |
| Frontend | `frontend/app/(landing)/verificar/layout.tsx` | Crear |
| Frontend | `frontend/app/(landing)/tramites/layout.tsx` | Crear |
| Frontend (Worker) | `frontend/worker/index.ts` | Modificar (cabeceras por ruta) |

---

## 5. Requisitos y Criterios de Aceptación

1. **CA-01:** El HTML de `/verificar`, `/verificar/<token>`, `/verificar/credencial/<codigo>` y `/tramites/consulta` contiene `<meta name="robots" content="noindex, nofollow">` y `<meta name="referrer" content="no-referrer">`.
2. **CA-02:** El HTML de `/intranet/*`, `/kiosco`, `/activar-*`, `/recuperar-clave`, `/restablecer-clave` contiene `noindex, nofollow`; `/login` contiene `noindex, follow`.
3. **CA-03:** El Worker responde `X-Robots-Tag: noindex, nofollow` en esos prefijos y en `/api/v1/*` también con `APP_ENV=production`, y `Referrer-Policy: no-referrer` en rutas con token.
4. **CA-04:** Las páginas públicas del landing (`/`, `/niveles`, …) **no** reciben `noindex` (sin regresión de indexación).
5. **Calidad técnica obligatoria:** `npm run lint`, `npm run build`, auditor PrimeReact y `tsc -p tsconfig.worker.json` sin errores.
