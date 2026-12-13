# Arquitectura de Dominio, Subdominios, DNS, TLS y CDN (Criterio 10 — ADR-012)

**Fecha:** 21 de noviembre de 2026 · **Rama:** `criterio-zapata` · **Estado:** Especificación y Configuración Verificable para Staging y Producción Institucional (Planteles de Aplicación "Guamán Poma de Ayala" — UNSCH).

---

## 1. Diseño del Espacio de Nombres y Subdominios (`SameSite=Strict`)

Debido a que el Core de Seguridad (`ADR-006`) emite el Refresh Token en una cookie `HttpOnly` con `SameSite=Strict`, `Secure` y `Path=/api/v1/auth`, **el frontend y el backend API deben compartir el mismo dominio registrable (eTLD+1)** en producción y staging:

| Entorno | Subdominio Frontend (Next.js 15 / CDN) | Subdominio Backend API + WebSocket | Dominio Registrable (eTLD+1) |
|---|---|---|---|
| **Producción Institucional** | `https://gpa.unsch.edu.pe` | `https://api.gpa.unsch.edu.pe` | `unsch.edu.pe` |
| **Staging / Pre-Producción** | `https://staging-gpa.unsch.edu.pe` | `https://api-staging-gpa.unsch.edu.pe` | `unsch.edu.pe` |
| **Desarrollo Local** | `http://localhost:3000` | `http://localhost:3001` | `localhost` |

---

## 2. Topología de Red: DNS, TLS 1.3, CDN Edge y Origen Persistente

```mermaid
flowchart LR
    User["Navegador / Kiosco / Móvil"] -->|"HTTPS TLS 1.3 (HSTS)"| CF["Cloudflare DNS + WAF + CDN"]

    subgraph EdgeFrontend["Frontend & Estáticos (Vercel Edge CDN)"]
        Vercel["gpa.unsch.edu.pe<br/>(Next.js 15 App Router + Assets)"]
    end

    subgraph BackendOrigin["Backend Persistente (Railway / VPS Institucional)"]
        API["api.gpa.unsch.edu.pe<br/>(Express REST + WebSocket /api/v1/notifications/ws)"]
    end

    subgraph DataLayer["Persistencia Aislada (Red Privada / TLS)"]
        PG[("PostgreSQL 16 (Supabase/RDS)<br/>Rol: sms_runtime (RLS Activo)")]
        RD[("Redis 7<br/>(Sesiones, Revocación JTI, TenantCacheService)")]
    end

    CF -->|"CNAME cname.vercel-dns.com"| Vercel
    CF -->|"CNAME / A (WebSockets Enabled)"| API
    API -->|"SSL/TLS 5432"| PG
    API -->|"TLS 6379"| RD
```

---

## 3. Registros DNS Canónicos (Zona `unsch.edu.pe`)

Configuración reproducible para el administrador de DNS institucional o Cloudflare DNS:

```dns
; 1. Portal Público e Intranet Escolar (Next.js en Vercel Edge CDN)
gpa.unsch.edu.pe.                 300  IN  CNAME  cname.vercel-dns.com.
staging-gpa.unsch.edu.pe.         300  IN  CNAME  cname.vercel-dns.com.

; 2. API RESTful y Gateway WebSocket Persistente (Node.js)
api.gpa.unsch.edu.pe.             300  IN  CNAME  gpa-core-api.up.railway.app.
api-staging-gpa.unsch.edu.pe.     300  IN  CNAME  gpa-core-api-staging.up.railway.app.

; 3. Políticas de Seguridad de Correo Institucional (Notificaciones RF-76)
gpa.unsch.edu.pe.                 3600 IN  TXT    "v=spf1 include:_spf.google.com ~all"
_dmarc.gpa.unsch.edu.pe.          3600 IN  TXT    "v=DMARC1; p=quarantine; pct=100"
```

---

## 4. Política de CDN y Cabeceras de Seguridad (`vercel.json` y `helmet`)

El repositorio incluye y verifica en la raíz [`vercel.json`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/vercel.json) las cabeceras de seguridad y caché:

1. **Activos Estáticos Inmutables (`/_next/static/*`, imágenes e íconos institucionales):**
   * Servidos desde el Edge CDN con `Cache-Control: public, max-age=31536000, immutable`.
2. **Páginas Públicas del Portal Institucional (`/`, `/noticias`, `/niveles`, `/admision`, `/verificar/[token]`):**
   * Renderizadas y servidas con revalidación rápida y respaldo del `TenantCacheService` en el endpoint público `GET /api/v1/public/portal/:codigoModular` (`TTL = 60s`, invalidado automáticamente al publicar noticias o comunicados).
3. **Rutas Protegidas de Intranet (`/intranet/*`) y API Autenticada (`/api/v1/*`):**
   * **Nunca se cachean en el CDN público** (`Cache-Control: private, no-store, no-cache, must-revalidate`) para proteger datos personales de menores (Ley N.° 29733).
   * En el backend, la caché de agregaciones (`GET /api/v1/analytics/academic/heatmap` y `merit-ranking`) se almacena **exclusivamente en el servidor** mediante `TenantCacheService` bajo la llave aislada `cache:t:{tenantId}:analytics:{key}` y expone la cabecera `X-Cache: HIT | MISS`.

---

## 5. Comandos de Verificación de Dominio, TLS y Cabeceras

```bash
# 1. Verificar resolución DNS de Frontend y API
nslookup gpa.unsch.edu.pe
nslookup api.gpa.unsch.edu.pe

# 2. Verificar certificado TLS 1.3 y cabeceras HSTS / CSP / X-Frame-Options
curl -I https://gpa.unsch.edu.pe

# 3. Verificar salud de la API y estado de caché multi-tenant (HIT/MISS)
curl -i http://localhost:3001/api/v1/health
curl -i http://localhost:3001/api/v1/public/portal/0421599
```
