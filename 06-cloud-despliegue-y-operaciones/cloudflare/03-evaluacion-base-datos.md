# 03. Evaluación Base de Datos Cloudflare — school-management-system

> **Rama:** `cloudflare` · **Fecha:** 2026-11-23 · **Fase:** 2 (`/cl-flare #crear`)
> **Restricción del usuario:** migrar **100 % a Cloudflare D1**; Hyperdrive y PostgreSQL externos quedan descartados.
> **Skills oficiales consultadas:** `/wrangler`, `/cf-cli`, `/cloudflare-app-bootstrap`, `/workers-best-practices`.
> **Fuente viva:** `docs/bd/db-schema.json` (73 tablas, 186 relaciones, 9 enums) y `database/migrations/*.sql` (21 archivos, 3 013 líneas).

## 0. Inventario de dialecto PostgreSQL (medido en `database/migrations`)

| Característica PostgreSQL | Ocurrencias | ¿Existe en D1/SQLite? | Conversión |
| :--- | ---: | :--- | :--- |
| RLS (`ENABLE ROW LEVEL SECURITY` / `CREATE POLICY`) | 19 / 16 | **No** | Aislamiento multi-tenant en la capa de datos (§2). |
| `set_config('app.tenant_id')` + `current_setting` | 6 | No | Contexto de tenant explícito en cada consulta. |
| Funciones PL/pgSQL (31, 15 `SECURITY DEFINER`) | 31 | No (sin procedimientos) | TypeScript en el Worker o triggers SQLite simples. |
| Triggers | 41 | Sí (cuerpo SQL, sin PL/pgSQL) | `updated_at`, bloqueo de borrado/edición → triggers SQLite con `RAISE(ABORT, …)`; el resto → TypeScript. |
| `CREATE TYPE … AS ENUM` | 9 | No | `TEXT` + `CHECK (col IN (...))`. |
| `UUID` + `gen_random_uuid()` | 25 | No | `TEXT` PK; `crypto.randomUUID()` en el Worker. |
| `TIMESTAMPTZ` | 78 | No (sin tipo fecha) | `TEXT` ISO-8601 UTC (`2026-11-23T14:05:00.000Z`); `DATE` → `TEXT YYYY-MM-DD`. |
| `JSONB` | 22 | Extensión JSON sí | `TEXT` con `CHECK (json_valid(col))`; funciones `json_extract`. |
| `pg_trgm` + índices GIN de nombres | 2 índices | No | Columna `nombre_busqueda` normalizada (minúsculas, sin tildes) + índice B-tree, o tabla FTS5 para búsqueda de personas. |
| `ILIKE` (backend) | 7 | No | `LIKE` sobre la columna normalizada. |
| Vistas materializadas (`vm_asistencia_mensual`, `vm_rendimiento_seccion`) | 2 | No | Tablas resumen recalculadas por Cron/Queue (§3). |
| Particionado `logs_auditoria` por rango | 1 | No | Base D1 separada `sms-audit` + archivado anual a R2. |
| `SERIAL` / `BIGSERIAL` | 5+ | Sí (`INTEGER PRIMARY KEY`) | `INTEGER PRIMARY KEY AUTOINCREMENT`. |
| `pgcrypto` (`digest`, etc.) | 7 | No | Web Crypto (`crypto.subtle.digest`) en el Worker. |
| Arrays (`text[]`, `ANY($1)`) | 42 / 6 | No | JSON `TEXT` o tabla puente; `IN (?, ?, …)` con lotes ≤ 100 parámetros. |
| `GENERATED ALWAYS` | 2 | Sí (columnas generadas) | Conversión directa de la expresión. |
| `ON CONFLICT … DO UPDATE` (backend) | 22 | Sí (upsert SQLite) | Directa (`excluded.col`). |
| `RETURNING` | frecuente | Sí | Directa. |
| `SELECT … FOR UPDATE` (backend) | 25 | **No** | Sentencias atómicas condicionales, `batch()` o serialización en Durable Object (§2.3). |
| Transacciones interactivas `BEGIN…COMMIT` (`withTenant`, 136 usos) | 136 | **No desde Workers** | `db.batch([...])` (atómico, auto-commit) + diseño de escrituras en un solo lote. |
| `date_trunc` / `interval` / `generate_series` | 10 | Parcial | `strftime`, `date(…, '+N days')`, CTE recursivo. |

