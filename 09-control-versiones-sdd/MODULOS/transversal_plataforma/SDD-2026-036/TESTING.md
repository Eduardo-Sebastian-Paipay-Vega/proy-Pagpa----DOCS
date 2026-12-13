# Pruebas — `SDD-2026-036`

> Solo resultados observados el 2026-11-23 en la rama `cloudflare`. Nada de staging remoto: el Worker **no está desplegado** todavía.

## 1. Esquema D1

| Prueba | Comando | Resultado |
|---|---|---|
| Generación desde PostgreSQL real (21 migraciones + 1 contract en PGlite) | `node d1/scripts/pg-schema-to-d1.mjs` (en `database/`) | 68 tablas core (incl. 2 `rs_*`), 3 audit, 80 índices, 31 triggers; autoverificación SQLite en memoria `OK` |
| Aplicación local | `npx wrangler d1 migrations apply sms-core --local` / `sms-audit` | 4 + 2 migraciones ✅ |
| Aplicación remota | `cf d1 migrations apply <id> --dir …` | 4 + 2 migraciones ✅; `roles` = 12, `permisos_core` = 20 |
| Bookmarks Time Travel previos a migrar | `cf d1 time-travel get-bookmark` | `sms-core`: `00000001-00000000-0000512c-aa97bd52245793064092e2082b58570f`; `sms-audit`: `00000001-00000000-0000512c-4f8137a95ad43324c252125658173677` |

## 2. Worker `sms-api` en `workerd` local (`wrangler dev --var APP_ENV:development`)

| Prueba | Resultado |
|---|---|
| `GET /api/v1/health` | 200; D1 core, D1 audit, KV y R2 `CONNECTED`; cabecera HSTS presente |
| Ruta no portada (`PATCH /api/v1/grades/batch`) | 501 `NOT_MIGRATED` (sobre ADR-005) |
| Ruta inexistente | 404 `NOT_FOUND` |
| Alta de institución (port de 3 triggers PL/pgSQL) | usuario `sistema` INACTIVO = 1, configuración = 1, permisos sembrados = 76 |
| **Paridad con PostgreSQL** (mismo alta en PGlite con migraciones originales) | PostgreSQL: 76 permisos, 1 configuración → **idéntico** |
| Aislamiento `TenantDb` (tenants A y B, tabla `sedes`) | A ve 1; B ve 0; UPDATE de B afecta 0; DELETE de B afecta 0; fila de A intacta |
| Escritura cruzada / cambio de `tenant_id` / > 100 parámetros | rechazados: `CROSS_TENANT_WRITE`, `TENANT_ID_IMMUTABLE`, `D1_TOO_MANY_PARAMS` |
| Atomicidad `batch()` (2.ª sentencia viola UNIQUE) | `rolled_back`, 0 filas residuales |
| Triggers de inmutabilidad en `sms-audit` | 4 presentes (`logs_auditoria`, `squad3_grade_audit_history` × UPDATE/DELETE) — existencia verificada, no disparados con filas |
| DO `AuthGuard` (6 intentos) | bloqueado solo en el 6.º; tras `reset()` el contador vuelve a 1 |

## 2b. Etapa 3b — auditoría y autenticación (2026-11-23, local)

| Prueba | Comando | Resultado |
|---|---|---|
| Corrección `logs_auditoria` | `wrangler d1 migrations apply sms-audit --local`; `cf d1 migrations apply …` | `0003` y `0004` ✅ local y remoto; INSERT sin id devuelve `id = 1`; DELETE sigue bloqueado (`REGISTRO_INMUTABLE`). Bookmark remoto previo: `00000002-00000000-0000512c-19bdd455f1a5bd15ad3c188a7804c345` |
| Paridad de la cadena con PostgreSQL | `node d1/scripts/paridad-auditoria.mjs` (en `database/`) | **7/7** casos idénticos a la función real `fn_auditoria_contenido` en PGlite (escala `numeric`, exponentes, `-0`, claves repetidas y orden jsonb, Unicode/emoji, escapes de control, IPv6 comprimida e IPv4 encapsulada) |
| Paridad bcrypt | `node d1/scripts/paridad-bcrypt.mjs` | pgcrypto genera `$2a$12$`; bcryptjs verifica el hash de pgcrypto y rechaza una clave errónea; pgcrypto verifica el hash de bcryptjs |
| E2E `/api/v1/auth` en `workerd` | `node scripts/worker-auth-e2e.mjs` (en `backend/`, con `wrangler dev` y `.dev.vars` local) | **33/33**: login por usuario, correo y DNI (resolución silenciosa); cookie HttpOnly/Strict/`/api/v1/auth`; `/me` con roles y permisos; `TENANT_MISMATCH`; token alterado y audiencia equivocada rechazados; **JWT de `jsonwebtoken` (Express) aceptado por el Worker y viceversa**; rotación del refresh; reutilización → familia revocada; logout invalida el access; activación de un solo uso y login con la nueva clave; forgot → 202; 6.º intento → 429; router no portado → 501; cadena íntegra con `LOGIN_FAILED`, `LOGIN`, `REFRESH_REUSE`, `LOGOUT`, `ACTIVACION` |
| Autoprueba previa (`/__dev/selftest`) | `curl` | sin cambios: aislamiento, atomicidad, inmutabilidad y AuthGuard OK |
| Regla ESLint de acceso a D1 | `npx eslint src/worker` | detectó el sondeo de salud de `index.ts` (movido a `db/health.ts`); 0 errores |

**Defecto encontrado y corregido durante la prueba:** en D1, `meta.changes` incluye las filas que tocan los triggers `updated_at`, así que un UPDATE de una fila reporta 2. La rotación del refresh y el canje de enlaces se daban por fallidos (primera corrida: 27/33). Ahora se comprueban con `RETURNING`.

## 2-b. Routers `audit`, `school` y `users` (2026-11-23)

