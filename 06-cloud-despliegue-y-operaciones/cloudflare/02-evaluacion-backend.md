# 02. Evaluación Backend Cloudflare — school-management-system

> **Rama:** `cloudflare` · **Fecha:** 2026-11-23 · **Fase:** 2 (`/cl-flare #crear`)
> **Skills oficiales consultadas:** `/workers-best-practices`, `/workers-development`, `/durable-objects`, `/workers-profiling`, `/sandbox-stable` (para descartar), `/agents-sdk` (para descartar).
> **Límites verificados en docs oficiales (2026-11-23):** CPU/request por defecto 30 s, máx. 5 min (Paid); 128 MB memoria/isolate; 10 000 subrequests (Paid); 6 conexiones salientes simultáneas; body ≤ 100 MB (Free/Pro).

## 0. Evidencia del backend actual

| Hecho verificado | Fuente | Destino en Cloudflare |
| :--- | :--- | :--- |
| Express 4 + `helmet`, `cors`, `morgan`, `express-rate-limit`, `cookie-parser` | `backend/package.json`, `backend/src/app.ts` | Hono + middlewares equivalentes. |
| 15 routers, **98 endpoints** bajo `/api/v1/*` (~6 500 líneas) | `backend/src/routes/*.ts` | Se portan uno a uno a sub-apps Hono. |
| `pg` Pool + `withTenant()` con `BEGIN/set_config/COMMIT` (**136 llamadas**) | `backend/src/config/database.ts` | Capa de datos D1 (ver 03). **Es el cambio de mayor esfuerzo.** |
| Redis: contadores de intentos (`INCR`+`EXPIRE`), lista negra JWT (`SET EX`), pub/sub `sms:notice:*` | `auth.service.ts`, `notifications.service.ts` | Durable Objects + KV + D1 (ver abajo y 04). |
| WebSocket `ws` en `/api/v1/notifications/ws` (subprotocolo `bearer`) | `realtime.service.ts` | Durable Object `NotificationHub` con WebSocket Hibernation. |
| Servicio aparte `backend/squad_3_calificaciones` (`pg`, `ws`, `jose`) | su `package.json` | Se integra en `sms-api` + DO `GradebookRoom`. |
| `jsonwebtoken`, `crypto` (AES con llaves versionadas `ENCRYPTION_KEYS_JSON`) | `config/jwt.ts`, `core/identity-crypto.ts` | `jose` (Web Crypto) y `node:crypto` vía `nodejs_compat`. |
| `pdfkit` (audit, portal), `exceljs` + `yauzl` (importación de nómina/notas) | `audit.routes.ts`, `portal.routes.ts`, `user-import.service.ts` | `pdf-lib`, librería xlsx compatible, `fflate` (riesgo de compatibilidad — ver §2). |
| `nodemailer` SMTP | `mail.service.ts` | Cloudflare Email Sending (ver 05). |
| Supabase Storage para fotos | `credential-storage.service.ts` | R2 (ver 04). |
| Contrato OpenAPI | `packages/contracts/openapi` | Base para API Shield Schema Validation. |

---

## 1. Tecnologías evaluadas

### Cloudflare Workers

* **Estado de Decisión:** SELECCIONADA
* **Skill Oficial Consultada:** `/workers-best-practices`, `/workers-development`
* **Descripción Técnica:** runtime V8 serverless en el edge, con bindings a D1, R2, KV, DO, Queues y Email.
* **Caso de Uso en el Sistema:** Worker `sms-api` que sirve `/api/v1/*` (98 endpoints) más handlers `scheduled` (cron) y `queue` (consumidores).
* **Justificación de Ingeniería:** es el único cómputo que cumple "100 % Cloudflare" sin contenedores. Los bindings eliminan credenciales de red hacia BD/almacenamiento.
* **Parámetros y Límites:** `limits.cpu_ms` a 30 000 (defecto) y 300 000 solo si una operación (importación) lo exige; 1000 consultas D1 por invocación (Paid).
* **Cómo se Implementaría:** `backend/wrangler.jsonc` (`name: sms-api`, `main: src/worker.ts`, `compatibility_date: 2026-11-23`, `observability.enabled` + `observability.traces.enabled: true`). Tipos con `wrangler types`, nunca `Env` a mano.

