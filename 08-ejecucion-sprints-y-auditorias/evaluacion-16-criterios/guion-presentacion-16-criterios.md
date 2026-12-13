# Guion de Presentación, Demo en Vivo y Defensa Técnica (Criterio 16)

### Sistema de Gestión Escolar — Planteles de Aplicación "Guamán Poma de Ayala" (UNSCH)
**Servicio Social Universitario IS-480 (2026-II)** · **Rama:** `criterio-zapata`

---

## 1. Estructura Cronometrada de la Sustentación (20 Minutos + Preguntas)

| Bloque | Tiempo | Squad / Responsable | Contenido y Demostración en Pantalla |
|---|---|---|---|
| **1. Apertura y Problema** | `00:00 – 03:00` | **Líder de Proyecto** (Eduardo Paipay — Squad 2) | • Contexto de los Planteles de Aplicación "Guamán Poma de Ayala" (UNSCH).<br>• Alcance cerrado: 13 módulos, 89 RF, 89 CU, 20 RNF y frontera Out-of-Scope (`limites_y_alcance_proyecto.md`).<br>• Metodología SDD (IEEE 1016) + control evolutivo `SDD_VERSIONES/`. |
| **2. Core, Seguridad, RLS y Auditoría** | `03:00 – 06:30` | **Squad 1 — Core y Seguridad** (Brandon Montero) | • Login institucional por código modular (`0421599`), Access JWT en memoria + Refresh Token rotativo en cookie `HttpOnly` (`SameSite=Strict`).<br>• Demostración de RBAC, aislamiento multi-tenant con PostgreSQL RLS (`sms_runtime` sin `BYPASSRLS`), cifrado AES-256-GCM de DNI de menores y verificación de cadena de auditoría Ley N.° 29733. |
| **3. Matrícula, Carnés QR y Kiosco Offline-First** | `06:30 – 10:30` | **Squad 2 — Matrícula y Asistencia** (Eduardo Paipay) | • En `AsistenciaModuleView`: visualización e impresión de Carné Escolar QR (`RF-26`).<br>• Escaneo en línea con telemetría SLA (`< 200 ms`).<br>• Activación del **Modo Offline Forzado**, escaneo de alumnos en cola local sin red y ejecución de **Sincronización en Lote** (`POST /api/v1/attendance/sync-batch`), más justificación auditada de tardanza. |
| **4. Planilla Modo Excel 60 FPS y Motor CNEB** | `10:30 – 14:00` | **Squad 3 — Calificaciones y Modo Excel** (Steve Ovalle) | • En `CalificacionesModuleView`: edición ágil por teclado con auto-guardado *debounce* de 400 ms (`PATCH /api/v1/grades/batch`) y bloqueo optimista `version_lock`.<br>• Conversión dual automática Vigesimal (0–20) ↔ Literal CNEB (`AD`, `A`, `B`, `C`).<br>• Apertura del **Asistente de Conclusiones Descriptivas MINEDU** y exportación CSV SIAGIE con UTF-8 BOM. |
| **5. Analítica, Mapas de Calor, Ficha 360° y Caché** | `14:00 – 17:00` | **Squad 4 — Analítica y Dashboards** (Grissel Rodríguez) | • En `AnaliticaModuleView`: Cuadro de Mérito calculado con funciones de ventana SQL, Mapa de Calor por sección y Matriz de Riesgo de Deserción.<br>• Apertura del modal **Ficha 360° con Radar Chart SVG de 5 Dimensiones**.<br>• Explicación del `TenantCacheService` (`X-Cache: HIT | MISS`, TTL 120s e invalidación automática al editar notas). |
| **6. Emisión SHA-256, Verificador QR y Portal Web** | `17:00 – 20:00` | **Squad 5 — Secretaría y Portal Web** (Cesar Leon) | • En `SecretariaModuleView`: emisión de Boleta/Certificado con firma criptográfica `SHA-256` inmutable y token QR de 64 caracteres.<br>• Apertura del enlace público `/verificar/[token]` sin sesión para comprobar autenticidad.<br>• Recorrido por el Portal Web Institucional, Mesa de Partes Virtual (`MP-2026-000001`) y cierre con resultados de CI/CD, E2E Playwright y pruebas de carga `k6`. |

---

## 2. Banco de Preguntas Frecuentes del Jurado y Respuestas Técnicas de Defensa