| Prueba | Comando | Resultado |
|---|---|---|
| Migración `core/0005` | `npx wrangler d1 migrations apply sms-core --local` | ✅ local. **No aplicada en remoto.** |
| Migración `core/0005` en remoto (2026-11-23) | `cf d1 time-travel get-bookmark …`, `cf d1 migrations apply 0c8a0dd0-… --dir ../database/d1/migrations/core` | ✅ aplicada; única migración pendiente. Bookmark previo: `00000003-00000000-0000512d-e33edbb0d55d0109c77f524b2c66318f`. Verificado en `sqlite_master`: tabla `auditoria_pendiente`, índice `idx_auditoria_pendiente_tenant` y trigger `trg_escalas_validar_vigente`; 0 filas pendientes |
| E2E de los tres routers en `workerd` | `node scripts/worker-core-e2e.mjs` (en `backend/`, con `npm run build` y `wrangler dev --port 8799 --test-scheduled`) | **61/61**. Matriz de permisos (protegidos 403, inexistente 400, otro tenant intacto); perfil y preferencias (upsert); alta, directorio sin tildes y por DNI, filtros; documento descifrado con `no-store`; importación CSV (`;`, BOM, duplicados, DNI inválido) e idempotencia al repetir; XLSX rechazado con mensaje; edición, baja/alta, auto-baja 409, último administrador 409, rol inexistente 409; cambio de roles y de clave revocan la sesión; roles/permisos dinámicos y ámbito silencioso; años, activación y escalas; aislamiento (B no ve, edita, descifra ni desactiva datos de A); `/audit` logs, verify-chain y PDF; handler `scheduled`; outbox vaciado (0 pendientes), cadena íntegra, una sola `ACTIVATE_YEAR` y una `APPROVE_SCALE` (la guarda `changes()` funciona) y ninguna auditoría de operaciones rechazadas |
| Paridad AES-256-GCM y HMAC con Express | mismo script, contra `dist/core/identity-crypto.js` | Worker → Express ✅; Express → Worker ✅; `documento_hash` idéntico ✅ |
| Trigger `trg_escalas_validar_vigente` | mismo script (`wrangler d1 execute --local`) | publicar una escala sin rangos falla con `ESCALA_SIN_RANGOS` ✅ |
| E2E `/api/v1/auth` | `node scripts/worker-auth-e2e.mjs` | 33/33 (el chequeo de 501 pasa a `/api/v1/grades`, porque `/users` ya está portado) |

**Defectos de la propia prueba corregidos:** la matriz sembrada de DOCENTE tiene 6 permisos (no 2); `wrangler d1 execute --json` escribe el error SQL en stdout. No hubo defectos en el código bajo prueba.

## 2-c. Routers `notifications` y `guardians` (2026-11-23)

| Prueba | Comando | Resultado |
|---|---|---|
| E2E ampliada | `node scripts/worker-core-e2e.mjs` (mismas condiciones; `.dev.vars` con `GUARDIAN_CONSENT_*` **sintéticos**) | **92/92** (61 anteriores + 31 nuevas). Avisos: WebSocket autenticado recibe `connected` y el aviso en vivo; origen no permitido y token inválido rechazados; correo encolado solo con cuenta verificada y categoría activa; bandeja, contador y marcado; `SEGURIDAD` no se desactiva; B no marca avisos de A ni se notifica a usuarios de otra institución. Apoderados: consentimiento público; vínculo sin ficha o con otro parentesco → 409; vínculo verificado 201; B no ve ni revoca vínculos de A; invitación sin correo → 503 con enlace invalidado y cuenta pendiente creada; activación (versión distinta 400, sin clave 400, un solo uso); login por DNI y estudiante visible; apoderado sin permiso de gestión 403; revocar consentimiento cierra la sesión y oculta estudiantes; revocar el vínculo retira el rol `APODERADO`; las 7 acciones nuevas quedan auditadas |
| E2E `/api/v1/auth` | `node scripts/worker-auth-e2e.mjs` | 33/33 |

**Defecto encontrado y corregido:** el upgrade WebSocket devolvía 500 porque `secureHeaders` intentaba modificar las cabeceras inmutables de la respuesta 101 del Durable Object. El Worker ahora devuelve una copia mutable de esa respuesta.

## 2-d. Routers `academics` y `curriculum` (2026-11-24)

| Prueba | Comando | Resultado |
|---|---|---|
| E2E ampliada | `node scripts/worker-core-e2e.mjs` (mismas condiciones, datos sintéticos) | **142/142** (92 anteriores + 50 nuevas). Matrícula: carné con `codigo_verificacion` idéntico a la fórmula del trigger de PostgreSQL; DNI repetido en el año → 409; aforo completo → 409; **3 matrículas simultáneas en aforo 1 → solo una entra**; B no matricula en secciones de A ni usa estudiantes de A; conteo de matriculados y vacantes; búsqueda sin tildes ni eñe; tutor de otra institución → 409; retiro exige motivo; reactivar en sección llena → 409; reactivar en otra sección limpia la fecha y el motivo de retiro. SIAGIE: creados/actualizados/rechazados, huella SHA-256 igual a Express, alumno existente cambia de sección y conserva un solo carné, B no importa en secciones de A. Currículo: SECRETARIA no crea cursos (403); área sin código CNEB 400; duplicados 409; competencias ordenadas; B no agrega competencias ni asigna carga ni programa actividades o plazos con datos de A; la carga lectiva reemplazada queda inactiva; plazo vencido → `LLAMADO_ATENCION`, una alerta y su aviso al docente; reevaluar no duplica; B no evalúa ni ve alertas de A; las 11 acciones nuevas quedan auditadas y las rechazadas no |
| E2E `/api/v1/auth` | `node scripts/worker-auth-e2e.mjs` | 33/33 |

**Defecto encontrado y corregido durante la prueba:** la importación SIAGIE fallaba porque el upsert de `matriculas` usaba SQL libre sin el texto `tenant_id = ?1` y el guardián lo rechazaba (`RAW_SQL_WITHOUT_TENANT_FILTER`). Ahora usa `TenantDb.insert` con `onConflict`.

## 2-e. Router `attendance` y descarga `/files` (2026-11-24)

