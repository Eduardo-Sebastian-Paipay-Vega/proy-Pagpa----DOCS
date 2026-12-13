# 05. Evaluación Integraciones y Seguridad Cloudflare — school-management-system

> **Rama:** `cloudflare` · **Fecha:** 2026-11-23 · **Fase:** 2 (`/cl-flare #crear`)
> **Skills oficiales consultadas:** `/turnstile-spin`, `/cloudflare-email-service`, `/cloudflare-one`, `/cloudflare-one-migrations`, `/workers-best-practices`.

## 0. Evidencia actual

| Hecho | Fuente | Destino |
| :--- | :--- | :--- |
| Correos transaccionales por SMTP (`nodemailer`): activación, recuperación, apoderados, notificaciones | `mail.service.ts` | Email Sending |
| Outbox `envios_correo` + `fn_tenants_correo_pendiente` | `db-schema.json`, `notifications.service.ts` | Queue `sms-mail` + DLQ |
| Importaciones masivas (`importaciones_nomina`, `importaciones_notas`) síncronas | `user-import.service.ts` | Queue `sms-jobs` |
| Exportación SIAGIE (`exportaciones_siagie`), libretas (RF-59), cuadros de mérito | `db-schema.json`, `documents.routes.ts` | Workflows |
| Formularios públicos sin desafío anti-bot: login, recuperar/restablecer clave, activar cuenta/apoderado, contacto, verificador QR | `scope.json`, rutas `(landing)` e `(intranet)` | Turnstile |
| Plano de control de tenants (`fn_operador_*`, `tenant-control.service.ts`) | backend | Zero Trust Access |

---

## 1. Tecnologías evaluadas

### Cloudflare Turnstile (`siteverify`)

* **Estado de Decisión:** SELECCIONADA
* **Skill Oficial Consultada:** `/turnstile-spin`
* **Descripción Técnica:** desafío anti-bot sin CAPTCHA visual; el token del cliente se valida en servidor contra `siteverify`.
* **Caso de Uso en el Sistema:** `/login`, `/recuperar-clave`, `/restablecer-clave`, `/activar-cuenta`, `/activar-apoderado`, `/contacto` y `/verificar/*` (verificador público RF-60, sin autenticación).
* **Justificación de Ingeniería:** frena credential stuffing y enumeración de códigos antes de llegar a `AuthGuard`; sin cookies de rastreo (Ley 29733). La validación **solo cuenta si se hace en el Worker**; el widget por sí solo no protege.
* **Parámetros y Límites:** token de un solo uso, caduca a los 300 s; validar `hostname` y `action`.
* **Cómo se Implementaría:** widget en los formularios (`NEXT_PUBLIC_TURNSTILE_SITE_KEY` como `var`); middleware Hono `requireTurnstile(action)` que llama a `https://challenges.cloudflare.com/turnstile/v0/siteverify` con `TURNSTILE_SECRET_KEY` (**`wrangler secret put`**) e `idempotency_key`. Seguir el flujo de `/turnstile-spin` en la Etapa 4.

### Cloudflare Queues (+ Dead Letter Queue)

* **Estado de Decisión:** SELECCIONADA
* **Skill Oficial Consultada:** `/workers-best-practices`
* **Descripción Técnica:** colas con entrega al menos una vez, reintentos, lotes y DLQ, consumidas por un Worker.
* **Caso de Uso en el Sistema:**
  | Cola | Productor | Consumidor | DLQ |
  | :--- | :--- | :--- | :--- |
  | `sms-mail` | inserción en `envios_correo` | envío por Email Sending, marca `enviado_en` | `sms-mail-dlq` |
  | `sms-jobs` | importaciones de nómina/notas, recálculo de tablas resumen | procesa por fragmentos ≤ 100 parámetros | `sms-jobs-dlq` |
* **Justificación de Ingeniería:** saca de la request trabajos que hoy pueden superar 30 s o el límite de un `batch()` D1; reintentos automáticos sin cron casero. Los consumidores son **idempotentes** (clave de negocio en cada mensaje) porque la entrega es al menos una vez.
* **Parámetros y Límites:** mensaje ≤ 128 KB (se envía la clave R2/ID, no el archivo); `max_retries` 5; `max_batch_size` 10 para correo.
* **Cómo se Implementaría:** `wrangler queues create sms-mail` (+ `-dlq`, `sms-jobs`, `sms-jobs-dlq`); `queues.producers` y `queues.consumers` en `backend/wrangler.jsonc`; handler `queue(batch, env, ctx)` en `sms-api`.

### Cloudflare Workflows

