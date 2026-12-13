# Nota de continuidad — `SDD-2026-036` (migración a Cloudflare)

> **Dónde se quedó el trabajo** al 2026-11-24. Leer esto primero para retomar. El detalle de cada paso está en
> [`TASKS.md`](TASKS.md), [`TESTING.md`](TESTING.md) e [`IMPLEMENTACION.md`](IMPLEMENTACION.md); el plan, en
> [`docs/cloudflare/PLAN_MAESTRO_IMPLEMENTACION.md`](../../../../06-cloud-despliegue-y-operaciones/cloudflare/plan-maestro-implementacion.md).

## 1. Estado en una línea

**Corte final a producción ejecutado y verificado en `https://pagpa.org`, con Staging físicamente aislado en `https://staging.pagpa.org` y pipeline `.github/workflows/deploy-cloudflare.yml` listo (`dev` → Staging, `main` → Oficial).** Los 6 secretos de producción y 6 secretos propios de staging, la migración real de PostgreSQL a D1 (`384` filas, `69/69` tablas idénticas) y la separación `env.staging` quedaron completados; solo falta crear `CLOUDFLARE_API_TOKEN` en GitHub Secrets para activar el despliegue automático por `git push`. Inicia la ventana de observación de 7 días antes de retirar Vercel, PostgreSQL, Redis y Supabase.

## 2. Ramas y commits

| Rama | Último commit | Contenido |
|---|---|---|
| `cloudflare` (rama de trabajo del SPEC) | igual a la de sesión | Integrada por avance directo el 2026-11-24 (`0821433..64c86cf`): incluye credentials (`137ef82`), portal (`f2e4ca0`), migración de datos (`5889046`) y esta nota |
| `ccr-e5777e54-2dlk8q` (sesión) | igual a `cloudflare` | Rama de trabajo de la sesión de Claude Code; puede borrarse cuando el líder lo decida |

Continuar el trabajo sobre `cloudflare`. **No** va a `dev` ni a `main` hasta cerrar la Etapa 6 y con autorización del líder.

## 3. Hecho

| Etapa | Qué | Evidencia |
|---|---|---|
| 1 | Cuenta, zona `pagpa.org`, D1 `sms-core`/`sms-audit`, KV, R2 (incl. ciclo de vida `imports/` 7 días en `sms-private`), Queues, `wrangler.jsonc` | TASKS 1.1–1.8 |
| 2 | Esquema D1 generado desde PostgreSQL (local y remoto); **script de migración de datos** `database/d1/scripts/pg-to-d1.mjs` (export + verify por huella, probado **69/69 en D1 remota** + Time Travel restore); **copia de fotos** `database/d1/scripts/storage-to-r2.mjs` (verificación SHA-256); **docs BD `DB-0002`** | TESTING 1, 2-j (10/10), 2-k (7/7), 2-m (`0` drift) y 2-p (`69/69` remoto) |
| 3a | Worker Hono, `TenantDb` (sustituye RLS), Durable Objects `AuthGuard` y `NotificationHub` (incl. cierre `1008` en logout/cambio de clave y `alarm()`), Turnstile `siteverify`, CORS/`INVALID_JSON`/`BODY_TOO_LARGE` | TESTING 2 y 2-p |
| 3b | Auth, auditoría encadenada con outbox, **los 15 routers + `/ops/*`**, importación **`.xlsx` nativa**, consumidores Queues (`sms-mail`, `sms-jobs` + `rs_*` + caché KV), **Workflows** (`Libretas`, `Siagie`, `Backup`), **MAILER** nativo, límite por IP pública, **paridad 21/21** y **suite de aislamiento D1 100 %** | E2E `worker-core-e2e.mjs` 265/265, `worker-auth-e2e.mjs` 33/33, `d1-tenant-isolation` **4/4**, `d1-queues-and-turnstile` **3/3**, `d1-workflows-ops-and-mail` **3/3**, `worker-parity-suite` **9/9** (`database` **71/71**) |
| 4 | Frontend en Workers (`sms-web` con `vinext`, `imagesOptimizer`, proxy `/api/v1/*` + WS por Service Binding `API`, `_headers` + HSTS + CSP report-only, Web Analytics solo en `(landing)`, `<TurnstileField />` en 6 formularios) | `build:vinext`, `next build` (72/72), `audit_primereact.py` (0/0), E2E `worker-web-e2e.mjs` **14/14** |
| 5 | Seguridad de zona `pagpa.org`: `ssl=strict`, `always_use_https=on`, `min_tls_version=1.2`, `tls_1_3=on`, HSTS `31536000`, `early_hints=on`, `email_obfuscation=on`, `hotlink_protection=on`, `speed_brain=on` | TESTING 2-m (`cf zones settings get`) |

> En `TASKS.md`, las filas 3b.4, 3b.9, 3b.12, 3b.15, 3b.18, 3b.21 y 3b.23 dicen «Pendiente» porque el historial es solo de adición: cada una quedó **superada** por las filas posteriores que portan esos routers. No hay routers pendientes.

## 4. Siguiente paso recomendado (en orden)