| Prueba | Comando | Resultado |
|---|---|---|
| E2E ampliada | `node scripts/worker-core-e2e.mjs` (mismas condiciones; apoderado, credenciales ADM y foto **sintéticos**; foto en el R2 local) | **176/176** (142 anteriores + 34 nuevas). Kiosco: a tiempo → PRESENTE con hora `HH:MM:SS`; separador cambiado por el lector; tardanza avisa al apoderado con prioridad ALTA; **releer el carné no repite el aviso**; código no reconocido 400; token desconocido 404; B no usa carnés de A. Carné: rotación deja uno activo y el anterior con fecha de revocación; el anterior → 409 `CREDENTIAL_REVOKED`; B no consulta ni emite. Credencial ADM: acceso registrado; foto servida desde R2 con enlace firmado (bytes y tipo exactos, caché privada); enlace alterado 404; vencida y revocada 409; estamento distinto 404. Sincronización: 3 sincronizados y 1 omitido en orden; hora normalizada; **reenviar el lote devuelve los mismos ids sin avisos ni accesos repetidos**; **dos lotes simultáneos dejan un registro y un aviso**; B no sincroniza matrículas de A. Justificación con rectificación al apoderado; B no justifica. Registros con `justificada` booleana. Practicantes: 4,5 h calculadas, tutor de otra institución 404, validación, B no valida ni ve. Las 5 acciones nuevas quedan auditadas |
| E2E `/api/v1/auth` | `node scripts/worker-auth-e2e.mjs` | 33/33 |

## 2-f. Router `grades` (2026-11-24)

| Prueba | Comando | Resultado |
|---|---|---|
| E2E ampliada | `node scripts/worker-core-e2e.mjs` (mismas condiciones; apoderado y filas del banco CNEB **sintéticos**) | **201/201** (176 anteriores + 25 nuevas). Evaluaciones: alta con `cerrada` booleana; B no crea en secciones de A (404) ni las ve. Lote: conversión dual (17,456 → 17,46 / A; AD → 19); versión vigente actualiza; versión vencida, evaluación inexistente, matrícula de otra sección, evaluación cerrada y evaluación de A desde B se informan por celda sin escribir; celda repetida: vale la última; **dos guardados simultáneos sobre la misma versión: uno gana y el otro recibe conflicto**. Planilla: firma HMAC idéntica a la de Express (Node `createHmac` con la misma clave); el apoderado solo ve a su estudiante, nada sin publicar, y tras publicar solo la nota de su estudiante. Publicación: B publica 0; republicar conserva `publicada_en`. Periodos con `grades:read` (apoderado) y aislados. Conclusiones: crear y actualizar la misma fila; B 404; texto corto 400. Banco: filtro por área y nivel; `%` se busca literal. Excel: firma alterada 403; firma de A en B 403; 1 nueva, 2 modificadas, 1 rechazada con huella SHA-256 igual a Express; evaluación cerrada 409; evaluación ajena a la plantilla 404. Las 5 acciones nuevas quedan auditadas y las rechazadas no |
| E2E `/api/v1/auth` | `node scripts/worker-auth-e2e.mjs` (la comprobación 501 usa ahora `/api/v1/analytics`) | 33/33 |
| Incidencia observada | Una de cuatro ejecuciones de la E2E se cortó con un error de lectura de red; el registro de `wrangler dev` mostró `SQLITE_BUSY` (la prueba escribe en la D1 local con `wrangler d1 execute --local` mientras el Worker la usa). Las dos ejecuciones siguientes: 201/201 | Contención entre dos procesos sobre el mismo SQLite local; no aplica a D1 remota (no verificado en remoto) |

## 2-g. Router `analytics` (2026-11-24)

| Prueba | Comando | Resultado |
|---|---|---|
| E2E ampliada | `node scripts/worker-core-e2e.mjs` (mismas condiciones; apoderados, franjas, citas y día no lectivo **sintéticos**) | **223/223** (201 anteriores + 22 nuevas). Heatmap académico con promedio, semáforo y conteos esperados; B no ve datos de A; apoderado sin `reports:read` 403. Mérito con `puesto_seccion` numérico. Riesgo de deserción con conteos iguales a la tabla. Mapa diario: un feriado registrado desaparece del resultado; rango invertido 400. Cumplimiento docente 3/4 = 75 %. Ficha 360° con 5 dimensiones; B 404; una cita realizada sube la participación familiar de 80 a 90. SSU: lectura, actualización con % de avance, id inexistente 404, apoderado 403. Franjas: ISO normalizada, rango inválido 400, apoderado 403. Citas: el apoderado reserva solo para su estudiante y a su nombre (404/403 en otro caso) y el docente recibe aviso; franja ocupada 409; docente sin indicar apoderado con dos vinculados 400; convocatoria del docente avisa al apoderado; **dos reservas simultáneas de la misma franja: una entra**; B no reserva franjas de A; el apoderado solo lista y cancela sus citas, no las marca realizadas; cancelar dos veces 409 y la franja queda libre; cita realizada no se cancela y conserva acuerdos; B 404. Las 4 acciones nuevas quedan auditadas con los conteos exactos |
| E2E `/api/v1/auth` | `node scripts/worker-auth-e2e.mjs` (la comprobación 501 usa ahora `/api/v1/documents`) | 33/33 |
| Incidencia observada (repetida) | Una ejecución más se cortó con `ECONNRESET` durante el bloque de asistencia, antes del código nuevo; esta vez el registro de `wrangler dev` no mostró `SQLITE_BUSY` ni otro error. Las dos ejecuciones siguientes: 223/223 | Causa no confirmada; ocurre en el entorno local (`workerd` + `wrangler d1 execute --local`). Pendiente de diagnóstico antes de usar la E2E en CI |

## 2-h. Routers `documents` y `credentials` (2026-11-24)

Entorno: contenedor nuevo; `.dev.vars` local regenerado con secretos **aleatorios sintéticos** (`JWT_*`, `DOCUMENT_HMAC_KEY`, `ENCRYPTION_MASTER_KEY`), `APP_ENV=development` y consentimiento `E2E-1` sintético (≥ 100 caracteres, mínimo que exige `guardians.ts`). Migraciones D1 aplicadas en `--local`.

