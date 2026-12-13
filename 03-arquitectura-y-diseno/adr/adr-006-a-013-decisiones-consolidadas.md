# ADR-006..013 — Decisiones Técnicas Transversales Consolidadas (Seguridad, Tiempo Real, Offline, Cifrado, PDF, Observabilidad, Despliegue y SLA Kiosco)

**Estado:** Aceptado (Consolidado para cierre de los 16 Criterios del Trabajo Final)  
**Fecha:** 2026-11-21  
**Rama:** `criterio-zapata`  
**Formaliza:** Decisiones D-06, D-07, D-15, D-17, D-19 y criterios arquitectónicos 3, 8, 9, 10 y 11.

---

## 1. ADR-006: Librería JWT, Claims y Tokens por Audiencia (`D-06`, `D-07`)
* **Decisión:** El backend común (`backend/src/config/jwt.ts` y `middlewares/auth.middleware.ts`) utiliza `jsonwebtoken` con algoritmo HS256, `iss: 'sms-unsch'`, `aud: 'sms-core'`, access token de 15 minutos con claims `{ sub, tenant_id, sid, jti, authz_version, roles }` y refresh token rotativo de 7 días en cookie `HttpOnly` (`SameSite=Strict`, `Path=/api/v1/auth`). El servicio independiente M8 (`backend/squad_3_calificaciones`) valida tokens con `jose`.
* **Verificación:** `backend/tests/jwt-claims.test.cjs` y `backend/tests/core.test.cjs`.

## 2. ADR-007: Transporte en Tiempo Real (WebSockets Nativos `ws` + Redis Pub/Sub)
* **Decisión:** Se adopta la librería nativa `ws` (`backend/src/services/realtime.service.ts`) acoplada a `NotificationService` y Redis Pub/Sub en lugar de Socket.IO pesado. Cada conexión WebSocket autentica el JWT al abrir el canal y se suscribe exclusivamente al canal de su `tenant_id` y `usuario_id`, impidiendo fugas de eventos entre instituciones.

## 3. ADR-008: Sincronización Offline-First del Kiosco y Protección de Datos (`D-15`, `RF-25`)
* **Decisión:** Para cumplir la Ley N.° 29733 en terminales de portería desconectados, la cola local del navegador (`sms_porteria_offline_queue_v1`) almacena únicamente el token opaco del carné (`codigoQrToken`), el nombre visible de verificación rápida, la fecha y la hora de marcación. **Nunca se almacena el DNI ni datos sensibles desencriptados en `localStorage` o `IndexedDB`**. Al recuperar red, el lote se sincroniza de forma idempotente vía `POST /api/v1/attendance/sync-batch` con `ON CONFLICT (matricula_id, fecha) DO UPDATE`.

## 4. ADR-009: Cifrado de Datos Sensibles de Menores e Índice Ciego (`RF-68`, Ley N.° 29733)
* **Decisión:** Implementado en `backend/src/core/identity-crypto.ts`. Los números de documento (`DNI`, `CE`, `PASAPORTE`) se cifran en la aplicación con **AES-256-GCM** (`ENCRYPTION_MASTER_KEY` + soporte de rotación de claves `ENCRYPTION_KEYS_JSON`) antes de guardarse en `personas.documento_cifrado`. Las búsquedas exactas se realizan mediante índice ciego **HMAC-SHA256** (`personas.documento_hash`) y las vistas generales solo exponen `documento_ultimos4`.

## 5. ADR-010: Motor PDF Vectorial y Sello Criptográfico SHA-256 (`D-17`, `RF-59`, `RF-60`, `RF-67`)
* **Decisión:** Se utiliza `pdfkit` (`^0.17.2` en `backend/package.json`) para la exportación vectorial de reportes y auditoría, combinado con instantáneas JSONB firmadas con `crypto.createHash('sha256')` y tokens de 64 caracteres vinculados al tenant (`generateTenantBoundToken` en `backend/src/routes/documents.routes.ts`). La verificación pública (`GET /api/v1/public/verify/:token`) extrae el UUID del tenant desde los primeros 32 caracteres hexadecimales del token para activar RLS sin requerir sesión.

## 6. ADR-011: Observabilidad, Logs Sin PII y Caché Multi-Tenant (`Criterios 8 y 11`)
* **Decisión:**
  1. **Logs HTTP sin PII:** `morgan` se configura en `backend/src/app.ts` con formato `:method :status :response-time ms - :res[content-length]`, omitiendo la URL completa para no registrar tokens de activación ni parámetros de búsqueda con DNI en logs de texto.
  2. **Caché Multi-Tenant Medida:** `TenantCacheService` (`backend/src/core/cache/cache.service.ts`) encapsula lecturas frecuentes con prefijo obligatorio `cache:t:{tenantId}:{namespace}:{key}`, TTL por dominio, invalidación automática en mutaciones (`grades/batch`, `portal/announcements`, `portal/news`), cabecera HTTP `X-Cache: HIT | MISS` y endpoint de telemetría `GET /api/v1/analytics/cache/stats`.

## 7. ADR-012: Topología de Despliegue, Dominio, DNS y CDN (`D-19`, `Criterio 10`)
* **Decisión:**
  * **Frontend y CDN Edge:** Desplegado en Vercel Edge Network (`vercel.json` con cabeceras HSTS, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`) bajo el subdominio institucional `gpa.unsch.edu.pe` (o `staging-gpa.unsch.edu.pe`).
  * **Backend API + WebSocket:** Servicio Node.js persistente bajo `api.gpa.unsch.edu.pe` detrás de Cloudflare DNS/TLS 1.3 con conexión TLS a PostgreSQL 16 (Supabase/RDS con pool `sms_runtime` sin `BYPASSRLS`) y Redis 7. Detalle completo en [`docs/deployment/dominio-dns-cdn.md`](../../06-cloud-despliegue-y-operaciones/despliegue/dominio-dns-cdn.md).

## 8. ADR-013: Conciliación del SLA de Latencia del Kiosco de Portería (`RNF-03` vs Resumen Squad 2)
* **Decisión:** El catálogo oficial de Requisitos No Funcionales (`RNF-03`) exige una respuesta de marcación en kiosco **≤ 300 ms** en el percentil 95, mientras que la meta interna de ingeniería del Squad 2 apunta a **< 200 ms**. Se adopta **p95 < 300 ms** como umbral contractual bloqueante en las pruebas de carga `k6` (`tests/k6/load-test-16-criterios.js`) y **< 200 ms** como objetivo de telemetría óptima en la interfaz del kiosco (`AsistenciaModuleView.tsx`).