> **Conclusión:** la migración a D1 es viable pero **no es un cambio de driver**: implica rediseñar el aislamiento multi-tenant (RLS → aplicación), las transacciones (136 bloques) y 31 funciones. Es el camino crítico del Plan Maestro.

---

## 1. Tecnologías evaluadas

### Cloudflare D1

* **Estado de Decisión:** SELECCIONADA
* **Skill Oficial Consultada:** `/wrangler`, `/cf-cli`, `/workers-best-practices`
* **Descripción Técnica:** base SQLite serverless gestionada, accedida por binding desde Workers, con réplicas de lectura opcionales (Sessions API).
* **Caso de Uso en el Sistema:** dos bases:
  1. `sms-core` — las 70 tablas operativas (identidad, matrícula, asistencia, notas, documentos, portal).
  2. `sms-audit` — `logs_auditoria`, `grade_audit_history`, `expedientes_movimientos` (solo-adición, alto volumen), para que el crecimiento de auditoría no consuma el tope de 10 GB de la base operativa.
* **Justificación de Ingeniería:** cumple la restricción 100 % nativa; sin pool de conexiones ni credenciales de BD; el tamaño de un sistema escolar de pocos planteles cabe holgadamente en 10 GB.
* **Parámetros y Límites (verificados 2026-11-23):** 10 GB por base (Paid, no ampliable); 100 parámetros enlazados por consulta; sentencia ≤ 100 KB; fila/string/BLOB ≤ 2 MB; 100 columnas por tabla; 30 s por consulta **y por `batch()` completo**; 1000 consultas por invocación (un `batch` cuenta como una); 6 conexiones simultáneas; **cada base procesa una consulta a la vez** (monohilo).
* **Cómo se Implementaría:** `wrangler d1 create sms-core` y `wrangler d1 create sms-audit` (elegir la *location hint* disponible más cercana a Perú al crearlas; no se puede cambiar después). Bindings `DB` y `AUDIT_DB` con `migrations_dir`.

### D1 Time Travel

* **Estado de Decisión:** SELECCIONADA
* **Skill Oficial Consultada:** `/wrangler`
* **Descripción Técnica:** restauración punto-en-el-tiempo con granularidad de minuto.
* **Caso de Uso en el Sistema:** recuperación ante error operativo (p. ej. cierre de notas o importación de nómina defectuosa).
* **Justificación de Ingeniería:** reemplaza los backups `pg_dump` sin infraestructura adicional.
* **Parámetros y Límites:** retención 30 días (Paid) / 7 días (Free). Para retención legal mayor (actas, auditoría) se añade exportación nocturna a R2 `sms-backups` mediante Workflow (ver 05).
* **Cómo se Implementaría:** `wrangler d1 time-travel info sms-core` antes de cada migración (registrar el bookmark en el expediente SDD) y `wrangler d1 time-travel restore sms-core --bookmark=<id>` como procedimiento de reversión.

### D1 Migrations Engine

* **Estado de Decisión:** SELECCIONADA
* **Skill Oficial Consultada:** `/wrangler`
* **Descripción Técnica:** migraciones SQL numeradas aplicadas con `wrangler d1 migrations apply`, registradas en la tabla `d1_migrations`.
* **Caso de Uso en el Sistema:** reemplaza `node-pg-migrate`. Nueva carpeta `database/d1/migrations/` (la carpeta PostgreSQL actual se conserva intacta como fuente histórica).
* **Justificación de Ingeniería:** flujo nativo `--local` / `--remote`, compatible con CI y previews.
* **Parámetros y Límites:** cada archivo se aplica como lote; cada sentencia ≤ 100 KB.
* **Cómo se Implementaría:** `migrations_dir: "../database/d1/migrations/core"` (binding `DB`) y `"../database/d1/migrations/audit"` (binding `AUDIT_DB`); ver §4.

### Drizzle ORM (+ drizzle-kit)

