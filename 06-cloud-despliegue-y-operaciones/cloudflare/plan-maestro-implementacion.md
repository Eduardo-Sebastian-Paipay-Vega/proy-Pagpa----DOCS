# Plan Maestro de Implementación Cloudflare — school-management-system

> **Rama:** `cloudflare` · **Fecha:** 2026-11-23 · **Fase:** 4 (Agente Planificador)
> **Prerrequisito de `#subida`:** este documento + `00_arquitectura_integrada.md` validados por el líder del proyecto y `autopilot cf verificar --strict` en verde.
> **Gobierno de cambios:** cada etapa abre su expediente en `SDD_VERSIONES/` (Pasos 1–7 de `AGENTS.md` §8). Ningún commit, tag ni despliegue sin autorización explícita.

## 0. Principios de ejecución

1. **Todo en la rama `cloudflare`.** `dev` y `main` no se tocan hasta el corte (Etapa 7) y solo con aprobación del líder.
2. **El sistema actual sigue vivo** (PostgreSQL + Redis + Supabase + Vercel) hasta que la Etapa 6 apruebe; el corte es reversible.
3. **Compuertas duras** (✋) al final de cada etapa: si fallan, no se avanza.
4. **Secretos solo con `wrangler secret put`**; nunca en `vars`, `.dev.vars` commiteado, SDD ni logs.
5. **Datos personales reales** (volcados, manifiestos) solo en el equipo autorizado, fuera del repositorio, y se eliminan al cerrar.
6. Verificación permanente: `npm run lint` + `npm run build` en `frontend/` y `backend/` (AGENTS.md §3) + `autopilot cf verificar --strict`.

## 1. Mapa de dependencias

```mermaid
flowchart TD
    E1["Etapa 1\nAprovisionamiento"] --> E2["Etapa 2\nEsquema y datos D1 + R2"]
    E1 --> E3a["Etapa 3a\nEsqueleto sms-api\n(Hono, auth, DO)"]
    E2 --> E3b["Etapa 3b\nPort de 15 routers\npor squad"]
    E3a --> E3b
    E3b --> E4["Etapa 4\nFrontend vinext\n+ Turnstile + _headers"]
    E1 --> E4a["Etapa 4a\nChequeo compatibilidad vinext\n(paralelo)"]
    E4a --> E4
    E4 --> E5["Etapa 5\nSeguridad de zona\nWAF · SSL · Access"]
    E5 --> E6["Etapa 6\nVerificador: build,\nsmoke, aislamiento"]
    E6 --> E7["Etapa 7\nCorte y cierre"]
```

**Paralelizable:** E2 ∥ E3a ∥ E4a. En E3b, los routers de cada squad pueden portarse en paralelo una vez exista el guardián `tenantDb` (E3a) y el esquema (E2).

---

## Etapa 1 — Aprovisionamiento de infraestructura (`/wrangler`, `/cf-cli`)

| # | Tarea | Comando / artefacto | Hecho cuando |
| :- | :--- | :--- | :--- |
| 1.1 | Confirmar cuenta, plan Workers Paid y zona del dominio institucional en Cloudflare | `cf` / dashboard | Cuenta y zona identificadas por el líder. |
| 1.2 | Añadir `.dev.vars*` a `.gitignore` | edición | `git check-ignore backend/.dev.vars` responde. |
| 1.3 | Instalar Wrangler como devDependency en `backend/` y `frontend/` | `npm i -D wrangler` | `npx wrangler --version`. |
| 1.4 | Crear D1 (elegir *location hint* más cercana a Perú) | `wrangler d1 create sms-core --location=<hint>` · `wrangler d1 create sms-audit --location=<hint>` | IDs anotados en `backend/wrangler.jsonc`. |
| 1.5 | Crear KV | `wrangler kv namespace create CACHE` | ID en config. |
| 1.6 | Crear R2 + ciclo de vida `imports/` 7 días | `wrangler r2 bucket create sms-private` · `sms-public` · `sms-backups` | Buckets listados. |
| 1.7 | Crear Queues + DLQ | `wrangler queues create sms-mail` · `sms-mail-dlq` · `sms-jobs` · `sms-jobs-dlq` | Colas listadas. |
| 1.8 | Escribir `backend/wrangler.jsonc` y `frontend/wrangler.jsonc` según `00` §2 | archivos | `wrangler types` genera `Env` sin errores. |
| 1.9 | Cargar secretos (mismos valores de producción para `ENCRYPTION_*`, `DOCUMENT_HMAC_KEY`, `JWT_*`) | `wrangler secret put <NOMBRE>` × 10 | `wrangler secret list` muestra los nombres. |
| 1.10 | Verificar dominio para Email Sending (SPF/DKIM/DMARC) | `/cloudflare-email-service` | Dominio verificado. |

