# Auditoría de Privacidad, PostgreSQL RLS, Paridad Worker/D1 y Performance DBA (`SDD-2026-052`)

**Sistema:** Intranet Escolar — Planteles de Aplicación "Guamán Poma de Ayala" (UNSCH)  
**Fecha de auditoría y blindaje:** `2026-11-27`  
**Rama Git:** `dev` (sobre línea base `3170092c`)  
**Alcance:** Base de Datos (PostgreSQL 16 + Cloudflare D1), Backend Dual (Express + Cloudflare Worker Hono), Frontend Next.js (`RF-07`), Suite Zero-Leakage, Benchmark `EXPLAIN (ANALYZE, BUFFERS)` y Playwright E2E.

---

## 1. Hallazgos de Fase 0 (Auditoría Previa Exacta)

1. **Esquema PostgreSQL y Enlace Salón–Maestro (`RF-07`):**
   - `grados_secciones` ([`20261022010300_s2_nucleo_estructura_academica.sql`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/database/migrations/20261022010300_s2_nucleo_estructura_academica.sql#L7-L56)) ya modela `tutor_id` (`fk_secciones_tutor` → `usuarios(tenant_id, id)`).
   - `carga_lectiva` ([`20261022010300_s2_nucleo_estructura_academica.sql`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/database/migrations/20261022010300_s2_nucleo_estructura_academica.sql#L117-L138)) modela el enlace explícito `(seccion_id, curso_id, docente_id, horas_semanales, activo)` con índice único parcial `uq_carga_vigente ON carga_lectiva (seccion_id, curso_id) WHERE activo`.
   - Nombres reales en BD frente a alias conceptuales: `asistencias_alumnos`, `carnes_escolares`, `credenciales_institucionales`, `documentos_emitidos` (`fecha_emision`), `logs_auditoria` (`timestamp_utc`), `consentimientos_datos` (`revocado_en IS NULL`) y `apoderados_estudiantes` (`activo = true AND confirmado_en IS NOT NULL`).
2. **Brecha RLS Original:**
   - [`20261022010500_s1_rls_y_permisos.sql`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/database/migrations/20261022010500_s1_rls_y_permisos.sql#L18-L45) y [`20261122000300_s1_tenant_rls_tablas_heredadas.sql`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/database/migrations/20261122000300_s1_tenant_rls_tablas_heredadas.sql#L62-L63) solo definían políticas `PERMISSIVE` por `tenant_id = app_tenant_id()`, sin variables de sesión `app.current_persona_id` / `app.current_active_role` ni políticas `AS RESTRICTIVE` por rol.
3. **Filtración Horizontal Docente y Caché Global en API:**
   - Endpoints de `academics` (`/sections`, `/enrollments`), `curriculum` (`/courses`, `/teaching-loads`, `/activities`), `attendance` (`/records`, `/sync-batch`, `/:id/justify`), `grades` (`/evaluations`, `/sheet`, `/batch`, `/publish`, `/conclusions`, `/import-excel`) y `analytics` (`/academic/heatmap`, `/academic/merit-ranking`, `/attendance/risk-dropout`, `/attendance/daily-heatmap`, `/compliance/teachers`, `/student/:studentId/radar-360`) permitían a un `DOCENTE`/`DOCENTE_CONTRATADO`/`TUTOR_AULA` consultar o mutar secciones ajenas; además `TenantCacheService` usaba claves compartidas sin segmentación por docente.
4. **Brecha de Gestión `RF-07` en API/UI:**
   - `POST /api/v1/school/years/:id/sections` y [`SchoolConfigPanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_1_core/components/SchoolConfigPanel.tsx) no exponían asignación de `tutorId` ni `carga_lectiva` por áreas curriculares.

---

## 2. Arquitectura de Privacidad PostgreSQL 16 RLS + Paridad Worker/D1

### 2.1 Flujo de Contexto Transaccional y Defensa en Profundidad

```mermaid
flowchart LR
  Req["Request JWT + X-Active-Role"] --> Auth["authenticateJwt (Express / Worker)"]
  Auth --> ALS["AsyncLocalStorage RlsSessionContext"]
  ALS --> Tx["withTenant() -> SET LOCAL app.current_tenant_id, app.user_id, app.current_persona_id, app.current_active_role"]
  Auth --> Guard["privacy-scope.ts (Express & Worker/D1)"]
  Tx --> RLS["PostgreSQL 16 Policies AS RESTRICTIVE + SECURITY DEFINER"]
  Guard --> D1["Cloudflare Worker/D1 TenantDb"]
  RLS --> Zero["Zero-Leakage 4 Visiones"]
  D1 --> Zero
```

### 2.2 Matriz de Políticas RLS Implementadas (`20261127000200_rls_privacidad_docente_indices.sql`)

Todas las políticas se definen con `AS RESTRICTIVE` sobre las tablas protegidas (combinándose mediante `AND` con `p_<table>_tenant`) y utilizando funciones `SECURITY DEFINER` (`SET search_path = public, pg_temp`, propiedad del rol migrador, sin recursión RLS y manteniendo `0` objetos propiedad de `sms_app`):

| Tabla | Visión 1: Administración (`SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`, `COORDINADOR_ACADEMICO`) | Visión 2: Profesor (`DOCENTE`, `DOCENTE_CONTRATADO`, `TUTOR_AULA`) | Visión 3: Padre de Familia (`APODERADO` + Ley N.° 29733 vigente) | Visión 4: Alumno (`ESTUDIANTE`) |
|---|---|---|---|---|
| `grados_secciones` | `SELECT`/`INSERT`/`UPDATE`/`DELETE` completo en tenant | `SELECT` solo secciones donde `tutor_id = app_user_id()` o `carga_lectiva` activa; escrituras bloqueadas | `SELECT` solo secciones de hijos vinculados activos con `consentimientos_datos` vigente | `SELECT` solo sección de su matrícula activa |
| `carga_lectiva` | `SELECT`/`INSERT`/`UPDATE`/`DELETE` completo en tenant | `SELECT` solo asignaciones propias o de su tutoría | `SELECT` solo áreas de secciones de sus hijos | `SELECT` solo áreas de su sección |
| `matriculas` | `SELECT`/`INSERT`/`UPDATE`/`DELETE` completo en tenant | `SELECT` solo matrículas de sus secciones (`fn_rls_docente_tiene_seccion`) | `SELECT` solo matrículas de hijos vinculados con consentimiento vigente | `SELECT` solo su propia matrícula (`estudiante_id = app_persona_id()`) |
| `asistencias_alumnos` | `SELECT`/`INSERT`/`UPDATE`/`DELETE` completo en tenant | `SELECT`/`INSERT`/`UPDATE` solo matrículas de sus secciones (`fn_rls_docente_tiene_matricula`) | `SELECT` solo asistencia de hijos vinculados con consentimiento vigente | `SELECT` solo su propia asistencia |
| `evaluaciones` | `SELECT`/`INSERT`/`UPDATE`/`DELETE` completo en tenant | `SELECT`/`INSERT`/`UPDATE`/`DELETE` solo en `(seccion_id, curso_id)` asignados (`fn_rls_docente_edita_curso`) | `SELECT` solo evaluaciones de secciones de sus hijos | `SELECT` solo evaluaciones de su sección |
| `calificaciones` | `SELECT`/`INSERT`/`UPDATE`/`DELETE` completo en tenant | `SELECT` lectura curso/tutoría; `INSERT`/`UPDATE`/`DELETE` solo curso asignado | `SELECT` solo `publicada = true` de hijos vinculados con consentimiento | `SELECT` solo `publicada = true` de su matrícula |
| `conclusiones_descriptivas` | `SELECT`/`INSERT`/`UPDATE`/`DELETE` completo en tenant | `SELECT`/`INSERT`/`UPDATE`/`DELETE` según `fn_rls_docente_conclusion` | `SELECT` solo conclusiones de hijos vinculados con consentimiento | `SELECT` solo sus propias conclusiones |
| `actividades_evaluativas` | `SELECT`/`INSERT`/`UPDATE`/`DELETE` completo en tenant | `SELECT`/`INSERT`/`UPDATE`/`DELETE` según `(seccion_id, curso_id)` asignados | `SELECT` solo actividades de secciones de sus hijos | `SELECT` solo actividades de su sección |
| `apoderados_estudiantes` | `SELECT`/`INSERT`/`UPDATE`/`DELETE` completo en tenant | `SELECT` solo apoderados de alumnos de sus secciones | `SELECT` solo sus propios vínculos (`apoderado_id = app_persona_id()`) | `SELECT` solo vínculos propios (`estudiante_id = app_persona_id()`) |
| `carnes_escolares` | `SELECT`/`INSERT`/`UPDATE`/`DELETE` completo en tenant | `TUTOR_AULA`: `SELECT` alumnos de su sección | `SELECT` solo carnés de hijos vinculados con consentimiento | `SELECT` solo su propio carné |
| `documentos_emitidos` | `SELECT`/`INSERT`/`UPDATE`/`DELETE` completo en tenant | **Bloqueado (`FALSE`)** | `SELECT` solo documentos de hijos vinculados con consentimiento | `SELECT` solo sus propios documentos |
| `solicitudes_certificado` | `SELECT`/`INSERT`/`UPDATE`/`DELETE` completo en tenant | **Bloqueado (`FALSE`)** | `SELECT`/`INSERT` solo para hijos vinculados con consentimiento | `SELECT`/`INSERT` solo para sí mismo |

---

## 3. Modelo y UI de Creación de Salones y Enlace Salón–Maestro (`RF-07`)

- **Backend Dual (`school.routes.ts` y `worker/routes/school.ts`):**
  - `GET /api/v1/school/sections` y `GET /api/v1/school/years/:id/sections` devuelven ocupación real (`matriculados_activos`), `sede_nombre`, `tutor_id` / `tutor_nombres` y `asignaciones_docentes[]` desde `carga_lectiva`.
  - `POST /api/v1/school/sections`, `POST /api/v1/school/years/:id/sections` y `PATCH /api/v1/school/sections/:id` validan que `tutorId` y `docenteId` pertenezcan activos al tenant, que los cursos coincidan con el `nivel` de la sección, evitan cursos duplicados en el mismo salón y registran auditoría (`CREATE_SECTION`, `UPDATE_SECTION_TEACHERS`) en `logs_auditoria`.
- **Frontend ([`SchoolConfigPanel.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/squads/squad_1_core/components/SchoolConfigPanel.tsx)):**
  - En `/intranet/administracion/anio-escolar` (sub-pestaña `secciones-aforos`), se reemplazó la ocupación estimada (`0.85`) por `matriculadosActuales ?? 0`, se añadieron columnas **Tutor de Salón** y **Docentes por Área**, selector de sede/tutor al crear sección y diálogo **"Enlace Salón–Maestro (RF-07)"** para gestionar `carga_lectiva`.

---

## 4. Auditoría de Rendimiento DBA (`EXPLAIN (ANALYZE, BUFFERS)`)

Índices compuestos creados en [`20261127000200_rls_privacidad_docente_indices.sql`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/database/migrations/20261127000200_rls_privacidad_docente_indices.sql#L448-L474) y replicados a D1 (`88` índices en [`0002_indices_triggers.sql`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/database/d1/migrations/core/0002_indices_triggers.sql)):
- `idx_matriculas_tenant_seccion_estado (tenant_id, seccion_id, estado)`
- `idx_asistencia_est_tenant_fecha_matricula (tenant_id, fecha, matricula_id, estado)`
- `idx_calificaciones_matricula_eval_pub (matricula_id, evaluacion_id, publicada)`
- `idx_apoderados_est_apoderado_activo (apoderado_id, activo, estudiante_id)`
- `idx_asignaciones_docente_seccion (tenant_id, docente_id, seccion_id, activo)`
- `idx_documentos_tenant_estudiante_fecha (tenant_id, estudiante_id, fecha_emision DESC)`
- `idx_logs_auditoria_tenant_fecha (tenant_id, timestamp_utc DESC)`
- `idx_evaluaciones_seccion_curso_periodo (tenant_id, seccion_id, curso_id, periodo_id)`
- `idx_conclusiones_matricula_curso_periodo (tenant_id, matricula_id, curso_id, periodo_id)`

### Resultados Observados (`EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON)` en PGlite — Lote 120 alumnos)

| Consulta Crítica | Antes (ms) | Después (ms) | Plan de Ejecución Observado | Estado (`< 15 ms`) |
|---|---:|---:|---|---|
| 1. Planilla Modo Excel (`calificaciones`) | `0.744` | `0.929` | `Bitmap Heap Scan -> Bitmap Index Scan` | Cumple |
| 2. Mapa de Calor Diario (`asistencias_alumnos`) | `0.456` | `0.427` | `Bitmap Heap Scan -> Bitmap Index Scan` | Cumple |
| 3. Consulta Familiar de Notas (`apoderados_estudiantes`) | `0.043` | `0.045` | `Index Scan` | Cumple |
| 4. Asistencia de Aula / Nómina (`matriculas`) | `0.299` | `0.130` | `Bitmap Heap Scan -> Bitmap Index Scan` | Cumple |
| 5. Listado de Documentos Emitidos (`documentos_emitidos`) | `0.094` | `0.045` | `Limit -> Index Scan` | Cumple |
| 6. Auditoría SHA-256 por Tenant/Fecha (`logs_auditoria`) | `0.161` | `0.140` | `Limit -> Append -> Index Scan` | Cumple |

*(Nota: en corrida previa del mismo benchmark también se midió mejora `4.892 ms → 0.091 ms` en `apoderados_estudiantes` con `Index Scan` tras `ANALYZE` completo).*

---

## 5. Matriz de Resultados de Pruebas Zero-Leakage y E2E

| Escenario | Cobertura Verificada | Resultado |
|---|---|---|
| **Test 1 — Creación Salón A/B + Enlace Maestro (`RF-07`)** | `POST/PATCH /school/sections`, `grados_secciones`, `carga_lectiva`, `logs_auditoria` | **PASS** |
| **Test 2 — Aislamiento Horizontal Maestros (`Profesor 1` vs `Salón B`)** | PostgreSQL RLS (`sms_app`) `0` filas + rechazo `INSERT`; Worker/D1 `403 ACCESS_DENIED` en `enrollments`, `attendance`, `sync-batch`, `grades/sheet`, `grades/batch`, `evaluations`, `analytics/360` | **PASS** |
| **Test 3 — Aislamiento Padres (`IDOR` + Ley N.° 29733)** | `Padre A` bloqueado (`403`) en `Alumno B` / `Salón B`; padre sin `consentimientos_datos` activo recibe `0` filas en RLS | **PASS** |
| **Test 4 — Aislamiento `ESTUDIANTE`** | `Alumno A` solo recibe `publicada = true` (`18`), oculta `publicada = false` (`13`), `403` ante `Alumno B` y rutas docentes | **PASS** |
| **Test 5 — Conmutación Multirrol (`X-Active-Role`)** | Usuario `['DIRECTIVO', 'DOCENTE', 'APODERADO']`: `DIRECTIVO` (2 salones) → `DOCENTE` (`Salón A`) → `APODERADO` (`Alumno A`) en RLS y Worker | **PASS** |
| **Test 6 — Benchmark `EXPLAIN ANALYZE`** | 6 consultas críticas con `Index Scan` / `Bitmap Index Scan` en `< 1 ms` (umbral `< 15 ms`) | **PASS** |
| **Playwright E2E Chromium (`privacidad-4-visiones.spec.mjs`)** | Navegador Chromium real contra servidor HTTP Worker/D1 validando `RF-07`, 4 visiones y `X-Active-Role` | **PASS (`1/1`)** |

### Baterías Globales Ejecutadas (`0 errores`)
- `packages/contracts`: `node scripts/check-inventory.mjs` → `49 paths y 61 operaciones preservados`.
- `database`: `migraciones.test.mjs`, `worker-parity-suite.test.mjs`, `d1-tenant-isolation.test.mjs`, `pg-to-d1.test.mjs`, `privacidad-rls-aislamiento.test.mjs` → **`64/64` PASS** (`0 fail`).
- `backend`: `npm run build`, `npm run worker:check`, `npm test` → **`23/23` PASS** (`0` errores TS).
- `frontend`: `audit_primereact.py` (`0` errores), `npm run lint` (`0` errores), `npm run build` (`OK`), Playwright E2E Chromium (`1/1` PASS).
