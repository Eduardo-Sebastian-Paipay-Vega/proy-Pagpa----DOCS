# 00. Arquitectura Integrada Cloudflare — school-management-system

> **Rama:** `cloudflare` · **Fecha:** 2026-11-23 · **Fases:** 3 (Agente Integrador)
> **Entradas:** `01_evaluacion_frontend.md` … `05_evaluacion_integraciones.md`.
> **Restricción:** 100 % nativo en Cloudflare — sin Vercel, PostgreSQL, Redis, Supabase ni SMTP externos.

## 1. Vista de contenedores

```mermaid
flowchart LR
    U["Navegador / Kiosco PWA\n(IndexedDB offline)"] -->|HTTPS · Full strict| Z["Zona Cloudflare\nWAF · Rate Limiting · API Shield\nTurnstile · Page Shield"]
    Z --> WEB["Worker sms-web\nvinext (Next.js) + Static Assets"]
    WEB -->|"Service Binding API\n/api/v1/* + WebSocket"| API["Worker sms-api\nHono · nodejs_compat"]
    ACC["Zero Trust Access"] -.->|"previews · /api/v1/ops/*"| API

    API --> D1C[("D1 sms-core")]
    API --> D1A[("D1 sms-audit")]
    API --> KV[("KV CACHE")]
    API --> R2P[("R2 sms-private")]
    API --> R2U[("R2 sms-public")]
    API --> DO["Durable Objects\nNotificationHub · AuthGuard"]
    API --> QM[["Queue sms-mail"]]
    API --> QJ[["Queue sms-jobs"]]
    API --> WF["Workflows\nLibretas · SIAGIE · Backup"]
    QM --> MAIL["Email Sending (MAILER)"]
    QJ --> D1C
    WF --> R2P
    WF --> R2B[("R2 sms-backups")]
    R2U --> IMG["Cloudflare Images"]
    CRON["Cron Triggers"] --> API
```

## 2. Configuración unificada de bindings

### 2.1 `backend/wrangler.jsonc` (Worker `sms-api`) — **propuesta, se crea en la Etapa 1 de `#subida`**

```jsonc
{
  "$schema": "./node_modules/wrangler/config-schema.json",
  "name": "sms-api",
  "main": "src/worker.ts",
  "compatibility_date": "2026-11-23",
  "compatibility_flags": ["nodejs_compat"],
  "workers_dev": false,
  "observability": { "enabled": true, "head_sampling_rate": 1, "traces": { "enabled": true } },
  "limits": { "cpu_ms": 30000 },

  "d1_databases": [
    { "binding": "DB",       "database_name": "sms-core",  "database_id": "<se-obtiene-en-etapa-1>", "migrations_dir": "../database/d1/migrations/core" },
    { "binding": "AUDIT_DB", "database_name": "sms-audit", "database_id": "<se-obtiene-en-etapa-1>", "migrations_dir": "../database/d1/migrations/audit" }
  ],
  "kv_namespaces": [ { "binding": "CACHE", "id": "<se-obtiene-en-etapa-1>" } ],
  "r2_buckets": [
    { "binding": "PRIVATE_BUCKET", "bucket_name": "sms-private" },
    { "binding": "PUBLIC_BUCKET",  "bucket_name": "sms-public" },
    { "binding": "BACKUP_BUCKET",  "bucket_name": "sms-backups" }
  ],
  "durable_objects": {
    "bindings": [
      { "name": "NOTIFICATION_HUB", "class_name": "NotificationHub" },
      { "name": "AUTH_GUARD",       "class_name": "AuthGuard" }
    ]
  },
  "migrations": [
    { "tag": "v1", "new_sqlite_classes": ["NotificationHub", "AuthGuard"] }
  ],
  "queues": {
    "producers": [
      { "binding": "MAIL_QUEUE", "queue": "sms-mail" },
      { "binding": "JOBS_QUEUE", "queue": "sms-jobs" }
    ],
    "consumers": [
      { "queue": "sms-mail", "max_batch_size": 10, "max_retries": 5, "dead_letter_queue": "sms-mail-dlq" },
      { "queue": "sms-jobs", "max_batch_size": 5,  "max_retries": 5, "dead_letter_queue": "sms-jobs-dlq" }
    ]
  },
  "workflows": [
    { "name": "sms-libretas", "binding": "LIBRETAS_WF", "class_name": "LibretasWorkflow" },
    { "name": "sms-siagie",   "binding": "SIAGIE_WF",   "class_name": "SiagieExportWorkflow" },
    { "name": "sms-backup",   "binding": "BACKUP_WF",   "class_name": "BackupWorkflow" }
  ],
  "send_email": [ { "name": "MAILER" } ],
  "ratelimits": [ { "name": "API_LIMITER", "namespace_id": "1001", "simple": { "limit": 300, "period": 60 } } ],
  "triggers": { "crons": ["0 7 * * *", "*/15 * * * *"] },

  // Solo valores NO secretos. Secretos: `wrangler secret put` (ver 05 §2).
  "vars": {
    "PUBLIC_APP_URL": "https://<dominio>",
    "MAIL_FROM": "no-reply@<dominio>",
    "ENCRYPTION_ACTIVE_KEY_ID": "<versión-actual>",
    "GUARDIAN_CONSENT_VERSION": "<versión-actual>"
  }
}
```