### Hono (router)

* **Estado de Decisión:** SELECCIONADA
* **Skill Oficial Consultada:** `/frameworks-on-cloudflare`
* **Descripción Técnica:** router web-standard (Fetch API) con middlewares para CORS, secure headers, cookies, JWT y validación Zod.
* **Caso de Uso en el Sistema:** reemplazo directo de Express: `app.route('/api/v1/grades', grades)` replica la estructura de `app.ts`.
* **Justificación de Ingeniería:** Express depende de `http.Server`/streams de Node; Hono es nativo de Workers, ligero y mantiene el estilo de routers por módulo. Zod ya se usa en las rutas (se reutiliza tal cual).
* **Parámetros y Límites:** sin límites propios.
* **Cómo se Implementaría:** `backend/src/worker.ts` con `new Hono<{ Bindings: Env; Variables: { user } }>()`; `authenticateJwt` y `requireRoles` se reescriben como middlewares Hono **manteniendo la misma matriz RBAC**.

### `nodejs_compat`

* **Estado de Decisión:** SELECCIONADA
* **Skill Oficial Consultada:** `/workers-best-practices`
* **Descripción Técnica:** flag que expone APIs de Node (`node:crypto`, `Buffer`, `node:zlib`, `node:stream` parcial) en Workers.
* **Caso de Uso en el Sistema:** conservar `identity-crypto.ts` (AES con llaves versionadas) y `Buffer` en validación de imágenes sin reescritura criptográfica.
* **Justificación de Ingeniería:** minimiza el riesgo de romper el cifrado de identidades ya almacenadas (`recipher-identities`).
* **Parámetros y Límites:** no habilita `fs`, `net` ni `http.Server`: por eso `pg`, `redis`, `ws` y `nodemailer` se sustituyen.
* **Cómo se Implementaría:** `"compatibility_flags": ["nodejs_compat"]`; test que descifre un vector conocido producido por el backend actual.

### Cloudflare Containers

* **Estado de Decisión:** DESCARTADA
* **Skill Oficial Consultada:** `/sandbox-stable`, `/cloudflare`
* **Descripción Técnica:** contenedores Linux gestionados por Cloudflare, controlados desde un Worker/DO.
* **Caso de Uso en el Sistema:** permitiría ejecutar Express sin reescribir, pero **la BD sigue siendo D1**, por lo que la capa de datos se reescribe igual; el contenedor solo añadiría arranques en frío, coste por instancia y otra superficie operativa.
* **Justificación de Ingeniería:** se reserva como **contingencia** únicamente si una librería (p. ej. generación xlsx compleja) resulta inviable en Workers.
* **Parámetros y Límites:** N/A.
* **Cómo se Implementaría:** N/A.

### Browser Rendering

* **Estado de Decisión:** DESCARTADA
* **Skill Oficial Consultada:** `/cloudflare`
* **Descripción Técnica:** Chromium headless gestionado (Puppeteer/Playwright) para HTML→PDF o capturas.
* **Caso de Uso en el Sistema:** las libretas (RF-59) y documentos se generan con una librería PDF vectorial en el Worker (`pdf-lib`), determinista y sin navegador.
* **Justificación de Ingeniería:** generar cientos de libretas por sección con navegadores tiene límites de concurrencia y coste; `pdf-lib` corre dentro del Worker o de un Workflow. Se reevalúa solo si el diseño de libreta exige HTML/CSS complejo.
* **Parámetros y Límites:** N/A.
* **Cómo se Implementaría:** N/A.

### API Shield (Schema Validation)