| Prueba | Comando | Resultado |
|---|---|---|
| E2E ampliada | `node scripts/worker-core-e2e.mjs` | **251/251**. Incluye las comprobaciones de `/documents` ya presentes en el commit `0821433` (233 en total, no registradas antes aquí) y **18 nuevas** de `/credentials`: apoderado 403; estamento inválido 400; emisión EST con QR `GPA-EST-<64 hex>` y código de verificación = tenant + 16 hex del SHA-256 del token; un solo carné activo; **el kiosco acepta el carné emitido**; EST sin matrícula o de otra institución 422; listado EST con foto `storage:` sin migrar → `fotoUrl` nulo y `fotoError`; B no ve titulares de A; ADM con cargo según prioridad de roles, anterior revocada con `REEMISION` y `emitida_por` del usuario; PRA sin rol y ADM desde B 422; listado ADM con roles como arreglo y foto R2 firmada; filtro por rol; foto JPG subida a R2 del tenant, servida por `/files` y la anterior borrada (su enlace pasa a 404); firma binaria inválida 400; > 2 MB 413; B no cambia fotos de A; B no revoca; revocar ADM y segunda vez 404; revocar EST y el kiosco responde `CREDENTIAL_REVOKED`. Auditoría: `ISSUE_QR_CARD` 2, `ISSUE_INSTITUTIONAL_CREDENTIAL` 1, `UPDATE_CREDENTIAL_PHOTO` 1, `REVOKE_CREDENTIAL` 2; los intentos rechazados no se auditan; cadena íntegra |
| Primera ejecución | misma | 250/251: la prueba esperaba cargo `SUPERADMIN`, pero el admin de la suite también tiene `DIRECTIVO` (asignado antes en la prueba), que tiene prioridad, igual que en Express. Se corrigió la **expectativa** (cargo derivado de los roles reales), no el código |
| E2E `/api/v1/auth` | `node scripts/worker-auth-e2e.mjs` (la comprobación 501 usa ahora `/api/v1/__sin-router`, ruta que nunca tendrá router) | 33/33 |

## 2-i. Router `portal` (`/public` y `/portal`) (2026-11-24)

| Prueba | Comando | Resultado |
|---|---|---|
| E2E ampliada | `node scripts/worker-core-e2e.mjs` (mismas condiciones; expedientes, noticias y comunicados **sintéticos**) | **265/265** (251 anteriores + 14 nuevas). Verificador de documentos con huella y snapshot; token desconocido o malformado 404. Verificador de credenciales: vigente (código en mayúsculas aceptado), ADM revocada → `REVOCADA`, desconocida 404; la respuesta no contiene DNI ni foto. Cartelera: el editor ve borradores, el apoderado solo publicados, B nada; apoderado no publica (403). Noticias: portada sin `alt` 400, Facebook 501, slug repetido 409, borrador sin `publicada_en`; etiquetas como arreglo. Portal público: solo lo publicado, galería ordenada por `orden`, institución B sin contenido de A, código inexistente 404. Mesa de Partes: correlativo `MP-AAAA-000001` por institución, **dos registros simultáneos con números distintos**, adjunto guardado con tenant; seguimiento muestra el movimiento de registro aunque siga en la bandeja; código alterado 404. Bandeja: apoderado 403, B solo el suyo. Derivar: B 404; derivar y responder con `respondido_en`. Tras el Cron, **3 movimientos en sms-audit sin duplicar**, con el área de origen real y sin `usuario_id` en el seguimiento público. SIAGIE: huella igual a la fórmula de Express, asistencia con conteos numéricos, B 404 con ids de A, apoderado 403, historial aislado. Auditoría con los conteos exactos de las 5 acciones nuevas |
| Primera ejecución | misma | 264/265: el número salía `MP-2026.0-000001`. D1 enlaza el número de JS como REAL y la concatenación lo conservaba. **Defecto real corregido** con `CAST(?3 AS INTEGER)`; la tabla `expedientes_correlativos` no se afectaba (columna INTEGER) |
| E2E `/api/v1/auth` | `node scripts/worker-auth-e2e.mjs` | 33/33 |
| Corrección documental | — | En el commit `137ef82` la inserción de la sección 2-h borró por error el encabezado `## 3. No regresión del sistema actual`; restaurado sin tocar sus filas. **Nota posterior:** en ese mismo commit (`f2e4ca0`) la inserción de esta sección 2-i volvió a borrarlo por el mismo error; restaurado de nuevo en el commit siguiente |

## 2-j. Migración de datos `pg-to-d1.mjs` (tarea 2.6, 2026-11-24)

Solo datos **sintéticos**: dos instituciones creadas en PGlite con las migraciones reales, 1205 personas, y filas en usuarios, roles, año, periodo, sección, matrícula, carné, credencial, asistencias (alumno y docente), curso, evaluación, calificación, noticia y galería, expediente y movimiento, documento emitido, solicitud y tres eventos de auditoría con `fn_registrar_auditoria`.

| Prueba | Comando | Resultado |
|---|---|---|
| Prueba automatizada | `node --test tests/pg-to-d1.test.mjs` (en `database/`) | **10/10**: 69 tablas (66 de sms-core y 3 de sms-audit) con conteo y huella idénticos tras cargar en SQLite con las migraciones D1 y FK activas; `foreign_key_check` vacío; ninguna sentencia ≥ 100 KB y `personas` repartida en varios INSERT; `nombre_busqueda` = `jose maria nahui avila`; foto `storage:` del propio tenant → `r2:t/<tenant>/fotos/...`, de otro tenant se conserva y se informa, URL externa intacta; BLOB, timestamptz con ms, date, time, numeric, boolean, `text[]`/`uuid[]` como JSON, `jsonb` conservando `2.50`; columna generada recalculada por D1 (1,75 h); auditoría con microsegundos y `host()` (`2001:db8::1`); **cadena válida con `verifyAuditChain` del Worker y un evento nuevo del Worker encadenado encima**; `searchKey` idéntica a la del Worker; una nota alterada se detecta; bifurcación legada de la cadena → aborta; rol sin BYPASSRLS → aborta |
| Primera ejecución completa | misma | 8/9: `metricas_impacto_ssu` difería. Es catálogo sembrado en D1 que la API modifica (`UPDATE_SSU_METRICS`): con `INSERT OR IGNORE` se habría perdido el valor de producción. **Defecto real del diseño, corregido**: tablas sembradas con upsert por PK. La otra falla era de la prueba (el evento añadido por el Worker cambia la huella de `logs_auditoria`) |
| D1 local real (`workerd`) | `PG_TO_D1_KEEP=1 node --test …`; `wrangler d1 migrations apply` y `wrangler d1 execute --local --persist-to <tmp> --file core.sql / audit.sql`; `node d1/scripts/pg-to-d1.mjs verify … --local --persist-to <tmp>` | Wrangler aceptó ambos lotes (560 KB) con `PRAGMA defer_foreign_keys` y upsert. Primera verificación 68/69: `wrangler --json` representa el BLOB como texto `"[0, 255, 16, 171]"` (el dato en D1 era correcto, `typeof` = blob); canonización corregida → **69/69**. Nota alterada en D1 → 68/69 y código de salida 1. Carpetas temporales borradas |
| Suite `database` | `npm test` | 45/45 (35 anteriores + 10 nuevas) |
| Corrección documental | — | Restaurado otra vez el encabezado `## 3` (ver 2-i); esta inserción conserva el ancla |