✋ **Compuerta E1:** `autopilot cf verificar --strict` sin errores (detecta secretos en `vars`); `wrangler types` OK.

## Etapa 2 — Esquema D1 y migración de datos/archivos (`/wrangler`, `/support-db`, `/db-guardian`)

| # | Tarea | Hecho cuando |
| :- | :--- | :--- |
| 2.1 | Esquema Drizzle `backend/src/db/schema/*` aplicando las reglas de 03 §0 (73 tablas → 70 en `core` + 3 en `audit`; 9 enums → CHECK; UUID/TIMESTAMPTZ/JSONB → TEXT) | `drizzle-kit generate` produce `database/d1/migrations/{core,audit}/0001_*.sql`. |
| 2.2 | Triggers SQLite: `updated_at`, inmutabilidad de auditoría y de llamados de atención (`RAISE(ABORT)`) | `0002_triggers.sql` revisado. |
| 2.3 | Tablas resumen `rs_asistencia_mensual`, `rs_rendimiento_seccion` | `0003_resumenes.sql`. |
| 2.4 | Columna `nombre_busqueda` normalizada + índices `tenant_id` compuestos | índices presentes en el SQL. |
| 2.5 | Aplicar en local | `wrangler d1 migrations apply sms-core --local` (y `sms-audit`). |
| 2.6 | Script `database/d1/scripts/pg-to-d1.mjs` (transformación de 03 §4) — probado con un volcado **sintético** | Genera lotes ≤ 100 KB / ≤ 100 parámetros. |
| 2.7 | Script `database/d1/scripts/storage-to-r2.mjs` (04 §2) — probado con objetos sintéticos | Checksums coinciden. |
| 2.8 | Ensayo completo en D1 remota de **staging** con datos de prueba | Conteos y checksums por tabla 100 % iguales. |
| 2.9 | Actualizar `docs/bd/db-schema.json`, `DICCIONARIO_BD.md` y `HISTORIAL_CAMBIOS_BD.md` (`/db-guardian`, `/diccionario-datos`) | Documentación viva refleja D1. |

✋ **Compuerta E2:** migraciones aplican limpio en local y remoto (staging); validación de conteos/checksums; bookmark de Time Travel registrado.

## Etapa 3 — Transformación del backend a Workers (`/workers-best-practices`, `/durable-objects`, `/workers-development`)

**3a. Esqueleto (paralelo a E2)**

| # | Tarea | Hecho cuando |
| :- | :--- | :--- |
| 3a.1 | `backend/src/worker.ts` con Hono, `secureHeaders`, CORS restringido, logger JSON sin datos personales | `wrangler dev` responde `/api/v1/health`. |
| 3a.2 | Guardián `tenantDb()` + accesos privilegiados aislados en `src/db/privileged/` + regla lint que prohíbe `env.DB` fuera de `src/db/` | Lint falla si un router usa `env.DB`. |
| 3a.3 | Auth: `jose` (mismos secretos y `alg`), `authenticateJwt`/`requireRoles` como middleware Hono, sesiones D1 + KV, DO `AuthGuard` | Tokens emitidos por el backend actual validan; bloqueo tras N intentos reproduce la regla de 900 s. |
| 3a.4 | DO `NotificationHub` (WebSocket Hibernation, subprotocolo `bearer`, revalidación por alarma cada 60 s) y `AuditChain` | Test E2E: evento publicado llega al socket; sesión revocada cierra con 1008. |
| 3a.5 | Middleware `requireTurnstile(action)` | Test con token de prueba de Turnstile. |

**3b. Port de routers (paralelo por squad tras 3a + E2)**