* **Estado de Decisión:** SELECCIONADA
* **Skill Oficial Consultada:** `/cloudflare`
* **Descripción Técnica:** valida peticiones contra un esquema OpenAPI en el edge, antes del Worker.
* **Caso de Uso en el Sistema:** subir `packages/contracts/openapi` para bloquear peticiones malformadas a `/api/v1/*`.
* **Justificación de Ingeniería:** el contrato ya existe; añade una capa previa a Zod sin código nuevo.
* **Parámetros y Límites:** las capacidades de Schema Validation **dependen del plan de la zona — verificar antes de la Etapa 5**; si no está disponible, Zod en el Worker sigue siendo la validación autoritativa.
* **Cómo se Implementaría:** *Security → API Shield → Schema Validation*, modo `log` primero y `block` tras 1 semana sin falsos positivos.

### WAF / OWASP Managed Rules

* **Estado de Decisión:** SELECCIONADA
* **Skill Oficial Consultada:** `/cloudflare`
* **Descripción Técnica:** reglas administradas (Cloudflare Managed + OWASP Core Ruleset) y reglas personalizadas.
* **Caso de Uso en el Sistema:** proteger login, verificador público (`/api/v1/public/verify/:token`) y portal.
* **Justificación de Ingeniería:** reemplaza `helmet` como primera línea; `secureHeaders` de Hono sigue en el Worker.
* **Parámetros y Límites:** OWASP CRS y algunos rulesets dependen del plan; Cloudflare Free Managed Ruleset está en todos.
* **Cómo se Implementaría:** reglas en modo `log` → `block`; regla custom: bloquear `/api/v1/*` con métodos no usados.

### Rate Limiting (reglas de zona + binding)

* **Estado de Decisión:** SELECCIONADA
* **Skill Oficial Consultada:** `/workers-best-practices`
* **Descripción Técnica:** reglas de zona por IP/ruta y binding `ratelimit` dentro del Worker.
* **Caso de Uso en el Sistema:** sustituye `express-rate-limit`. **El bloqueo por intentos de login** (hoy `INCR`/`EXPIRE` 900 s en Redis) necesita contadores **exactos**, por eso se implementa en el DO `AuthGuard` (ver Durable Objects), no en el binding (que es aproximado y por ubicación).
* **Justificación de Ingeniería:** separa la limitación volumétrica (edge, barata) de la regla de negocio de bloqueo de cuenta (consistente).
* **Parámetros y Límites:** binding con periodos de 10 s o 60 s; contadores locales a la ubicación.
* **Cómo se Implementaría:** `"ratelimits": [{ "name": "API_LIMITER", "namespace_id": "1001", "simple": { "limit": 300, "period": 60 } }]` + regla de zona para `/api/v1/auth/*`.

### Durable Objects

* **Estado de Decisión:** SELECCIONADA
* **Skill Oficial Consultada:** `/durable-objects`
* **Descripción Técnica:** objetos con estado, de instancia única por nombre, con SQLite propio, alarmas y WebSockets hibernables.
* **Caso de Uso en el Sistema:**
  1. `NotificationHub` — **un DO por usuario** (`getByName(tenantId:userId)`): reemplaza Redis pub/sub + `ws`. Los endpoints que hoy llaman `NotificationService.publish()` invocan RPC `hub.publish(event)`.
  2. `GradebookRoom` — **un DO por planilla/sección-curso**: coordina la edición concurrente del "Modo Excel" (RF-38) y el debounce de 400 ms hacia `PATCH /grades/batch`.
  3. `AuthGuard` — **un DO por identificador de login**: contador de intentos con expiración por alarma (reemplaza `INCR`/`EXPIRE`).
  4. `KioskGate` — **un DO por sede**: serializa `POST /attendance/sync-batch` para evitar duplicados al sincronizar colas offline concurrentes.
  5. `AuditChain` — **un DO por tenant**: serializa la inserción en la cadena de auditoría con hash (hoy `fn_registrar_auditoria` / `fn_verificar_cadena_auditoria`), garantizando un único "hash anterior" (ver 03 §2.3).