Crons: `0 7 * * *` UTC (02:00 Lima) → `BackupWorkflow` + recálculo completo de tablas resumen; `*/15 * * * *` → reencolar `envios_correo` pendientes y limpiar `imports/` huérfanos.

### 2.2 `frontend/wrangler.jsonc` (Worker `sms-web`)

```jsonc
{
  "$schema": "./node_modules/wrangler/config-schema.json",
  "name": "sms-web",
  "compatibility_date": "2026-11-23",
  "compatibility_flags": ["nodejs_compat"],
  "workers_dev": false,
  "main": "<entrada generada por vinext>",
  "assets": { "directory": "<salida de vinext>", "binding": "ASSETS" },
  "services": [ { "binding": "API", "service": "sms-api" } ],
  "images": { "binding": "IMAGES" },
  "observability": { "enabled": true, "traces": { "enabled": true } },
  "routes": [ { "pattern": "<dominio>", "custom_domain": true } ],
  "vars": { "NEXT_PUBLIC_TURNSTILE_SITE_KEY": "<site-key-pública>" }
}
```

`main` y `assets.directory` los fija el skill upstream `migrate-to-vinext`; no se inventan aquí.

## 3. Verificación de coherencia entre áreas (contradicciones eliminadas)

| # | Posible contradicción | Resolución integrada |
| :--- | :--- | :--- |
| 1 | 01 proponía ruta de zona para `/api/v1/*`; con Custom Domain en el mismo host la precedencia es ambigua | **Service Binding `API`** desde `sms-web` (01 §2 actualizado). |
| 2 | El usuario pidió KV para sesiones; KV es eventualmente consistente | KV = caché de sesión; **D1 `sesiones_usuario` = fuente de verdad** de revocación, consultada en operaciones sensibles (04). |
| 3 | Contadores de login: ¿KV, Rate Limiting binding o DO? | DO `AuthGuard` (exacto); binding y reglas de zona solo para volumen (02). |
| 4 | Presigned URLs "si aplica" | Descartadas: descarga mediada por Worker con HMAC propio (04). |
| 5 | Vistas materializadas sin equivalente en D1 | Tablas resumen + Queue `sms-jobs` + cron (03 §3). |
| 6 | Cadena de auditoría con hash requiere serialización | Índice único `(tenant_id, COALESCE(hash_previo,''))` en `sms-audit` + outbox transaccional `auditoria_pendiente` en `sms-core` (sustituye DO `AuditChain`). |
| 10 | Serialización de `sync-batch` en kiosco | D1 ejecuta cada batch en serie + upsert idempotente y deduplicación de avisos en batch (sustituye DO `KioskGate`). |
| 7 | Libretas PDF: Browser Rendering vs librería | `pdf-lib` dentro de `LibretasWorkflow` (02). |
| 8 | Backups > 30 días de Time Travel | `BackupWorkflow` → R2 `sms-backups` (03, 05). |
| 9 | Servicio separado `squad_3_calificaciones` (pg + ws) | Se absorbe en `sms-api`; concurrencia por celda con bloqueo optimista (`version_lock`) en batch D1 (sin DO `GradebookRoom`). |