### P1: ¿Cómo garantizan que un usuario o colegio (tenant) nunca pueda ver datos de otro colegio, incluso si manipula las cabeceras HTTP o la caché?
* **Respuesta (Squad 1 & 4):**
  1. **En la API:** El `tenant_id` jamás se toma de `X-Tenant-ID` ni del cuerpo JSON en rutas autenticadas; se extrae exclusivamente de la firma verificada del Access JWT (`req.user.tenantId`).
  2. **En PostgreSQL 16:** Cada consulta corre dentro de `withTenant()`, que abre una transacción como rol `sms_runtime` (sin privilegio `BYPASSRLS`) y ejecuta `SET LOCAL app.tenant_id = $1`. Las políticas Row-Level Security (RLS) bloquean a nivel de motor cualquier fila de otro tenant.
  3. **En la Caché (`Criterio 11`):** `TenantCacheService` fuerza el prefijo `cache:t:{tenantId}:{namespace}:{key}`. Está probado en `backend/tests/cache-service.test.cjs` que invalidar o leer en el Tenant A jamás toca los datos del Tenant B.

### P2: ¿Qué ocurre si se corta el internet en la portería del colegio a las 07:45 AM en plena hora punta de ingreso?
* **Respuesta (Squad 2):**
  * El Kiosco de Portería (`AsistenciaModuleView.tsx`) implementa una arquitectura **Offline-First**. Al perder conexión, las lecturas QR se encolan instantáneamente en el almacenamiento local del navegador (`< 15 ms`) guardando solo el token opaco del carné, fecha y hora (sin exponer DNI en texto plano para cumplir la Ley N.° 29733, `ADR-008`). Cuando vuelve la red, el botón de sincronización envía el lote completo a `POST /api/v1/attendance/sync-batch`, que hace un `INSERT ... ON CONFLICT (matricula_id, fecha) DO UPDATE` idempotente sin duplicar asistencias.

### P3: ¿Cómo evitan que 30 docentes guardando notas al mismo tiempo saturen la base de datos o sobrescriban el trabajo de otro?
* **Respuesta (Squad 3):**
  1. **Debounce de 400 ms:** La planilla Modo Excel no dispara una petición HTTP por cada tecla presionada; agrupa los cambios tras 400 ms de pausa y los envía en lote a `PATCH /api/v1/grades/batch`.
  2. **Bloqueo Optimista (`version_lock`):** Cada celda en `calificaciones` tiene un contador `version_lock`. Si dos sesiones intentan modificar la misma nota con una versión desactualizada, el backend detecta la colisión con `SELECT ... FOR UPDATE`, reporta `OPTIMISTIC_LOCK_CONFLICT` y evita sobrescrituras silenciosas.

### P4: ¿Cómo puede una universidad o padre de familia verificar que una boleta de notas impresa no fue adulterada en un editor de PDF?
* **Respuesta (Squad 5):**
  * Al emitir el documento (`POST /api/v1/documents/issue`), el backend congela una instantánea JSONB con las notas oficiales, calcula un hash criptográfico `SHA-256` y genera un token QR de 64 caracteres cuyos primeros 32 caracteres codifican el `tenant_id` (`generateTenantBoundToken`). Al escanear el QR (`GET /api/v1/public/verify/:token`), el verificador público consulta la instantánea original inmutable en PostgreSQL sin pedir login y muestra en pantalla las calificaciones reales junto con el sello `SHA-256`, dejando en evidencia cualquier alteración en el papel.

### P5: ¿Cómo se verificaron la escalabilidad de la base de datos y la resistencia bajo carga?
* **Respuesta (Transversal / QA):**
  1. **Escalabilidad SQL (`Criterio 9`):** La suite `database/tests/escalabilidad-explain.test.mjs` ejecuta `EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON)` sobre un motor PostgreSQL real compilado a WebAssembly (PGlite) con las 15 migraciones aplicadas, verificando tiempos de ejecución `< 100 ms` y el uso de índices ciegos (`documento_hash`) y compuestos por `tenant_id`.
  2. **Pruebas de Carga k6 (`Criterio 13`):** El script `tests/k6/load-test-16-criterios.js` modela 3 escenarios concurrentes con umbrales bloqueantes alineados a los RNF: escaneo de kiosco `p(95) < 300 ms`, guardado batch de notas `p(95) < 1500 ms` y verificación pública QR `p(95) < 500 ms`.