## 2-k. Copia de fotos `storage-to-r2.mjs` (tarea 2.7, 2026-11-24)

Solo objetos **sintéticos** (bytes aleatorios con firma PNG/JPEG, ids aleatorios). Sin credenciales de Supabase ni datos reales.

| Prueba | Comando | Resultado |
|---|---|---|
| Prueba automatizada | `node --test tests/storage-to-r2.test.mjs` (en `database/`) | **7/7**: rol sin BYPASSRLS aborta; dos personas con la misma referencia comparten un objeto; clave idéntica a la que `pg-to-d1.mjs` escribe en `personas.foto_url`; tenant ajeno, bucket desconocido y ruta con `..` se descartan; copia byte a byte con tipo por firma binaria (JPEG declarado como `octet-stream` se guarda como `image/jpeg`); origen 404 y huella alterada en R2 → `fallo` sin detener el resto; objeto > 2 MB → `omitido`; firma no reconocida → copiado con aviso; `isOutsideRepo` con rutas del repositorio (incluido `<repo>/..carpeta`), relativas y temporales |
| Extremo a extremo con `wrangler` | Servidor HTTP local que imita `GET /storage/v1/object/<bucket>/<ruta>` y exige `Authorization`/`apikey`; `supabaseDownloader` y `wranglerR2 --local --persist-to <tmp>` reales | PNG de 300 008 B y JPEG de 50 003 B **copiados** con huella igual al releerlos de R2; objeto inexistente → `fallo` (HTTP 404); clave errónea → `fallo` (HTTP 401); `get` de una clave inexistente → `null`. 27 s (cada llamada a wrangler tarda unos 4 s) |
| CLI `verify` | `node d1/scripts/storage-to-r2.mjs verify --manifest … --local --persist-to <tmp>` | **2/2** y código 0; contra un estado de R2 vacío 0/2 y código 1 |
| Controles del CLI | `copy` con salida dentro del repositorio; sin `SUPABASE_*`; sin comando | Los tres abortan con mensaje y código 1. Carpetas temporales borradas |
| `pg-to-d1.mjs` en Windows (2.6-b) | `export --out <repo>\x` y `export --out %TEMP%\sms-x` | Dentro del repositorio se rechaza; la ruta temporal de Windows ahora pasa el control y llega a la conexión (antes se rechazaba siempre) |
| Suite `database` | `npm test` | **52/52** (45 anteriores + 7 nuevas) |

## 2-l. Etapa 4 — Frontend `vinext` y Worker `sms-web` (2026-11-24)

Solo datos **sintéticos** (`/__dev/auth-fixture` en `sms-api`). Sin Turnstile (tarea 4.6 pendiente) ni despliegue remoto.

| Prueba | Comando | Resultado |
|---|---|---|
| Compatibilidad `vinext` | `npx vinext check` (en `frontend/`) | **98 % compatible**: 23 soportadas, 1 parcial (`images`), 0 issues |
| Tipos y compilación Worker `sms-web` | `npm run worker:types && npm run worker:check` (en `frontend/`) | **OK** (`worker-configuration.d.ts` y `tsc -p tsconfig.worker.json` sin errores) |
| Build `vinext` | `npm run build:vinext` (`vite build` en `frontend/`) | **OK**: 5 fases (`rsc`, `ssr`, cliente, assets), genera `dist/server/wrangler.json` |
| E2E `sms-web` + `sms-api` | `wrangler dev --port 8799` (`backend/`) + `wrangler dev --config dist/server/wrangler.json --port 8788` (`frontend/`) + `node frontend/scripts/worker-web-e2e.mjs` | **11/11 en verde**: `GET /` (200 con cabeceras de seguridad), `/emblema-unsch.webp` (200 desde `ASSETS` con `_headers`), `GET /intranet/usuarios` (308 → `/intranet/administracion`), `/login` y `/kiosco` sin beacon, `GET /api/v1/health` (200 y 4 bindings `CONNECTED` vía Service Binding `API`), `POST /api/v1/auth/login` (`Set-Cookie` HttpOnly first-party) + `refresh-token` (200), WebSocket `/api/v1/notifications/ws` rechaza Origin ajeno y recibe evento en vivo tras `POST /api/v1/notifications` (201), `POST /api/v1/attendance/sync-batch` (200) y `POST /api/v1/public/mesa-partes/submit` bloquea el intento #11 con **429 `RATE_LIMITED`** (`Retry-After: 900`) |

## 2-m. Aislamiento D1 100 %, R2 lifecycle, Zona `pagpa.org` y BD `DB-0002` (2026-11-24)

| Prueba | Comando | Resultado |
|---|---|---|
| Suite aislamiento multi-tenant D1 (`3b.4` / `E6`) | `node --test tests/d1-tenant-isolation.test.mjs` / `npm --prefix database test` | **4/4** nuevas (**56/56** total en `database/`): 100 % de tablas con `rlsEnabled: true` tienen `tenant_id NOT NULL` e índice; 100 % de tablas con `tenant_id` en `sms-core` y `sms-audit` aíslan lectura, rechazan `CROSS_TENANT_WRITE` y `TENANT_ID_IMMUTABLE`, bloquean update/delete cruzado y protegen `logs_auditoria` con trigger; `raw()` exige `?1`; 0 accesos directos `.DB.prepare`/`.AUDIT_DB.prepare` en `routes/` y `services/` |
| Ciclo de vida R2 (`1.6`) | `cf r2 buckets lifecycle get sms-private` | Regla `Expire temporary imports after 7 days` (`prefix: imports/`, `maxAge: 604800`) y `Default Multipart Abort Rule` activas |
| Seguridad de zona `pagpa.org` (`5.1`, `5.6`) | `cf zones settings get ... --zone pagpa.org` y `cf zones speed-brain get` | `ssl=strict`, `always_use_https=on`, `min_tls_version=1.2`, `tls_1_3=on`, HSTS `31536000` (`includeSubDomains`, `nosniff`, `preload=false`), `early_hints=on`, `email_obfuscation=on`, `hotlink_protection=on`, `speed_brain=on` |
| Diccionario BD (`2.9`) | `autopilot bd registrar` + `autopilot bd auditar` | Registrado `DB-0002` en `docs/bd/`; **0 drift** en `db-schema.json` |

