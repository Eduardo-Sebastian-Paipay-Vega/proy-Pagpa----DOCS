# 01. Evaluación Frontend Cloudflare — school-management-system

> **Rama:** `cloudflare` · **Fecha:** 2026-11-23 · **Fase:** 2 (`/cl-flare #crear`)
> **Restricción:** sistema 100 % nativo en Cloudflare (sin Vercel, sin servidores externos).
> **Skills oficiales consultadas:** `/nextjs-on-cloudflare`, `/frameworks-on-cloudflare`, `/web-perf`, `/cloudflare`.

## 0. Evidencia del frontend actual (auditoría Fase 1)

| Hecho verificado | Fuente | Impacto en Cloudflare |
| :--- | :--- | :--- |
| Next.js `^15.5.0`, React 19, App Router | `frontend/package.json` | Requiere runtime Workers (vinext u OpenNext); no es un sitio estático puro. |
| 73 `page.tsx`; 12 son `async` (Server Components con datos) | `find frontend/app` | Hay SSR real → no basta con exportación estática. |
| 0 `route.ts`, 0 `middleware.ts`, 0 server actions | `find`/`grep` | Superficie de servidor Next reducida: facilita la compatibilidad con vinext. |
| Rutas dinámicas: `noticias/[slug]`, `verificar/[token]`, `verificar/credencial/[codigo]`, `analitica/estudiante/[id]/360` | `frontend/app` | SSR bajo demanda (no `generateStaticParams` obligatorio). |
| `rewrites()` `/api/v1/:path*` → `http://127.0.0.1:3001` | `frontend/next.config.mjs` | Se reemplaza por **ruta de Worker en el mismo hostname** (ver 00). |
| `redirects()` permanentes (4) | `next.config.mjs` | Se conservan en vinext o se mueven a reglas de redirección de zona. |
| `images.formats: avif/webp` (`next/image`) | `next.config.mjs` | Requiere loader de imágenes compatible con Workers → Cloudflare Images. |
| Kiosco offline-first con IndexedDB | `frontend/modules/squads/squad_2_asistencia/utils/kiosk-offline-queue.ts` | Lógica 100 % cliente: no depende del hosting; sí del endpoint `sync-batch`. |
| Cabeceras de seguridad en `vercel.json` | `vercel.json` | Migran a `_headers` (Static Assets) o a cabeceras del Worker. |
| Portal público (9 rutas) definido en `.claude/landing-design/scope.json` | `scope.json` | Rutas candidatas a caché agresiva / Early Hints / Web Analytics. |

---

## 1. Tecnologías evaluadas

### Cloudflare Workers Static Assets (+ Worker SSR con vinext)

* **Estado de Decisión:** SELECCIONADA
* **Skill Oficial Consultada:** `/nextjs-on-cloudflare`, `/frameworks-on-cloudflare`
* **Descripción Técnica:** Un Worker sirve los assets estáticos (`assets.directory`) desde la red de Cloudflare sin coste de CPU y ejecuta el SSR/RSC del framework en el mismo Worker. vinext reimplementa la API de Next.js sobre Vite con integración nativa con workerd y bindings.
* **Caso de Uso en el Sistema:** hospedar `frontend/` completo (landing pública + intranet de 5 squads) como Worker `sms-web`, sustituyendo a Vercel.
* **Justificación de Ingeniería:** es el destino recomendado por la skill oficial para Next.js nuevo/migrado ("Use vinext rather than OpenNext"). El frontend no tiene route handlers, middleware ni server actions, lo que reduce el riesgo de incompatibilidad. Un solo Worker con assets evita duplicar despliegues (Pages + Functions).
* **Parámetros y Límites:** bundle ≤ 64 MiB sin comprimir; arranque ≤ 1 s; 128 MB de memoria por isolate; CPU por request configurable hasta 5 min (plan Paid). Las peticiones a assets estáticos no consumen CPU de Worker.
* **Cómo se Implementaría:** seguir el skill upstream `migrate-to-vinext` (`npx skills add cloudflare/vinext`) **ejecutando primero su chequeo de compatibilidad**. `frontend/wrangler.jsonc` con `main`, `assets: { directory, binding: "ASSETS" }`, `compatibility_flags: ["nodejs_compat"]`. Plan B documentado: OpenNext (`@opennextjs/cloudflare`) si el chequeo de vinext reporta una API no soportada que no se pueda sustituir.