* **Estado de Decisión:** SELECCIONADA
* **Skill Oficial Consultada:** `/workers-best-practices` (enlace *Rules of Workflows*)
* **Descripción Técnica:** orquestación durable por pasos con reintentos y reanudación.
* **Caso de Uso en el Sistema:**
  1. `LibretasWorkflow` — generación de libretas PDF por sección (RF-59): un paso por estudiante, PDF a `sms-private`, registro en `documentos_emitidos`.
  2. `SiagieExportWorkflow` — exportación SIAGIE por periodo.
  3. `BackupWorkflow` — (cron diario) exportación de `sms-core`/`sms-audit` a `sms-backups` y archivado anual de auditoría.
* **Justificación de Ingeniería:** procesos largos y reanudables que exceden una request; cada paso es pequeño y reintentable sin regenerar lo ya hecho.
* **Parámetros y Límites:** el estado entre pasos debe ser serializable y pequeño (pasar claves R2, no PDFs); pasos deterministas según las *Rules of Workflows*.
* **Cómo se Implementaría:** `"workflows": [{ "name": "libretas", "binding": "LIBRETAS_WF", "class_name": "LibretasWorkflow" }, …]`. `BackupWorkflow` usa la API REST de export de D1 con un token de alcance mínimo (`D1:Edit` solo sobre esas bases) guardado como secreto.

### Email Sending (Cloudflare Email Service)

* **Estado de Decisión:** SELECCIONADA
* **Skill Oficial Consultada:** `/cloudflare-email-service`
* **Descripción Técnica:** envío de correo transaccional desde Workers mediante binding, con dominio verificado en Cloudflare (SPF/DKIM/DMARC).
* **Caso de Uso en el Sistema:** reemplaza `nodemailer`/SMTP en `sendAccessLink`, `sendGuardianLink` y `sendNotificationEmail`.
* **Justificación de Ingeniería:** elimina el proveedor SMTP externo y su contraseña; mantiene el contenido actual de los mensajes.
* **Parámetros y Límites:** requiere que el dominio remitente esté en Cloudflare y verificado; cuotas de envío según plan — **verificar en el dashboard antes de la Etapa 5** y respetar el envío por cola.
* **Cómo se Implementaría:** `"send_email": [{ "name": "MAILER" }]`; `SMTP_FROM` → `var` `MAIL_FROM`; seguir `/cloudflare-email-service` para registros DNS.

### Email Routing

* **Estado de Decisión:** SELECCIONADA
* **Skill Oficial Consultada:** `/cloudflare-email-service`
* **Descripción Técnica:** recepción de correo en el dominio y reenvío a buzones verificados o a un Email Worker.
* **Caso de Uso en el Sistema:** `contacto@`, `mesadepartes@` y `no-reply@` (rebotes) del dominio institucional, reenviados a los buzones oficiales de la UNSCH.
* **Justificación de Ingeniería:** evita un servidor de correo propio; da direcciones del dominio sin coste.
* **Parámetros y Límites:** solo reenvía a destinos verificados; no es buzón de almacenamiento.
* **Cómo se Implementaría:** *Email → Email Routing*, reglas por dirección; la ingestión automática de expedientes por correo queda fuera de alcance salvo RF nuevo.

### Cloudflare Tunnel (`cloudflared`)

* **Estado de Decisión:** DESCARTADA
* **Skill Oficial Consultada:** `/cloudflare-one`
* **Descripción Técnica:** conecta orígenes privados a Cloudflare sin abrir puertos.
* **Caso de Uso en el Sistema:** la arquitectura objetivo **no tiene origen** (todo es Workers/D1/R2).
* **Justificación de Ingeniería:** solo tendría sentido de forma temporal para leer el PostgreSQL actual durante la migración, que se resuelve con un volcado puntual (03 §4).
* **Parámetros y Límites:** N/A.
* **Cómo se Implementaría:** N/A.

### AI Gateway

* **Estado de Decisión:** DESCARTADA
* **Skill Oficial Consultada:** `/cloudflare`
* **Descripción Técnica:** proxy de observabilidad, caché y control de costes para proveedores de IA.
* **Caso de Uso en el Sistema:** no hay llamadas a modelos (Workers AI descartado en 02).
* **Justificación de Ingeniería:** sin tráfico de IA no hay nada que gobernar.
* **Parámetros y Límites:** N/A.
* **Cómo se Implementaría:** N/A.

### Zero Trust Access

* **Estado de Decisión:** SELECCIONADA
* **Skill Oficial Consultada:** `/cloudflare-one`
* **Descripción Técnica:** autenticación de identidad (IdP/OTP por correo) delante de aplicaciones, antes de que la petición llegue al Worker.
* **Caso de Uso en el Sistema:**
  1. URLs de **preview/versiones** de `sms-web` y `sms-api` (no deben ser públicas con datos reales).
  2. Endpoints del **plano de control de tenants** (`/api/v1/ops/*`, hoy `tenant-control`) y `workers.dev` deshabilitado en producción.
