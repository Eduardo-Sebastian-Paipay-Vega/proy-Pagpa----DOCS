# 04. Evaluación Storage y Caché Cloudflare — school-management-system

> **Rama:** `cloudflare` · **Fecha:** 2026-11-23 · **Fase:** 2 (`/cl-flare #crear`)
> **Restricción:** archivos 100 % en **R2**; sesiones/caché de lectura rápida en **Workers KV**.
> **Skills oficiales consultadas:** `/wrangler`, `/cf-cli`, `/durable-objects`, `/basin`, `/k2`.
> **Límites KV verificados (2026-11-23):** valor ≤ 25 MiB; clave ≤ 512 B; metadatos ≤ 1024 B; **1 escritura/s por clave**; `cacheTtl` mínimo 30 s; 1000 operaciones por invocación; consistencia eventual.

## 0. Evidencia del almacenamiento actual

| Uso actual | Fuente | Destino |
| :--- | :--- | :--- |
| Fotos de credenciales en Supabase Storage, bucket privado `credenciales-fotos`, ≤ 2 MB, validación por firma binaria, URL firmadas de 1 h; referencia `storage:<bucket>/<ruta>` en `personas.foto_url` | `credential-storage.service.ts`, migración `20261123000300_s2_storage_credenciales_fotos.sql` | R2 `sms-private` |
| Adjuntos de mesa de partes (`expedientes_adjuntos`) | `db-schema.json` | R2 `sms-private` |
| Documentos emitidos / libretas / certificados (`documentos_emitidos`, `solicitudes_certificado`) | `documents.routes.ts`, `portal.routes.ts` | R2 `sms-private` (PDF generado una vez, servido muchas) |
| Noticias y galería del portal (`noticias`, `noticias_galeria`) | `db-schema.json` | R2 `sms-public` + Cloudflare Images |
| Redis: lista negra JWT, contadores de login, pub/sub | `auth.service.ts`, `notifications.service.ts` | D1 + KV + Durable Objects |
| Archivos importados (xlsx/zip de nómina y notas) | `user-import.service.ts` | R2 `sms-private/imports/` (temporal, 7 días) |

---

## 1. Tecnologías evaluadas

### Cloudflare R2

* **Estado de Decisión:** SELECCIONADA
* **Skill Oficial Consultada:** `/wrangler`, `/cf-cli`
* **Descripción Técnica:** almacenamiento de objetos compatible con S3, sin coste de egreso, accesible por binding desde Workers.
* **Caso de Uso en el Sistema:** tres buckets:
  | Bucket | Acceso | Prefijos | Contenido |
  | :--- | :--- | :--- | :--- |
  | `sms-private` | Solo vía Worker | `t/<tenant_id>/fotos/`, `t/<tenant_id>/expedientes/`, `t/<tenant_id>/documentos/`, `t/<tenant_id>/imports/` | Datos personales y documentos oficiales. |
  | `sms-public` | Dominio personalizado `media.<dominio>` | `t/<tenant_id>/noticias/` | Imágenes del portal. |
  | `sms-backups` | Solo vía Worker/Workflow | `d1/<fecha>/`, `audit/<año>/` | Exportaciones nocturnas de D1 y archivado de auditoría. |
* **Justificación de Ingeniería:** sustituye Supabase Storage dentro de Cloudflare; el prefijo `t/<tenant_id>/` reproduce el aislamiento por institución; sin egreso facturado.
* **Parámetros y Límites:** objetos de hasta 5 TiB (multipart); los cuerpos que atraviesan el Worker están limitados por el tamaño de request de la zona (100 MB Free/Pro), suficiente para fotos (≤ 2 MB) y adjuntos.
* **Cómo se Implementaría:** `wrangler r2 bucket create sms-private` (ídem `sms-public`, `sms-backups`); bindings `PRIVATE_BUCKET`, `PUBLIC_BUCKET`, `BACKUP_BUCKET`. Reglas de ciclo de vida: `imports/` borrado a 7 días. Referencias en BD: `r2:<clave>` (reemplaza `storage:<bucket>/<ruta>`). Migración de objetos en §2.

### R2 Presigned URLs (API S3)

* **Estado de Decisión:** DESCARTADA
* **Skill Oficial Consultada:** `/wrangler`
* **Descripción Técnica:** URLs firmadas SigV4 que dan acceso temporal directo al bucket mediante credenciales S3.
* **Caso de Uso en el Sistema:** se reemplaza por **descarga mediada por el Worker**: `GET /api/v1/files/:token`, donde `token` es un HMAC de vida corta (`clave + usuario + expiración`) que el Worker valida antes de hacer `PRIVATE_BUCKET.get()` y transmitir el cuerpo en streaming.
* **Justificación de Ingeniería:** las presigned URLs exigen crear y custodiar un par Access Key/Secret S3 (otro secreto) y saltan la autorización y la auditoría de acceso a datos personales. Con archivos ≤ 2 MB el paso por el Worker no tiene coste relevante y conserva el comportamiento actual ("el navegador nunca habla con el storage"). Se reconsideraría solo para subidas directas de archivos > 100 MB, que hoy no existen.
* **Parámetros y Límites:** N/A.
* **Cómo se Implementaría:** N/A (secreto `FILE_URL_SIGNING_KEY` para el HMAC propio).

### Workers KV