### Cloudflare Pages

* **Estado de Decisión:** DESCARTADA
* **Skill Oficial Consultada:** `/frameworks-on-cloudflare`, `/cloudflare`
* **Descripción Técnica:** plataforma de sitios estáticos + Pages Functions.
* **Caso de Uso en el Sistema:** no se usa; Workers Static Assets cubre el mismo caso con SSR, bindings y observabilidad unificados.
* **Justificación de Ingeniería:** la guía oficial de Next.js en Cloudflare apunta a Workers (vinext/OpenNext). Pages obligaría a separar SSR en Functions y no aporta nada que Static Assets no tenga (previews también existen en Workers mediante versiones).
* **Parámetros y Límites:** N/A.
* **Cómo se Implementaría:** N/A (solo si en el futuro se publicara una landing 100 % estática independiente).

### Early Hints (HTTP 103)

* **Estado de Decisión:** SELECCIONADA
* **Skill Oficial Consultada:** `/web-perf`
* **Descripción Técnica:** Cloudflare cachea cabeceras `Link: rel=preload/preconnect` y emite un 103 antes de la respuesta final.
* **Caso de Uso en el Sistema:** rutas públicas de `scope.json` (`/`, `/niveles`, `/admision`, `/noticias`…) para precargar fuentes, CSS crítico e imagen hero.
* **Justificación de Ingeniería:** mejora LCP en conexiones móviles de Ayacucho sin cambiar código; coste cero.
* **Parámetros y Límites:** solo aplica a respuestas HTML con cabeceras `Link`; se activa por zona.
* **Cómo se Implementaría:** activar *Speed → Optimization → Early Hints* en la zona y emitir `Link` desde `_headers`/layout de la landing.

### Zaraz

* **Estado de Decisión:** DESCARTADA
* **Skill Oficial Consultada:** `/web-perf`, `/cloudflare`
* **Descripción Técnica:** gestor de etiquetas de terceros ejecutado en el edge.
* **Caso de Uso en el Sistema:** el sistema no carga etiquetas de marketing ni píxeles de terceros.
* **Justificación de Ingeniería:** añadir terceros contradice la minimización de datos de la Ley 29733 en una intranet con datos de menores. Sin tags que optimizar, Zaraz no aporta valor.
* **Parámetros y Límites:** N/A.
* **Cómo se Implementaría:** N/A.

### Web Analytics / RUM

* **Estado de Decisión:** SELECCIONADA (solo portal público)
* **Skill Oficial Consultada:** `/web-perf`
* **Descripción Técnica:** analítica sin cookies con métricas Core Web Vitals reales.
* **Caso de Uso en el Sistema:** medir LCP/INP/CLS del portal institucional (RF-71). La intranet queda **excluida** para no registrar navegación de usuarios autenticados.
* **Justificación de Ingeniería:** sin cookies ni fingerprinting → compatible con Ley 29733; reemplaza Vercel Analytics.
* **Parámetros y Límites:** muestreo de RUM; datos agregados en el dashboard.
* **Cómo se Implementaría:** beacon JS solo en `frontend/app/(landing)/layout.tsx` (o regla de zona limitada a rutas públicas).

### Speed Brain

* **Estado de Decisión:** SELECCIONADA
* **Skill Oficial Consultada:** `/web-perf`
* **Descripción Técnica:** prefetch especulativo de navegaciones mediante Speculation Rules.
* **Caso de Uso en el Sistema:** navegación del portal público.
* **Justificación de Ingeniería:** solo prefetch de GET same-origin; sin efecto en APIs. Se desactiva para `/intranet/*` si interfiere con métricas de sesión.
* **Parámetros y Límites:** depende del soporte del navegador (Chromium).
* **Cómo se Implementaría:** activar en la zona; verificar con `/web-perf` que no se hagan prefetch de rutas con sesión.

### Page Shield