* **Justificación de Ingeniería:** el login propio del sistema (JWT + RBAC) sigue siendo el control para usuarios escolares; Access añade una segunda barrera solo a superficies operativas. El plan Free de Zero Trust cubre a un equipo de 5 personas.
* **Parámetros y Límites:** verificar el JWT de Access (`Cf-Access-Jwt-Assertion`) en el Worker para `/ops/*`, no solo confiar en la regla de zona.
* **Cómo se Implementaría:** aplicación Access para `ops.<dominio>` y previews, política "correos del equipo IS-480"; secreto `ACCESS_AUD`.

### Observabilidad: Workers Logs + Traces (OpenTelemetry) / Logpush

* **Estado de Decisión:** SELECCIONADA (Workers Logs + Traces) · Logpush DESCARTADA en fase 1
* **Skill Oficial Consultada:** `/workers-best-practices`, `/workers-profiling`
* **Descripción Técnica:** logs estructurados y trazas automáticas de Workers en el dashboard; Logpush exporta a destinos (incluido R2).
* **Caso de Uso en el Sistema:** reemplaza `morgan`; trazas de llamadas a D1/R2/DO para diagnosticar el kiosco (< 200 ms).
* **Justificación de Ingeniería:** `observability.enabled` y `observability.traces.enabled` son requisito de la skill para producción. Los logs **no deben incluir DNI, nombres ni notas** (Ley 29733): solo IDs. Logpush se añade solo si se necesita retención más allá del dashboard, con destino R2 `sms-backups/logs/`.
* **Parámetros y Límites:** 256 KB de log por request; configurar `head_sampling_rate`.
* **Cómo se Implementaría:** `"observability": { "enabled": true, "head_sampling_rate": 1, "traces": { "enabled": true } }`.

### WAF y Rate Limiting de zona

* **Estado de Decisión:** SELECCIONADA
* **Skill Oficial Consultada:** `/cloudflare`
* **Descripción Técnica / Caso de Uso:** detallados en `02_evaluacion_backend.md` (Managed Rules + OWASP en `log`→`block`; límites por IP en `/api/v1/auth/*` y `/api/v1/public/verify/*`).
* **Justificación de Ingeniería:** primera línea antes de Turnstile y `AuthGuard`.
* **Parámetros y Límites:** según plan de zona.
* **Cómo se Implementaría:** Etapa 5 del Plan Maestro.

### SSL/TLS `Full (strict)` + HSTS

* **Estado de Decisión:** SELECCIONADA (obligatoria, guardrail #5)
* **Skill Oficial Consultada:** `/cloudflare`
* **Descripción Técnica:** cifrado extremo a extremo con validación de certificado; en Workers con *Custom Domains* el certificado lo emite Cloudflare.
* **Caso de Uso en el Sistema:** toda la zona (`<dominio>`, `media.`, `ops.`).
* **Justificación de Ingeniería:** prohibido `Flexible`/`Off`. Aunque no haya origen, se fija `Full (strict)` para que ningún registro DNS futuro degrade el cifrado.
* **Parámetros y Límites:** `Always Use HTTPS` ON, `Minimum TLS 1.2`, TLS 1.3 ON, HSTS `max-age=31536000; includeSubDomains` (preload solo tras validar subdominios).
* **Cómo se Implementaría:** *SSL/TLS → Overview → Full (strict)*; Custom Domains en `routes` de `wrangler.jsonc` (`custom_domain: true`).

---

## 2. Resumen de secretos (nunca en `vars` ni en Git)

Heredados del backend actual (nombres verificados con `grep process.env`): `JWT_SECRET`, `JWT_REFRESH_SECRET`, `ENCRYPTION_MASTER_KEY`, `ENCRYPTION_KEYS_JSON`, `DOCUMENT_HMAC_KEY` (firma de documentos verificables RF-60), `PROVIDER_TOKEN`.
Nuevos: `TURNSTILE_SECRET_KEY`, `FILE_URL_SIGNING_KEY`, `ACCESS_AUD`, `D1_EXPORT_API_TOKEN`.
Desaparecen (sin equivalente necesario): `DB_*`, `DATABASE_URL`, `OPERATOR_DATABASE_URL`, `REDIS_*`, `SMTP_USER`/`SMTP_PASSWORD`/`SMTP_HOST`/`SMTP_PORT`, `SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY`.
`ENCRYPTION_ACTIVE_KEY_ID`, `PUBLIC_APP_URL`, `CORS_ORIGIN`, `MAIL_FROM`, `GUARDIAN_CONSENT_VERSION` no son secretos → `vars`.

Todos los secretos con `wrangler secret put <NOMBRE>` en `sms-api`. En local, `.dev.vars`: **hoy `.gitignore` cubre `.env*` pero no `.dev.vars`** → añadir `.dev.vars*` en la Etapa 1 antes de crear el archivo. Las llaves `ENCRYPTION_*` y `DOCUMENT_HMAC_KEY` deben migrar **con el mismo valor**: si cambian, las identidades cifradas y los QR ya emitidos dejan de verificarse.