| Squad | Routers | Notas específicas |
| :--- | :--- | :--- |
| S1 | `auth`, `users`, `audit`, `school`, `health` | `school` incluye plano de control → `/api/v1/ops/*` tras Access. |
| S2 | `attendance`, `credentials`, `guardians`, `notifications` | `sync-batch` vía DO `KioskGate`; fotos a R2 + descarga HMAC. |
| S3 | `grades`, `curriculum`, `academics` + `squad_3_calificaciones` | DO `GradebookRoom`; `PATCH /grades/batch` con `db.batch()`. |
| S4 | `analytics` | Lecturas desde `rs_*`; caché KV. |
| S5 | `documents`, `portal` | `pdf-lib`; `LibretasWorkflow`; verificador público con `DOCUMENT_HMAC_KEY`. |

Reglas de port para cada router: `withTenant` → `tenantDb` + `batch`; `FOR UPDATE` → sentencia condicional / DO (03 §2.3); `ILIKE` → `LIKE` sobre `nombre_busqueda`; `NotificationService.publish` → RPC al DO; correo → `MAIL_QUEUE.send()`; importaciones → `JOBS_QUEUE`.

| # | Tarea transversal | Hecho cuando |
| :- | :--- | :--- |
| 3b.1 | Consumidores `queue()` idempotentes (`sms-mail`, `sms-jobs`) | Reentrega del mismo mensaje no duplica efectos. |
| 3b.2 | Workflows `LibretasWorkflow`, `SiagieExportWorkflow`, `BackupWorkflow` | Ejecución local completa con datos sintéticos. |
| 3b.3 | Prueba de librerías xlsx/zip con archivos reales de importación | Importación correcta **o** decisión documentada de contingencia (Containers). |
| 3b.4 | **Suite de aislamiento multi-tenant**: por cada tabla con `rlsEnabled: true` en `db-schema.json` | 100 % en verde. |
| 3b.5 | Port de tests `backend/tests/*.test.cjs` a Vitest + `@cloudflare/vitest-pool-workers` | Paridad de casos con la suite actual. |

✋ **Compuerta E3:** `npm run lint` y `npm run build` (`tsc`) en `backend/`; suites de integración y aislamiento en verde; ningún `process.env`, `pg`, `redis`, `ws`, `nodemailer` restante (`grep`).

## Etapa 4 — Frontend en Workers (`/nextjs-on-cloudflare`, `/turnstile-spin`, `/web-perf`, protocolo PrimeReact Guardian)

| # | Tarea | Hecho cuando |
| :- | :--- | :--- |
| 4a.1 | (Paralelo desde E1) `npx skills add cloudflare/vinext` y ejecutar el chequeo de compatibilidad de `migrate-to-vinext` | Informe de compatibilidad; decisión vinext u OpenNext registrada en SDD. |
| 4.2 | Migrar build a vinext; conservar `redirects`; eliminar `rewrites` a `127.0.0.1:3001` | Build de vinext OK. |
| 4.3 | Proxy `/api/v1/*` (incl. upgrade WebSocket) por Service Binding `API` | Login y WebSocket funcionan en `wrangler dev` con ambos Workers. |
| 4.4 | `vercel.json` → `frontend/public/_headers` + HSTS + CSP report-only | Cabeceras presentes en respuesta. |
| 4.5 | Loader de `next/image` sobre Cloudflare Images / `sms-public` | Imágenes del portal en AVIF/WebP. |
| 4.6 | Widget Turnstile en 7 formularios (05) — UI según PrimeReact Guardian | `audit_primereact.py` sin hallazgos nuevos. |
| 4.7 | Beacon de Web Analytics solo en `(landing)` | No aparece en `/intranet/*`. |

✋ **Compuerta E4:** `npm run lint` + `npm run build` en `frontend/`; inspección visual de landing, login, kiosco y planilla en desktop/móvil; kiosco offline sincroniza contra `sms-api`.

## Etapa 5 — Seguridad, WAF, DNS y SSL (`/cloudflare`, `/cloudflare-one`)