* **Estado de Decisión:** SELECCIONADA
* **Skill Oficial Consultada:** `/cloudflare`
* **Descripción Técnica:** monitor de scripts cliente y conexiones salientes (detección de skimming / supply chain).
* **Caso de Uso en el Sistema:** vigilar que la intranet (notas, datos de menores) no ejecute scripts inesperados.
* **Justificación de Ingeniería:** defensa en profundidad complementaria a CSP; el monitor de scripts está disponible en todos los planes (alertas avanzadas dependen del plan).
* **Parámetros y Límites:** funcionalidades de políticas y alertas varían por plan — **verificar en el dashboard antes de prometer alertas**.
* **Cómo se Implementaría:** activar en *Security → Page Shield*; añadir `Content-Security-Policy-Report-Only` en `_headers` como paso previo a CSP estricta.

### Scrape Shield (Email Obfuscation + Hotlink Protection)

* **Estado de Decisión:** SELECCIONADA
* **Skill Oficial Consultada:** `/cloudflare`
* **Descripción Técnica:** ofuscación de correos en HTML y bloqueo de hotlinking de imágenes.
* **Caso de Uso en el Sistema:** correos de contacto del portal (`/contacto`) y galería de noticias servida desde el bucket R2 público.
* **Justificación de Ingeniería:** reduce spam y consumo de ancho de banda ajeno; coste cero.
* **Parámetros y Límites:** Hotlink Protection aplica por extensiones de imagen en la zona.
* **Cómo se Implementaría:** toggles de zona; excluir el dominio propio de medios.

### Cloudflare Images (transformaciones)

* **Estado de Decisión:** SELECCIONADA
* **Skill Oficial Consultada:** `/nextjs-on-cloudflare`, `/web-perf`
* **Descripción Técnica:** redimensionado y conversión AVIF/WebP en el edge, sobre imágenes de R2, vía binding `IMAGES` o URL `/cdn-cgi/image/`.
* **Caso de Uso en el Sistema:** `next/image` del portal (noticias, galería, testimonios) y miniaturas de fotos de credenciales (privadas, tras autorización del Worker).
* **Justificación de Ingeniería:** sustituye la optimización de imágenes de Vercel; mantiene `formats: ['image/avif','image/webp']`.
* **Parámetros y Límites:** facturación por transformaciones únicas; verificar soporte del loader en vinext durante el chequeo de compatibilidad.
* **Cómo se Implementaría:** binding `"images": { "binding": "IMAGES" }` y loader personalizado de `next/image` que apunte a `/cdn-cgi/image/...` sobre el bucket público.

### RealtimeKit / WebRTC (Calls)

* **Estado de Decisión:** DESCARTADA
* **Skill Oficial Consultada:** `/cloudflare`
* **Descripción Técnica:** SDK de audio/video en tiempo real.
* **Caso de Uso en el Sistema:** ningún RF pide videollamadas (ver `limites_y_alcance_proyecto.md`). El tiempo real del sistema es de **notificaciones y planilla colaborativa**, resuelto con Durable Objects (02).
* **Justificación de Ingeniería:** fuera de alcance; añadir medios en vivo crea superficie de datos personales sin requisito.
* **Parámetros y Límites:** N/A.
* **Cómo se Implementaría:** N/A.

---

## 2. Decisiones derivadas para el frontend

1. **Mismo hostname para web y API**: `sms-web` reenvía `/api/v1/*` (incluido el upgrade WebSocket) a `sms-api` mediante **Service Binding** `API` antes de entrar al router de Next. Cookies `HttpOnly` first-party, sin CORS, sin depender de la precedencia entre rutas y Custom Domains, y el `rewrite` a `127.0.0.1:3001` desaparece.
2. **`vercel.json` → `frontend/public/_headers`** con las mismas cabeceras + `Strict-Transport-Security` y CSP report-only.
3. **Variables `NEXT_PUBLIC_*`** se resuelven en build; las privadas como `vars`/secrets del Worker.
4. **Riesgo principal:** paridad de vinext con Next 15.5 (RSC, `next/image`, `redirects`). Mitigación: chequeo de compatibilidad del skill upstream como **compuerta** de la Etapa 4 del Plan Maestro, con OpenNext como plan B.