* **Estado de Decisión:** SELECCIONADA
* **Skill Oficial Consultada:** `/workers-best-practices`
* **Descripción Técnica:** ORM/query builder tipado con driver `drizzle-orm/d1` y soporte de `db.batch()`.
* **Caso de Uso en el Sistema:** capa de datos de `sms-api`; esquema TypeScript único que genera las migraciones D1 y los tipos de fila.
* **Justificación de Ingeniería:** permite implementar el **guardián de tenant** (§2) como función de construcción de consultas, en vez de depender de la disciplina en 136 bloques SQL a mano. drizzle-kit genera SQL de migración para el directorio D1.
* **Parámetros y Límites:** respetar el límite de 100 parámetros en inserciones masivas (fragmentar lotes).
* **Cómo se Implementaría:** `backend/src/db/schema/*.ts` por squad; `drizzle.config.ts` con `dialect: 'sqlite'`, `driver: 'd1-http'` para generar; consultas crudas puntuales con `sql\`\``.

### Kysely

* **Estado de Decisión:** DESCARTADA
* **Skill Oficial Consultada:** `/workers-best-practices`
* **Descripción Técnica:** query builder tipado con dialectos D1 de la comunidad.
* **Caso de Uso en el Sistema:** no se usa; Drizzle cubre esquema + migraciones + batch en una sola herramienta.
* **Justificación de Ingeniería:** usar dos herramientas duplicaría la fuente de verdad del esquema.
* **Parámetros y Límites:** N/A.
* **Cómo se Implementaría:** N/A.

### Hyperdrive

* **Estado de Decisión:** DESCARTADA
* **Skill Oficial Consultada:** `/cloudflare`
* **Descripción Técnica:** pool de conexiones y caché para PostgreSQL/MySQL **externos**.
* **Caso de Uso en el Sistema:** **excluido por la restricción arquitectónica del usuario** (sin bases externas).
* **Justificación de Ingeniería:** sería la ruta de menor esfuerzo (conserva RLS, funciones y transacciones), pero exige mantener PostgreSQL fuera de Cloudflare. Se documenta como alternativa rechazada para que el trade-off quede registrado: D1 cuesta un rediseño de datos a cambio de eliminar el servidor de BD.
* **Parámetros y Límites:** N/A.
* **Cómo se Implementaría:** N/A.

### D1 Read Replication (Sessions API)

* **Estado de Decisión:** DESCARTADA (fase 1) — se reevalúa con métricas
* **Skill Oficial Consultada:** `/workers-best-practices`
* **Descripción Técnica:** réplicas de lectura con consistencia secuencial por sesión mediante `withSession()` y bookmarks.
* **Caso de Uso en el Sistema:** los usuarios están concentrados en una región (Ayacucho); la latencia al primario es uniforme y las réplicas no reducen tiempo significativo.
* **Justificación de Ingeniería:** añadir bookmarks en 98 endpoints aumenta complejidad sin beneficio medido. Se activa solo si los dashboards de analítica (Squad 4) saturan el primario monohilo.
* **Parámetros y Límites:** requiere usar Sessions API para que haya lecturas en réplicas.
* **Cómo se Implementaría:** `env.DB.withSession('first-unconstrained')` solo en `/api/v1/analytics/*`.

---

## 2. Estrategia multi-tenant sin RLS

### 2.1 Modelo elegido: base compartida + guardián de tenant obligatorio

| Opción | Decisión | Motivo |
| :--- | :--- | :--- |
| Una base D1 por institución | Descartada | Los bindings D1 son estáticos: cada plantel nuevo exigiría redespliegue; consultas transversales de SUPERADMIN imposibles. |
| Un Durable Object SQLite por institución | Descartada | Contradice "BD en D1"; complica analítica entre planteles. |
| **Base compartida `sms-core` con `tenant_id` en todas las tablas** | **Seleccionada** | Mismo modelo de datos actual; aislamiento trasladado de RLS a código verificable. |

### 2.2 Reglas del guardián (sustituyen las 16 políticas RLS)