| # | Tarea | Hecho cuando |
| :- | :--- | :--- |
| 5.1 | SSL/TLS **Full (strict)**, Always Use HTTPS, TLS mín. 1.2, TLS 1.3, HSTS | Verificado en dashboard. |
| 5.2 | WAF Managed + OWASP en `log` (1 semana) → `block` | Sin falsos positivos en flujos críticos. |
| 5.3 | Reglas de Rate Limiting: `/api/v1/auth/*`, `/api/v1/public/verify/*` | Reglas activas. |
| 5.4 | API Shield Schema Validation con `packages/contracts/openapi` (si el plan lo permite) | Modo `log` sin violaciones legítimas. |
| 5.5 | Zero Trust Access para previews y `/api/v1/ops/*` + validación de `Cf-Access-Jwt-Assertion` en el Worker | Acceso anónimo a `/ops/*` → 403. |
| 5.6 | Page Shield, Early Hints, Speed Brain, Email Obfuscation, Hotlink Protection | Toggles activos. |
| 5.7 | Email Routing (`contacto@`, `mesadepartes@`) | Correo de prueba reenviado. |
| 5.8 | `workers_dev: false` en producción | `*.workers.dev` no responde. |

✋ **Compuerta E5:** escaneo de cabeceras y TLS correcto; Access verificado.

## Etapa 6 — Agente Verificador (bucle hasta 100 %)

| Control | Criterio |
| :--- | :--- |
| Build/typecheck | `lint` + `build` verdes en `frontend/` y `backend/`. |
| Guardrails | `autopilot cf verificar --strict` sin errores. |
| Smoke tests en staging | `/api/v1/health`, login (+Turnstile), `sync-batch`, WebSocket de notificaciones, `PATCH /grades/batch`, generación de una libreta, `GET /public/verify/:token` de un QR **emitido por el sistema actual**. |
| Aislamiento | Suite multi-tenant 100 %. |
| Datos | Conteos y checksums origen ↔ D1; descifrado de identidades; fotos accesibles desde R2. |
| Rendimiento | Kiosco < 200 ms p95 en `sync-batch` (trazas de Workers). |
| Seguridad | Cero secretos en Git/`vars`; SSL Full (strict); `siteverify` validado en servidor. |

Cualquier fallo vuelve a la etapa responsable; solo con todo en verde se pasa a la Etapa 7.

## Etapa 7 — Corte y cierre (requiere autorización explícita del líder)

1. Ventana de congelamiento anunciada; modo solo-lectura en el sistema actual.
2. Volcado final PostgreSQL + copia final Supabase Storage → transformación → carga D1/R2 (scripts de E2).
3. Validación de conteos/checksums (repetición de E2.8 con datos reales).
4. Bookmark de Time Travel post-carga registrado.
5. Apuntar el dominio a `sms-web` (Custom Domain) — **reversible** reapuntando a Vercel mientras el sistema anterior siga intacto.
6. Smoke tests de producción (mismos de E6).
7. Observación 7 días; luego retirar Vercel, PostgreSQL, Redis y Supabase, y revocar sus credenciales.
8. Registro: expediente `SDD-2026-NNN` completo, `CHANGELOG.md`, `TRAZABILIDAD.md`, `VERSIONES.md`, `/db-guardian` y actualización de `toolkit.config.json` (`cloud.provider: cloudflare`, `databases: ["Cloudflare D1"]`).

### Reversión por etapa

| Etapa | Cómo revertir |
| :--- | :--- |
| 1–6 | Nada en producción cambió; descartar recursos o seguir iterando en `cloudflare`. |
| 7 antes de retirar lo anterior | Reapuntar DNS al despliegue anterior; datos nuevos creados en D1 durante la ventana se re-exportan manualmente. |
| Error de datos en D1 | `wrangler d1 time-travel restore sms-core --bookmark=<id>`. |
| Despliegue defectuoso | `wrangler rollback` (versiones de los últimos 30 días). |

## Esfuerzo estimado (orientativo)

| Etapa | Esfuerzo relativo | Camino crítico |
| :--- | :---: | :---: |
| 1 | Bajo | |
| 2 | Alto | ✔ |
| 3 | **Muy alto** (98 endpoints, 136 bloques transaccionales) | ✔ |
| 4 | Medio | |
| 5 | Bajo | |
| 6 | Medio | ✔ |
| 7 | Bajo (ventana corta) | ✔ |