* **Justificación de Ingeniería:** la skill exige "modelar alrededor de átomos de coordinación" y prohíbe un DO global; cada clase está particionada por usuario/planilla/sede. D1 no tiene transacciones interactivas: los DO aportan la serialización que antes daba `SELECT … FOR UPDATE` en los flujos críticos de concurrencia.
* **Parámetros y Límites:** ~1000 req/s por objeto (soft); 10 GB SQLite por DO; CPU 30 s por request/mensaje WebSocket (configurable a 5 min); alarmas ≤ 15 min de wall time; mensaje WebSocket ≤ 32 MiB.
* **Cómo se Implementaría:** `"durable_objects": { "bindings": [...5 clases...] }`, `"migrations": [{ "tag": "v1", "new_sqlite_classes": ["NotificationHub","GradebookRoom","AuthGuard","KioskGate","AuditChain"] }]`. WebSockets con `this.ctx.acceptWebSocket()` (hibernación) y revalidación de sesión cada 60 s mediante alarma (equivalente al `setInterval` actual). Métodos RPC, no `fetch()`.

### Workers AI

* **Estado de Decisión:** DESCARTADA
* **Skill Oficial Consultada:** `/agents-sdk`, `/cloudflare`
* **Descripción Técnica:** inferencia de modelos en la red de Cloudflare.
* **Caso de Uso en el Sistema:** ningún RF requiere IA. Las conclusiones descriptivas (RF-39) usan un banco curado (`banco_conclusiones_cneb`), no generación.
* **Justificación de Ingeniería:** enviar notas o datos de menores a un modelo sin requisito ni base legal contradice la Ley 29733.
* **Parámetros y Límites:** N/A.
* **Cómo se Implementaría:** N/A.

### Agents SDK / Sandbox / Gateway Workers

* **Estado de Decisión:** DESCARTADA
* **Skill Oficial Consultada:** `/agents-sdk`, `/sandbox-stable`, `/gateway-workers`
* **Descripción Técnica:** agentes con estado, ejecución de código aislada y Workers para políticas HTTP de Gateway.
* **Caso de Uso en el Sistema:** no hay agentes, ejecución de código de usuario ni políticas Gateway corporativas.
* **Justificación de Ingeniería:** fuera de alcance.
* **Parámetros y Límites:** N/A.
* **Cómo se Implementaría:** N/A.

---

## 2. Riesgos de portabilidad del backend (a validar en la Etapa 3)

| Dependencia | Problema en Workers | Sustituto propuesto | Verificación |
| :--- | :--- | :--- | :--- |
| `pg` | Usa sockets TCP a un Postgres que deja de existir | Drizzle + binding D1 | Tests de integración por router. |
| `redis` | Sin servidor Redis | DO (`AuthGuard`, `NotificationHub`) + KV + D1 | Tests de bloqueo y revocación. |
| `ws` | Sin `http.Server` | DO WebSocket Hibernation | Test E2E de notificación en vivo. |
| `jsonwebtoken` | Depende de APIs Node; mejor Web Crypto | `jose` (ya usado en squad 3) | Tokens actuales siguen validando (mismo `alg`/secreto). |
| `pdfkit` | Lee fuentes AFM desde `fs` | `pdf-lib` + fuentes embebidas | Comparación visual de libreta/acta. |
| `exceljs` / `yauzl` | Streams/`fs`; tamaño de bundle | librería xlsx compatible con Workers + `fflate` | Importar los archivos de prueba reales de nómina/notas. **Si falla → Containers (contingencia).** |
| `nodemailer` | SMTP por TCP | Email Sending binding | Envío a buzón de prueba verificado. |
| `morgan` | Logs a stdout de Node | `console.log` JSON estructurado + Workers Logs | Ver logs en dashboard. |