## 2-n. Cierre WebSocket 1008 (3a.4), Queues idempotentes (3b.1), Turnstile (3a.5 / 4.6) y arquitectura integrada (2026-11-24)

| Prueba | Comando | Resultado |
|---|---|---|
| Queues idempotentes (`sms-mail`, `sms-jobs`), `rs_*` y Turnstile | `node --test tests/d1-queues-and-turnstile.test.mjs` / `npm --prefix database test` | **3/3** nuevas (**59/59** total en `database/`, `12` suites): recálculo idempotente y aislado por tenant de `rs_asistencia_mensual` y `rs_rendimiento_seccion` ante triple reentrega en `sms-jobs`; `sms-mail` no duplica `envios_correo` ya marcados `ENVIADO`; `verifyTurnstileToken` valida token, `action`, `hostname` y falla cerrado en errores de red |
| E2E `sms-web` + `sms-api` (incl. cierre WS `1008` en `/logout`) | `wrangler dev --port 8799` (`backend/`) + `wrangler dev --config dist/server/wrangler.json --port 8788` (`frontend/`) + `node frontend/scripts/worker-web-e2e.mjs` | **12/12 en verde**: todas las comprobaciones previas más cierre inmediato del WebSocket activo en `NotificationHub.revokeSession` al ejecutar `POST /api/v1/auth/logout` (`readyBefore=1`, transición a `CLOSING`/`1008`) |
| Frontend con `<TurnstileField />` + Google Maps `frame-src` | `npm --prefix frontend run lint`, `audit_primereact.py`, `worker:check`, `build:vinext`, `next build` | **OK**: `lint` 0 errores (1 aviso previo en `app/layout.tsx`), `audit_primereact.py` 0/0, `worker:check` 0 errores, `build:vinext` OK y `next build` **72/72** rutas |
| Sincronización arquitectura y guardrails CF | `autopilot cf verificar --strict` tras actualizar `docs/cloudflare/00_arquitectura_integrada.md` | **0 errores bloqueantes, 0 avisos** |

## 2-o. Workflows (`3b.2`), plano de control `/ops` (`5.5`) y `MAILER` nativo (`1.10`) (2026-11-24)

| Prueba | Comando | Resultado |
|---|---|---|
| Workflows, `/ops` Zero Trust y `MAILER` | `node --test tests/d1-workflows-ops-and-mail.test.mjs` / `npm --prefix database test` | **3/3** nuevas (**62/62** total en `database/`, `13` suites): `LibretasWorkflow` genera PDF real (`%PDF-`) en R2 `sms-private` + `documentos_emitidos` + auditoría íntegra (idempotente por `workflowInstanceId`); `SiagieExportWorkflow` y `BackupWorkflow` generan NDJSON/JSON en R2 con SHA-256 verificable; `verifyAccessJwt` + `opsRoutes` bloquea anónimos (`403 ACCESS_DENIED`), `tenant-control` ejecuta `provision` (idempotente) → `prepareInitialAdmin` → `ACTIVO` → `configure` → `SUSPENDIDO`; `sms-mail` envía por `MAILER` (`text` + `html`) y marca `ENVIADO` |
| E2E `sms-web` + `sms-api` | `node frontend/scripts/worker-web-e2e.mjs http://127.0.0.1:8788` | **13/13 en verde**: añade `POST /api/v1/ops/tenants/provision` sin `Cf-Access-Jwt-Assertion` → **403 `ACCESS_DENIED`** |
| Tipos, lint, build y tests del Worker | `worker:types`, `lint`, `build`, `worker:check`, `test` en `backend/` y `lint`, `worker:check` en `frontend/` | **OK**: `backend` **21/21** (`0` errores), `frontend` `lint`/`worker:check` (`0` errores), `autopilot cf verificar --strict` (**0 errores, 0 avisos**) |

## 2-p. Importación `.xlsx` nativa (`3b.3`), paridad 21/21 (`3b.5`), caché KV `rs_*` y ensayo D1 remoto (`2.8`) (2026-11-24)

| Prueba | Comando | Resultado |
|---|---|---|
| Suite de paridad del Worker (`3b.5`, `3b.3`, `3b-S4`) | `node --test tests/worker-parity-suite.test.mjs` / `npm --prefix database test` | **9/9** bloques nuevos (**71/71** total en `database/`, `14` suites): los 21 casos de `backend/tests/*.test.cjs` portados sobre el Worker (cifrado/rotación AES, tokens SHA-256, CSV y `.xlsx` nativo con `ExcelJS` + tildes + celdas vacías, foto por firma binaria, `404`/`400 INVALID_JSON`/`413 BODY_TOO_LARGE`/`403 ORIGIN_DENIED`, JWT canónico/legado, CNEB, HMAC plantilla, QR, `401`/`404` y lectura de `rs_rendimiento_seccion` con caché KV en `/analytics/academic/heatmap`) |
| Ensayo D1 remota (`2.8` / Compuerta E2) | Carga sintética en `sms-core` (`0c8a0dd0-...`) y `sms-audit` (`db3e4b9f-...`) + `node database/d1/scripts/pg-to-d1.mjs verify --remote --via-cf` + `cf d1 time-travel restore` | **69/69 tablas idénticas** por conteo y huella SHA-256 en D1 remota; marcadores Time Travel pre/post registrados (`00000006` / `00000005` → `00000007` / `00000006`) y restaurados a `0` filas |
| E2E `sms-web` + `sms-api` | `node frontend/scripts/worker-web-e2e.mjs http://127.0.0.1:8788` | **14/14 en verde**: añade `400 INVALID_JSON` y `403 ORIGIN_DENIED` |
| Regresión y guardrails | `backend` (`worker:types`, `lint`, `build`, `worker:check`, `test` **21/21**), `frontend` (`lint`, `worker:check`), `autopilot cf verificar --strict` | **0 errores bloqueantes, 0 avisos** |