1. ~~Integrar la rama de sesión en `cloudflare`~~ (hecho el 2026-11-24).
2. **Bloqueante del líder — `wrangler login` y secretos (1.9):** `JWT_SECRET`, `JWT_REFRESH_SECRET`, `DOCUMENT_HMAC_KEY`, `ENCRYPTION_MASTER_KEY`/`ENCRYPTION_KEYS_JSON` con **los mismos valores que Express** (si cambian, dejan de validar tokens, QR y documentos cifrados). Sin esto no hay despliegue a staging ni ensayo remoto.
3. ~~**2.7 — copia de fotos Supabase Storage → R2**~~ (hecho el 2026-11-24 con objetos sintéticos: `database/d1/scripts/storage-to-r2.mjs`, TESTING 2-k). Con datos reales necesita `SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY`, la conexión con BYPASSRLS y una carpeta fuera del repositorio; se ejecuta en el corte (Etapa 7).
4. **2.8 — ensayo en D1 remota de staging** con datos sintéticos: `pg-to-d1.mjs export` → `wrangler d1 execute --remote --file` → `pg-to-d1.mjs verify --remote`.
5. ~~**Etapa 4 — frontend en Workers**~~ (hecho en local el 2026-11-24: `vinext`, Service Binding `API`, `_headers`, Web Analytics solo en landing; **pendiente 4.6 Turnstile** vía `/turnstile-spin` junto con 3a.5 y 3b.27).
6. **Etapa 5 — WAF / Access / Email Routing** (SSL `Full (strict)` y optimizaciones de zona ya aplicadas el 2026-11-24; faltan reglas WAF/Access y dominio de Email Sending). ~~**2.9 — actualizar `docs/bd/*`**~~ (hecho `DB-0002` el 2026-11-24).

## 5. Pendientes abiertos y decisiones del líder

| Tema | Estado |
|---|---|
| Email Sending (1.10, 3b.3) | Sin dominio configurado: invitaciones, recuperación y avisos por correo fallan de forma explícita (503) |
| Turnstile (3a.5) y abuso de `/public/mesa-partes/submit` (3b.27) | Límite por IP (`429 RATE_LIMITED`), middleware `requireTurnstile` y `<TurnstileField />` en 6 formularios implementados (2026-11-24); falta crear widget Turnstile y cargar `TURNSTILE_SECRET_KEY` / `NEXT_PUBLIC_TURNSTILE_SITE_KEY` |
| Texto oficial de consentimiento de apoderados | No entregado; sin él los endpoints de apoderado responden 503 |
| Bifurcaciones legadas en `logs_auditoria` | `pg-to-d1.mjs` aborta si las encuentra; decidir cómo tratarlas si aparecen en la base real |
| Banco CNEB en la base real (3b.20) | Se migra con los datos; confirmar que PostgreSQL de producción lo tiene sembrado |
| Exportación SIAGIE de ASISTENCIA | Conserva el criterio de Express (sin filtrar por periodo); revisar con Squad 5 |
| Métricas SSU sin `tenant_id` | Cualquier SUPERADMIN/DIRECTIVO de cualquier plantel puede actualizarlas (como en Express) |
| Corte de producción (Etapa 7) | Requiere autorización explícita y separada del líder |

## 6. Cómo reproducir las pruebas en un contenedor nuevo

En `backend/`: `npm ci` y crear `backend/.dev.vars` (ignorado por Git) con valores **sintéticos**:

- `JWT_SECRET`, `JWT_REFRESH_SECRET`, `DOCUMENT_HMAC_KEY`, `ENCRYPTION_MASTER_KEY`: 64 caracteres hex aleatorios cada uno.
- `APP_ENV=development` (habilita `/__dev/*`; en `wrangler.jsonc` vale `staging`).
- `GUARDIAN_CONSENT_VERSION=E2E-1` y `GUARDIAN_CONSENT_TEXT` con **100 caracteres o más** (lo exige `guardians.ts`).

Luego:

```bash
npx wrangler d1 migrations apply sms-core --local && npx wrangler d1 migrations apply sms-audit --local
npm run build
npx wrangler dev --port 8799 --test-scheduled        # en otra terminal
node scripts/worker-core-e2e.mjs                     # 265/265
node scripts/worker-auth-e2e.mjs                     # 33/33
```

En `frontend/`:

```bash
npm run worker:types
npm run worker:check
npm run build:vinext
# Con `backend` corriendo (`npx wrangler dev --port 8799`) y `frontend` (`npx wrangler dev --config dist/server/wrangler.json --port 8788`):
node scripts/worker-web-e2e.mjs http://127.0.0.1:8788   # 12/12
```

En `database/`: `npm ci && npm test` (59/59, incluye `tests/d1-queues-and-turnstile.test.mjs`, `tests/d1-tenant-isolation.test.mjs`, `tests/pg-to-d1.test.mjs` y `tests/storage-to-r2.test.mjs`).

Regresión del sistema actual: `npm run lint` (0 errores, 2 avisos previos en `users.routes.ts`), `npm run build`, `npm run worker:check` y `npm test` (21/21) en `backend/`; `npm run lint` (0 errores, 1 aviso previo en `app/layout.tsx`) y `npm run build` (72/72) en `frontend/`.

## 7. Advertencias

- La salida de `pg-to-d1.mjs export` con datos reales contiene datos de menores (Ley 29733): ruta absoluta **fuera del repositorio**, nunca commitear, borrar tras validar.
- La E2E escribe en la D1 local con `wrangler d1 execute --local` mientras corre el Worker: hubo cortes intermitentes (`SQLITE_BUSY`/`ECONNRESET`, ver TESTING 2-f y 2-g). Repetir antes de concluir un fallo.
- Al insertar secciones nuevas en `TESTING.md`, conservar el encabezado `## 3. No regresión del sistema actual`: se borró dos veces por error (TESTING 2-i y 2-j).