## 4. Matriz E2E por squad

| Squad / flujo crítico | Ruta FE (`sms-web`) | API (`sms-api`) | Datos | Coordinación / asíncrono |
| :--- | :--- | :--- | :--- | :--- |
| S1 Login + RBAC | `/login` (+Turnstile) | `POST /api/v1/auth/*` | D1 `usuarios`, `sesiones_usuario`; KV `sess:*` | DO `AuthGuard` |
| S1 Auditoría Ley 29733 | `/intranet/administracion/*` | `/api/v1/audit` | D1 `sms-audit` | Índice único + outbox `auditoria_pendiente` |
| S2 Kiosco portería (< 200 ms) | kiosco PWA offline | `POST /api/v1/attendance/sync-batch` | D1 `asistencias_*` | Batch idempotente D1; Queue `sms-jobs` (resúmenes) |
| S2 Carné QR (RF-26) | `/intranet/.../credenciales` | `/api/v1/credentials` | D1 + R2 `sms-private/t/*/fotos/` | Images (miniaturas) |
| S2 Notificaciones en vivo (RF-27) | campana intranet | `GET /api/v1/notifications/ws` | D1 `notificaciones` | DO `NotificationHub`; Queue `sms-mail` |
| S3 Planilla Modo Excel (RF-38) | `/intranet/.../calificaciones` | `PATCH /api/v1/grades/batch` | D1 `calificaciones`, `evaluaciones` | Bloqueo optimista `version_lock`; Queue `sms-jobs` (resumen rendimiento) |
| S4 Mapas de calor / Ficha 360° | `/intranet/analitica/*` | `/api/v1/analytics/*` | D1 `rs_*` (tablas resumen) | Cron + Queue |
| S5 Libretas PDF (RF-59) | `/intranet/secretaria/libretas` | `/api/v1/documents` | D1 `documentos_emitidos`; R2 | `LibretasWorkflow` |
| S5 Verificador público QR (RF-60) | `/verificar/[token]` (+Turnstile) | `GET /api/v1/public/verify/:token` | D1 + `DOCUMENT_HMAC_KEY` | WAF + rate limit |
| S5 Portal web (RF-71) | rutas de `scope.json` | `/api/v1/portal`, `/api/v1/public` | D1 `noticias`; R2 `sms-public`; KV `portal:*` | Early Hints, Web Analytics |

## 5. Riesgos principales (entrada al Plan Maestro)

| Riesgo | Prob. | Impacto | Mitigación |
| :--- | :---: | :---: | :--- |
| Fuga entre tenants al perder RLS | Media | Crítico | Guardián `tenantDb`, prohibición de `DB` crudo por lint, suite de aislamiento por tabla (03 §2.2) como compuerta de la Etapa 3. |
| Reescritura de 136 bloques transaccionales introduce inconsistencias | Alta | Alto | Port por router con tests de integración antes/después sobre los mismos casos. |
| Incompatibilidad vinext ↔ Next 15.5 | Media | Medio | Chequeo de compatibilidad upstream como compuerta; plan B OpenNext. |
| Librerías xlsx/zip en Workers | Media | Medio | Prueba con archivos reales en Etapa 3; contingencia Containers. |
| D1 monohilo saturado por analítica | Baja | Medio | Tablas resumen + KV; réplicas de lectura si las métricas lo justifican. |
| Pérdida de llaves de cifrado/HMAC en el traslado | Baja | Crítico | Mismos valores en `wrangler secret put`; test de descifrado y verificación de QR emitido antes del corte. |
| Tope de 10 GB por base | Baja | Medio | Auditoría separada en `sms-audit` + archivado anual a R2. |