## 2-q. Despliegue a Staging (E6), migración real D1 y corte a Producción en `pagpa.org` (Etapa 7, 2026-11-24)

| Prueba | Comando / Destino | Resultado |
|---|---|---|
| Migración real PostgreSQL → D1 (`Etapa 7.2–7.4`) | `pg-to-d1.mjs export --rls-via-supabase` + carga remota (`sms-core`, `sms-audit`) + `pg-to-d1.mjs verify --remote --via-cf` | **384 filas** reales exportadas (verificadas 1:1 contra `SUPABASE_SERVICE_ROLE_KEY`), **69/69 tablas idénticas** en D1 remota (`0` objetos en `credenciales-fotos`); bookmarks pre/post registrados (`0000000a-...` / `00000008-...` → `0000000e-00000002-0000512e-9a7552952959eda159b986cc56b861f1` / `0000000a-00000000-0000512e-ddb5fdaf6fdf3f398d5f49ab469315a6`); volcado temporal borrado |
| Compuerta E6 en Staging | `https://staging.pagpa.org` + `https://staging-api.pagpa.org` (`sms-api` `1bf5153e-...`, `sms-web` `05ed4460-...`) | `/` `200` (HSTS, CSP-RO, XCTO), `/login` `200`, `/api/v1/health` `200` (`environment: "staging"`, 4 bindings `CONNECTED`), `/auth/login` sin Turnstile `403`, QR real migrado `200` (`valido: true`), `/auth/me` `200`, `/attendance/sync-batch` y `PATCH /grades/batch` autenticados, WebSocket `/notifications/ws` `OPEN_OK`, `/ops/tenants` `403`, `*.workers.dev` `404` |
| Corte a Producción (`Etapa 7.5–7.6`) | `https://pagpa.org` + `https://www.pagpa.org` (`sms-api` `7603d643-...`, `sms-web` `79163769-...`) | `/` `200`, `www` `200`, `/login` `200` (HSTS, CSP-RO, XCTO), `/api/v1/health` `200` (`environment: "production"`, 4 bindings `CONNECTED`), `/auth/login` sin Turnstile `403`, QR real `200` (`valido: true`), `/auth/me` `200`, WebSocket `OPEN_OK`, `/ops/tenants` `403`, `*.workers.dev` `404` |
| Compuertas finales locales | `database` `npm test`, `backend` (`lint`, `build`, `worker:check`, `test`), `frontend` (`worker:types`, `lint`, `worker:check`, `build`, `audit_primereact.py`), `autopilot cf verificar --strict` | `database` **71/71**, `backend` **21/21** (`0` errores), `frontend` `72/72` (`0` errores, `audit_primereact.py` `0/0`), `cf verificar --strict` **0 errores, 0 avisos** |

## 2-r. Aislamiento físico de Staging (`env.staging`) y flujo CI/CD `dev` / `main` (2026-11-25)

| Prueba | Comando / Destino | Resultado |
|---|---|---|
| Recursos y BD Staging aislada | `sms-core-staging` (`8f1aba75-...`), `sms-audit-staging` (`3e4f959e-...`), `CACHE_staging` (`4a18f002-...`), R2/Queues/Turnstile (`0x4AAAAAAGR4WeB-5VBFevKI`) + `wrangler d1 migrations apply --env staging --remote -y` + `secret list --env staging` | Migraciones `0001..0005` aplicadas; `SELECT count(*) FROM instituciones` = **`0`** (cero datos de producción); 6 secretos exclusivos cargados en `sms-api-staging` |
| Aislamiento en vivo `staging.pagpa.org` vs `pagpa.org` | `fetch` sobre `https://pagpa.org` (`sms-web` + `sms-api`) y `https://staging.pagpa.org` (`sms-web-staging` `e5d01139-...` + `sms-api-staging`) | `pagpa.org`: `200`, `environment: "production"`, 4 bindings `CONNECTED`, sin `X-Robots-Tag`. `staging.pagpa.org`: `200`, `environment: "staging"`, 4 bindings `CONNECTED`, `X-Robots-Tag: noindex, nofollow`, login sin Turnstile `403`, `/ops/tenants` `403`, `*.workers.dev` `404` |
| Guardrails y suite `database` tras `env.staging` y `.github/workflows/deploy-cloudflare.yml` | `npm --prefix database test` + `autopilot cf verificar --strict` | `database` **71/71**, `autopilot cf verificar --strict` **0 errores bloqueantes, 0 avisos** |

## 3. No regresión del sistema actual