* **Estado de Decisión:** SELECCIONADA
* **Skill Oficial Consultada:** `/wrangler`, `/cf-cli`
* **Descripción Técnica:** almacén clave-valor global, optimizado para lecturas, con consistencia eventual.
* **Caso de Uso en el Sistema:** namespace `CACHE` con:
  | Clave | Valor | TTL | Fuente de verdad |
  | :--- | :--- | :--- | :--- |
  | `sess:<jti>` | metadatos de sesión (usuario, tenant, roles, versión de permisos) | vida del refresh token | D1 `sesiones_usuario` |
  | `revoked:<jti>` | marca de revocación | hasta expiración del access token | D1 `sesiones_usuario.revocada_en` |
  | `cfg:<tenant_id>` | `configuracion_institucional`, escalas vigentes, año lectivo activo | 5 min | D1 |
  | `portal:<tenant_id>:<ruta>` | respuestas públicas (noticias, niveles) | 5–15 min | D1 |
  | `minver` | versión mínima de app (`X-Min-App-Version`) | sin TTL | despliegue |
* **Justificación de Ingeniería:** reduce lecturas repetidas al primario monohilo de D1. **Advertencia de seguridad:** por ser eventualmente consistente, una revocación escrita en KV puede tardar en verse en otras ubicaciones. Por eso **la verificación autoritativa de revocación consulta D1** en operaciones sensibles (cambio de contraseña, cierre de notas, emisión de documentos), y los access tokens se mantienen de vida corta. KV nunca es fuente de verdad.
* **Parámetros y Límites:** 1 escritura/s por clave (las claves son por sesión/tenant: no hay escrituras calientes); `cacheTtl` ≥ 30 s.
* **Cómo se Implementaría:** `wrangler kv namespace create CACHE`; binding `CACHE`; invalidación explícita (`delete`) al editar configuración.

### Cache Reserve

* **Estado de Decisión:** DESCARTADA
* **Skill Oficial Consultada:** `/cloudflare`
* **Descripción Técnica:** capa de caché persistente sobre R2 para contenido cacheable de un origen.
* **Caso de Uso en el Sistema:** no hay origen externo: los assets ya se sirven desde Workers Static Assets y los medios desde R2.
* **Justificación de Ingeniería:** duplicaría almacenamiento con coste por operación sin reducir latencia.
* **Parámetros y Límites:** N/A.
* **Cómo se Implementaría:** N/A.

### Durable Objects SQLite Storage

* **Estado de Decisión:** SELECCIONADA (estado de coordinación, no datos de negocio)
* **Skill Oficial Consultada:** `/durable-objects`
* **Descripción Técnica:** SQLite embebido por objeto, fuertemente consistente.
* **Caso de Uso en el Sistema:** estado efímero de los DO definidos en 02: sockets y cola de eventos pendientes (`NotificationHub`), celdas en edición y bloqueo de planilla (`GradebookRoom`), contador e instante de desbloqueo (`AuthGuard`), lotes de sincronización recibidos (`KioskGate`), último hash de la cadena (`AuditChain`).
* **Justificación de Ingeniería:** los contadores de intentos de login necesitan incremento atómico y exacto, que KV (1 escritura/s, eventual) no garantiza. Los datos de negocio siguen en D1 (fuente única).
* **Parámetros y Límites:** 10 GB por objeto (Paid); fila ≤ 8 MB; 100 parámetros por consulta.
* **Cómo se Implementaría:** `new_sqlite_classes` en `migrations` de `wrangler.jsonc`; limpieza con alarmas.

### Basin (Pipelines / R2 Data Catalog / R2 SQL)

* **Estado de Decisión:** DESCARTADA
* **Skill Oficial Consultada:** `/basin`
* **Descripción Técnica:** ingesta en streaming a tablas Iceberg sobre R2 y consulta SQL analítica.
* **Caso de Uso en el Sistema:** el volumen analítico (asistencias y notas de pocos planteles) se resuelve con las tablas resumen de D1 (03 §3).
* **Justificación de Ingeniería:** introduce un segundo motor analítico sin requisito de volumen que lo justifique. Candidato futuro si se archiva auditoría multianual para consultas.
* **Parámetros y Límites:** N/A.
* **Cómo se Implementaría:** N/A.

### K2 (durable logs / streams)

* **Estado de Decisión:** DESCARTADA
* **Skill Oficial Consultada:** `/k2`
* **Descripción Técnica:** logs durables con suscripciones de consumo.
* **Caso de Uso en el Sistema:** la mensajería asíncrona necesaria (correos, importaciones, recálculos) la cubren Queues con DLQ (05).
* **Justificación de Ingeniería:** evitar dos sistemas de mensajería.
* **Parámetros y Límites:** N/A.
* **Cómo se Implementaría:** N/A.

---

## 2. Migración de archivos Supabase Storage → R2

1. Inventario: `SELECT id, tenant_id, foto_url FROM personas WHERE foto_url LIKE 'storage:%'` (+ adjuntos y documentos) → manifiesto CSV **fuera del repositorio**.
2. Copia: script `database/d1/scripts/storage-to-r2.mjs` que descarga cada objeto con la clave `service_role` (variable de entorno local, nunca commiteada) y lo sube a `sms-private/t/<tenant_id>/fotos/<persona_id>.<ext>` con `wrangler r2 object put` (o la API S3 de R2 con token temporal de solo escritura, revocado al terminar). Alternativa sin script: **Super Slurper** de R2 si el origen expone API S3 compatible.
3. Verificación: conteo y SHA-256 por objeto origen/destino.
4. Reescritura de referencias `storage:credenciales-fotos/<ruta>` → `r2:t/<tenant>/fotos/<archivo>` dentro del script de transformación de datos (03 §4).
5. Cierre: revocar la clave `service_role` usada y desactivar el bucket de Supabase al finalizar la Etapa 6.