1. Toda consulta se construye con `tenantDb(env.DB, ctx.tenantId)`, que añade `WHERE tenant_id = ?` a `select/update/delete` y fija `tenant_id` en `insert`. **No se exporta el binding `DB` crudo** a los routers.
2. Regla ESLint/`grep` en CI: prohibido `env.DB.prepare(` fuera de `backend/src/db/`.
3. Las 15 funciones `SECURITY DEFINER` (resolución silenciosa de tenant, provisión de operador) pasan a `backend/src/db/privileged/*.ts`, únicas rutas con acceso sin tenant, auditadas.
4. **Suite de pruebas de aislamiento:** por cada tabla con `rlsEnabled: true` en `db-schema.json`, un test que crea dos tenants y verifica que el tenant B no ve, edita ni borra filas del A (equivale a la evidencia que hoy da `assertRuntimeRole`).
5. Índices compuestos que empiezan por `tenant_id` en todas las tablas consultadas por tenant.

### 2.3 Transacciones y bloqueos

| Patrón actual | Patrón D1 |
| :--- | :--- |
| `withTenant` con varias escrituras | Construir todas las sentencias y ejecutar `db.batch([...])` (atómico: si una falla, se revierte el lote). |
| Lectura → decisión → escritura | Sentencia condicional única (`UPDATE … WHERE version = ? RETURNING …`, control optimista con columna `version`). |
| Correlativos (`expedientes_correlativos`) con `FOR UPDATE` | `UPDATE … SET n = n + 1 … RETURNING n` (D1 ejecuta una consulta a la vez, la sentencia es atómica). |
| Sincronización masiva de asistencia | Serializada por el DO `KioskGate` por sede + `INSERT … ON CONFLICT DO NOTHING` con clave idempotente. |
| Cadena de auditoría con hash (`fn_verificar_cadena_auditoria`, `fn_prevent_audit_tampering`) | Hash SHA-256 en el Worker; inserciones serializadas por el DO `AuditChain` (uno por tenant) para que el "hash anterior" sea único; triggers SQLite `BEFORE UPDATE/DELETE … RAISE(ABORT)` mantienen la inmutabilidad. |
| Lotes grandes (> 30 s o > 100 parámetros) | Fragmentar en lotes y encolar en Queues (05). |

---

## 3. Vistas materializadas → tablas resumen

| Vista PostgreSQL | Tabla D1 | Refresco |
| :--- | :--- | :--- |
| `vm_asistencia_mensual` (`fn_refrescar_asistencia_mensual`) | `rs_asistencia_mensual` | Cron Trigger nocturno + mensaje a Queue tras cada `sync-batch` (recalcula solo sección/mes afectados). |
| `vm_rendimiento_seccion` | `rs_rendimiento_seccion` | Mensaje a Queue tras `PATCH /grades/batch` y cierre de periodo. |

---

## 4. Plan de conversión del esquema y de los datos

1. **Generar el esquema SQLite** desde `docs/bd/db-schema.json` + migraciones, aplicando la tabla de §0; resultado revisado a mano: `database/d1/migrations/core/0001_core.sql` (tablas, CHECK de enums, índices `tenant_id`), `core/0002_triggers.sql`, `core/0003_resumenes.sql`; `database/d1/migrations/audit/0001_audit.sql`.
2. **Orden de creación** respetando FKs (186 relaciones) y `PRAGMA defer_foreign_keys = ON` dentro de los lotes de carga.
3. **Extracción de datos:** `pg_dump --data-only --column-inserts` desde la instancia actual (local/Supabase) **una sola vez, en ventana de congelamiento**.
4. **Transformación** (script `database/d1/scripts/pg-to-d1.mjs`): UUID→texto, `timestamptz`→ISO UTC, `jsonb`→texto JSON, arrays→JSON, `storage:<bucket>/<ruta>`→`r2:<clave>`; agrupar `INSERT` en archivos ≤ 100 KB por sentencia y ≤ 100 parámetros.
5. **Carga:** `wrangler d1 execute sms-core --remote --file=<lote>.sql` en orden.
6. **Validación:** conteo de filas por tabla y checksum (SHA-256 de filas ordenadas por PK) origen vs destino; suite de aislamiento de §2.2; descifrado de identidades con `ENCRYPTION_KEYS_JSON`.
7. **Reversión:** bookmark de Time Travel previo + PostgreSQL original intacto hasta cerrar la Etapa 6.

> **Datos personales:** el volcado contiene datos de menores (Ley 29733). Se procesa solo en el equipo autorizado, nunca se commitea y se elimina tras la validación.