| Prueba | Resultado |
|---|---|
| `backend`: `npm run lint` | 0 errores, 2 avisos previos (`users.routes.ts:494,564`) |
| `backend`: `npm run build` (Express) | OK |
| `backend`: `npm run worker:check` | OK |
| `backend`: `npm test` | 21/21 |
| `database`: `npm test` | 35/35 |
| `autopilot cf verificar --strict` | 0 errores, 0 avisos |
| Repetición tras la Etapa 3b-auth: lint (0 errores, 2 avisos previos), build Express, `worker:check`, `npm test` 21/21, `database` 35/35, `verificar --strict` 0/0 | OK |
| Repetición tras el router portal (2026-11-24): lint (0 errores, 2 avisos previos), build Express, `worker:check`, `npm test` 21/21, `database` 35/35 (tras `npm ci` en el contenedor nuevo) | OK (`verificar --strict` no se repitió) |
| Repetición tras los routers documents/credentials (2026-11-24): lint (0 errores, 2 avisos previos), build Express, `worker:check`, `npm test` 21/21 | OK (`database` y `verificar --strict` no se repitieron) |
| Repetición tras el router analytics: lint (0 errores, 2 avisos previos), build Express, `worker:check`, `npm test` 21/21, `database` 35/35, `verificar --strict` 0/0 | OK |
| Repetición tras el router grades: lint (0 errores, 2 avisos previos), build Express, `worker:check`, `npm test` 21/21, `database` 35/35, `verificar --strict` 0/0 | OK |
| Repetición tras el router attendance: lint (0 errores, 2 avisos previos), build Express, `worker:check`, `npm test` 21/21, `database` 35/35, `verificar --strict` 0/0 | OK |
| Repetición tras los routers academics/curriculum: lint (0 errores, 2 avisos previos), build Express, `worker:check`, `npm test` 21/21, `database` 35/35, `verificar --strict` 0/0 | OK |
| Repetición tras los routers notifications/guardians: lint (0 errores, 2 avisos previos), build Express, `worker:check`, `npm test` 21/21, `database` 35/35, `verificar --strict` 0/0 | OK |
| Repetición tras los routers audit/school/users: lint (0 errores, 2 avisos previos), build Express, `worker:check`, `npm test` 21/21 (incluye `parseImportFile` tras extraer el esquema), `database` 35/35, `verificar --strict` 0/0 | OK |
| Repetición tras la Etapa 4 (2026-11-24): `frontend` (`lint` 0 errores/1 aviso previo en `app/layout.tsx`, `audit_primereact.py` 0/0, `next build` 72/72 rutas); `backend` (`lint` 0 errores/2 avisos previos, `build`, `worker:check`, `test` 21/21); `database` (`test` 52/52); `autopilot cf verificar --strict` 0/0 | OK |
| Repetición tras límite por IP, zona `pagpa.org`, `DB-0002` y suite D1 100 % (2026-11-24): `database` (`test` **56/56**); `backend` (`lint` 0/2 avisos previos, `build`, `worker:check`, `test` **21/21**); `frontend` (`lint` 0/1 aviso previo); E2E `worker-web-e2e` **11/11**; `autopilot cf verificar --strict` **0/0** | OK |
| Repetición tras WS `1008` (`3a.4`), Queues (`3b.1`), Turnstile (`3a.5`/`4.6`) y `00_arquitectura_integrada.md` (2026-11-24): `database` (`test` **59/59**); `backend` (`lint` 0/2 avisos previos, `build`, `worker:check`, `test` **21/21**); `frontend` (`lint` 0/1 aviso previo, `audit_primereact.py` 0/0, `worker:check`, `build:vinext`, `next build` **72/72**); E2E `worker-web-e2e` **12/12**; `autopilot cf verificar --strict` **0/0** | OK |
| Repetición final tras corte a producción en `pagpa.org` y `toolkit.config.json` (2026-11-24): `database` (**71/71**); `backend` (`lint` 0/2 avisos previos, `build`, `worker:check`, `test` **21/21**); `frontend` (`worker:types`, `lint` 0/1 aviso previo, `worker:check`, `build` **72/72**, `audit_primereact.py` 0/0); `autopilot cf verificar --strict` **0/0** | OK |

## 4. No verificado

- Despliegue remoto y `/api/v1/health` en `staging-api.pagpa.org` (bloqueado por `wrangler login`).
- Auth en Cloudflare real: bcrypt costo 12 necesita el plan Workers Paid (el plan Free limita a 10 ms de CPU); sin medir en producción.
- Envío real de correos (Email Sending sin configurar).
- WebSocket real contra `NotificationHub`.
- Frontend (sin cambios en esta entrega).
- Etapa 4: inspección visual en navegador de landing, login, kiosco y planilla, y Turnstile en los 7 formularios (pendiente de widget/credenciales vía `/turnstile-spin`).
- El Cron en Cloudflare real (solo probado con `--test-scheduled` local).
- Un fallo real de sms-audit durante una petición (que el Cron recoja lo pendiente): el camino existe, pero la prueba no fuerza el fallo.
- Importación de 1000 filas en Cloudflare real (CPU y tiempo de los batches de 50 filas).
- Invitación con correo real (sigue dependiendo de Email Sending).
- WebSocket desde un navegador real (la prueba usa el cliente WebSocket de Node con cabecera `Origin`).
- Activación de apoderado con el texto oficial de consentimiento (aún no entregado; la prueba usa uno sintético).
- Importación SIAGIE de 200 filas (la prueba usa 4): unas 600 sentencias en un solo batch; falta medirla contra el límite de consultas por invocación de D1 en el plan de pago.
- Evaluación de alertas con más de 100 alertas nuevas (varios bloques).
- Lote offline de 500 registros (la prueba usa 4): 9 bloques de 60.
- Kiosco real con lector USB y foto mostrada en el navegador (la prueba usa el cliente HTTP de Node).
- Fotos migradas desde Supabase Storage: las referencias `storage:` sin migrar devuelven `foto_url: null`.
- Planilla real del frontend (Modo Excel con debounce de 400 ms) contra el Worker; lotes de 500 celdas (la prueba usa 1 a 4).
- Plantilla Excel descargada desde Express y validada en el Worker con la clave real (la prueba usa la clave de `.dev.vars`).
- Banco CNEB real: en D1 aún no está sembrado (tarea 3b.20); la prueba inserta dos filas sintéticas.
- Paneles de analítica del frontend (Squad 4) contra el Worker, incluido el flujo de citas del docente sin apoderado explícito (ahora exige elegirlo si hay varios).
- Rendimiento de las agregaciones con el volumen real de un plantel (la prueba usa 4 matrículas).
- Centro de credenciales del frontend (`CarnesQrPanel`, subida por cámara) contra el Worker; foto de 2 MB real desde el navegador.
- Borrado de fotos en R2 remoto y comportamiento con referencias `storage:` tras la migración real (tarea 2.6).
- Portal público y Mesa de Partes desde el frontend (Squad 5) contra el Worker; adjuntos reales (la API solo guarda URL, como Express).
- Movimientos migrados desde PostgreSQL a sms-audit (tarea 2.6) y su lectura en el seguimiento.
- Volumen: seguimiento con muchos movimientos y bandeja con más de 100 expedientes.
- `pg-to-d1.mjs export` con el controlador `pg` contra un servidor PostgreSQL real (Supabase): la prueba usa PGlite con la misma consulta; no hay servidor en el contenedor. Tampoco se probó la instantánea `REPEATABLE READ`.
- Carga en D1 **remota** (límites de tamaño de archivo y duración de `--file` en remoto) y volumen real.
