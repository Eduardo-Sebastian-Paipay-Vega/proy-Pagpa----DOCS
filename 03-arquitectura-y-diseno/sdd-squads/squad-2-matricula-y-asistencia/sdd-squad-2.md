# Documento de Diseño de Software (SDD) — Squad 2: Matrícula y Asistencia

### Planteles de Aplicación "Guamán Poma de Ayala" — UNSCH
**Servicio Social Universitario IS-480 (2026-II)**  
**Estándar Normativo:** IEEE 1016-2009 / ISO/IEC/IEEE 42010

---

## Metadatos del Documento

| Campo | Detalle |
|---|---|
| **Squad Responsable** | Squad 2: Matrícula y Asistencia |
| **Líder Técnico** | Eduardo Sebastian Paipay Vega (`@Eduardo-Sebastian-Paipay-Vega`) — *Líder de Proyecto* |
| **Rama de Desarrollo** | `criterio-zapata` / `dev` |
| **Módulos Asignados** | M4 (Matrícula y Estructura Académica), M5 (Asistencia Escolar y Kiosco QR), M6 (Prácticas Preprofesionales EPIS-UNSCH), M7 (Control de Horas Lectivas Docentes) |
| **Requisitos Trazables** | `RF-15` al `RF-35`, `RF-74`, `RF-77`, `RF-78` (24 Requisitos Funcionales) |
| **Casos de Uso** | `CU-15` al `CU-35`, `CU-74`, `CU-77`, `CU-78` (24 Casos de Uso) |
| **Versión del SDD** | v1.1.0 |
| **Estado** | Aprobado y Verificado contra Implementación Real |

---

## 1. Introducción y Alcance del Módulo

### 1.1. Propósito del Documento
El presente Documento de Diseño de Software (SDD) formaliza la arquitectura técnica, el diseño de componentes, el modelo de datos PostgreSQL con aislamiento RLS multi-tenant, los contratos REST/WebSocket y la interfaz Next.js del **Squad 2 (Matrícula y Asistencia)** conforme al estándar IEEE 1016-2009.

### 1.2. Alcance Funcional
* **M4 — Matrícula, Padrón y Estructura Curricular (`RF-15` al `RF-19`, `RF-78`):** Gestión de secciones y aforos con bloqueo pesimista `FOR UPDATE`, matrícula regular/extemporánea, retiros/traslados con sustento, catálogo de áreas y competencias CNEB, planes de estudio, asignación de carga lectiva docente e importación masiva de nóminas SIAGIE con hash SHA-256.
* **M5 — Control de Asistencia, Carnés QR y Kiosco Offline-First (`RF-20` al `RF-27`, `RF-77`):** Emisión y rotación de carnés escolares con token QR criptográfico de 64 caracteres, lectura óptica en Kiosco de Portería con SLA < 200 ms (RNF-03 ≤ 300 ms), cola resiliente Offline-First en navegador con sincronización en lote idempotente (`POST /api/v1/attendance/sync-batch`), justificación auditada de tardanzas/faltas y alertas automáticas a apoderados vinculados.
* **M6 y M7 — Prácticas Preprofesionales UNSCH y Horas Lectivas (`RF-28` al `RF-35`, `RF-74`):** Marcación de ingreso y salida de practicantes, cálculo automático de horas efectivas, validación y conformidad por docente tutor y supervisión de cobertura de clases.

### 1.3. Supuestos y Restricciones Técnicas
* **Framework Frontend:** Next.js 15 (React 19, TypeScript estricto) en `frontend/modules/squads/squad_2_asistencia/`.
* **Backend:** Node.js + Express + TypeScript en `backend/src/routes/{academics,attendance,curriculum}.routes.ts`, protegido con `authenticateJwt`, `requireRoles` y `withTenant()`.
* **Base de Datos:** PostgreSQL 16 con RLS (`app.tenant_id`, rol `sms_runtime` sin `BYPASSRLS`) y pistas de auditoría inmutables (`AuditService.record`).
* **Cumplimiento Legal:** Ley N.° 29733 — los documentos de identidad de menores se almacenan cifrados con AES-256-GCM (`encryptDocument`) y búsqueda por índice ciego HMAC (`documentHash`). En almacenamiento local offline del kiosco solo se persisten tokens QR opacos y marcas de tiempo, sin almacenar DNI en texto plano (mitigación D-15).

---

## 2. Vista Arquitectural del Módulo (Modelo C4)

### 2.1. Diagrama de Contenedores y Flujo de Componentes

```mermaid
flowchart TD
    subgraph Frontend["Capa de Presentación (Next.js 15 - Squad 2)"]
        UI["AsistenciaModuleView.tsx<br/>(Kiosco QR, Carnés, Justificaciones)"]
        OfflineStore["Cola Local Offline-First<br/>(IndexedDB / LocalStorage Buffer)"]
    end

    subgraph Backend["Capa de Servicios y Negocio (Node.js / Express)"]
        AcademicsAPI["academics.routes.ts<br/>(/api/v1/academics/*)"]
        AttendanceAPI["attendance.routes.ts<br/>(/api/v1/attendance/*)"]
        CurriculumAPI["curriculum.routes.ts<br/>(/api/v1/curriculum/*)"]
        NotifSvc["NotificationService + Realtime WS"]
        AuditSvc["AuditService (fn_registrar_auditoria)"]
    end

    subgraph Persistencia["Capa de Datos Multi-Tenant"]
        PG[(PostgreSQL 16 + RLS<br/>matriculas, carnes_escolares,<br/>asistencias_alumnos, cursos)]
        Redis[(Redis 7<br/>Pub/Sub & Sesiones)]
    end

    UI <-->|"Contingencia sin red"| OfflineStore
    UI -->|"POST /attendance/scan (<200ms)"| AttendanceAPI
    OfflineStore -->|"POST /attendance/sync-batch"| AttendanceAPI
    UI -->|"GET/POST /academics/*"| AcademicsAPI
    UI -->|"GET/POST /curriculum/*"| CurriculumAPI
    AcademicsAPI --> AuditSvc
    AttendanceAPI --> AuditSvc
    AttendanceAPI --> NotifSvc
    CurriculumAPI --> AuditSvc
    AcademicsAPI <--> PG
    AttendanceAPI <--> PG
    CurriculumAPI <--> PG
    NotifSvc <--> Redis
```

### 2.2. Diagrama de Secuencia: Escaneo Kiosco QR, Contingencia Offline y Sincronización en Lote (`RF-21`, `RF-25`, `RF-77`)

```mermaid
sequenceDiagram
    actor Porteria as Auxiliar de Portería
    participant UI as AsistenciaModuleView (Kiosco)
    participant Local as Cola Local Offline
    participant API as POST /api/v1/attendance/*
    participant PG as PostgreSQL 16 (RLS)
    participant WS as NotificationService (Apoderado)

    Porteria->>UI: Escanea Carné QR del Estudiante
    alt Modo En Línea (Conectividad activa)
        UI->>API: POST /attendance/scan { codigoQrToken, horaLimitePuntual }
        API->>PG: SELECT matricula activa por codigo_qr_token + tenant_id
        API->>PG: INSERT INTO asistencias_alumnos ON CONFLICT DO UPDATE
        alt Estado = TARDANZA_INJUSTIFICADA
            API->>PG: INSERT INTO notificaciones + avisos_inasistencia
            API->>WS: Publica evento ATTENDANCE_ALERT al apoderado
        end
        API-->>UI: 201 Created (< 200ms SLA)
    else Modo Offline (Contingencia de red)
        UI->>Local: Encola { id, codigoQrToken, fecha, horaRegistro, estado }
        Local-->>UI: Confirmación local inmediata (< 15ms)
        Note over UI,API: Al restablecer conectividad
        Porteria->>UI: Clic en "Sincronizar Lote"
        UI->>API: POST /attendance/sync-batch { registros: [...] }
        API->>PG: Upsert transaccional por lote + AuditService.record
        API-->>UI: 200 OK { sincronizados, omitidos }
    end
```

---

## 3. Diseño Detallado de Persistencia (PostgreSQL)

### 3.1. Modelo Entidad-Relación del Squad 2

```mermaid
erDiagram
    PERSONAS ||--o{ MATRICULAS : "se matricula"
    PERSONAS ||--o{ CARNES_ESCOLARES : "porta"
    GRADOS_SECCIONES ||--o{ MATRICULAS : "alberga"
    MATRICULAS ||--o{ ASISTENCIAS_ALUMNOS : "registra"
    CURSOS ||--o{ COMPETENCIAS : "define"
    CURSOS ||--o{ PLAN_ESTUDIOS : "integra"
    GRADOS_SECCIONES ||--o{ CARGA_LECTIVA : "asigna"
    USUARIOS ||--o{ ASISTENCIAS_PRACTICANTES : "registra horas"

    MATRICULAS {
        uuid id PK
        uuid tenant_id FK
        uuid anio_lectivo_id FK
        uuid estudiante_id FK
        uuid seccion_id FK
        string estado "REGULAR | EXTEMPORANEA | RETIRADO | TRASLADADO"
        date fecha_matricula
    }
    CARNES_ESCOLARES {
        uuid id PK
        uuid estudiante_id FK
        string codigo_qr_token UK
        boolean activo
        timestamptz fecha_emision
    }
    ASISTENCIAS_ALUMNOS {
        uuid id PK
        uuid matricula_id FK
        date fecha
        time hora_registro
        string estado "PRESENTE | TARDANZA_INJUSTIFICADA | ..."
        string origen "KIOSCO_PORTERIA | AULA_DOCENTE | REGULARIZACION_MANUAL"
        boolean justificada
        string observacion
    }
    ASISTENCIAS_PRACTICANTES {
        uuid id PK
        uuid practicante_id FK
        uuid tutor_docente_id FK
        date fecha
        time hora_ingreso
        time hora_salida
        numeric horas_computadas
        string estado_validacion "PENDIENTE | VALIDADA | OBSERVADA"
    }
```

### 3.2. Tablas Ejecutables y Políticas de Integridad
Las tablas residen en `database/migrations/20261022000000_baseline_consolidado.sql` y `20261022010300_s2_nucleo_estructura_academica.sql`:
* **`matriculas`:** Restricción `UNIQUE (tenant_id, anio_lectivo_id, estudiante_id)` que impide doble matrícula anual; control de aforo con bloqueo `SELECT ... FOR UPDATE` sobre `grados_secciones`.
* **`carnes_escolares`:** Token hash de 64 caracteres (`codigo_qr_token`) con rotación automática que desactiva carnés previos (`UPDATE carnes_escolares SET activo = false`).
* **`asistencias_alumnos`:** Clave única `(matricula_id, fecha)` para garantizar idempotencia tanto en escaneo directo como en `POST /api/v1/attendance/sync-batch`.
* **`importaciones_nomina`:** Registro inmutable del hash SHA-256 del archivo SIAGIE importado (`archivo_hash`), totales de creados, actualizados y detalle JSONB de rechazos.
* **`cursos`, `competencias`, `plan_estudios`, `carga_lectiva`:** Catálogo curricular CNEB aislado por `tenant_id`.

---

## 4. Contratos de Comunicación (API REST & WebSockets)

Todos los endpoints devuelven el sobre normativo de **ADR-005**: `{ "success": true, "data": ..., "timestamp": "..." }`.

| Método y Ruta | Roles Autorizados | RF / CU | Descripción Técnica |
|---|---|---|---|
| `GET /api/v1/academics/sections` | Autenticado | `RF-15` | Lista secciones con tutor, matriculados activos y vacantes disponibles. |
| `PATCH /api/v1/academics/sections/:id/tutor` | `SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`, `SECRETARIA` | `RF-15` | Asigna o actualiza el docente tutor de aula con auditoría. |
| `GET /api/v1/academics/enrollments` | Autenticado | `RF-16`, `RF-19` | Padrón y nómina filtrable por año, sección, estado y búsqueda `q`. |
| `POST /api/v1/academics/enrollments` | `SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`, `COORDINADOR_ACADEMICO` | `RF-16`, `RF-26` | Matricula estudiante (existente o nuevo con DNI cifrado), valida aforo y emite carné QR. |
| `PATCH /api/v1/academics/enrollments/:id/status` | `SUPERADMIN`, `DIRECTIVO`, `SECRETARIA` | `RF-16` | Registra retiro, traslado (exige `motivoRetiro`) o cambio de sección. |
| `POST /api/v1/academics/enrollments/import-siagie` | `SUPERADMIN`, `DIRECTIVO`, `SECRETARIA` | `RF-78` | Importa nómina SIAGIE en lote con hash SHA-256 y reporte de rechazos. |
| `GET /api/v1/academics/enrollments/imports` | Autenticado | `RF-78` | Historial auditable de importaciones de nómina SIAGIE. |
| `POST /api/v1/curriculum/courses` / `GET` | `SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO` | `RF-17` | Crea y consulta áreas curriculares CNEB y talleres. |
| `POST /api/v1/curriculum/courses/:courseId/competencies` | `SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO` | `RF-17` | Registra competencias ordenadas por curso CNEB. |
| `POST /api/v1/curriculum/study-plans` / `GET` | `SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO` | `RF-17` | Configura horas semanales del plan de estudios por nivel y grado. |
| `POST /api/v1/curriculum/teaching-loads` / `GET` | `SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO` | `RF-18` | Asigna carga lectiva docente por sección y curso con reemplazo histórico. |
| `POST /api/v1/attendance/qr/issue` | `SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`, `AUXILIAR` | `RF-26` | Emite o rota el token QR de 64 caracteres del carné escolar. |
| `GET /api/v1/attendance/qr/:studentId` | Autenticado | `RF-26` | Obtiene el carné QR activo del estudiante. |
| `POST /api/v1/attendance/scan` | `SUPERADMIN`, `DIRECTIVO`, `PORTERIA`, `AUXILIAR`, `DOCENTE` | `RF-21`, `RF-24`, `RF-27`, `RF-77` | Escaneo rápido en kiosco (< 200 ms), clasifica puntualidad y notifica por WebSocket. |
| `POST /api/v1/attendance/sync-batch` | `SUPERADMIN`, `DIRECTIVO`, `PORTERIA`, `AUXILIAR`, `DOCENTE` | `RF-20`, `RF-25` | Sincroniza hasta 500 registros acumulados en modo desconectado. |
| `PATCH /api/v1/attendance/:id/justify` | `SUPERADMIN`, `DIRECTIVO`, `AUXILIAR`, `TUTOR_AULA`, `SECRETARIA` | `RF-22`, `RF-77` | Justifica inasistencia/tardanza, audita el cambio y envía rectificación al apoderado. |
| `GET /api/v1/attendance/records` | Autenticado | `RF-23` | Récord histórico de asistencia filtrable por sección, fecha o estudiante. |
| `POST /api/v1/attendance/internships/check-in` | `SUPERADMIN`, `DIRECTIVO`, `PRACTICANTE`, `TUTOR_AULA`, `DOCENTE` | `RF-28`, `RF-30`, `RF-32` | Registra jornada de practicante UNSCH y calcula horas efectivas. |
| `PATCH /api/v1/attendance/internships/:id/validate` | `SUPERADMIN`, `DIRECTIVO`, `TUTOR_AULA`, `DOCENTE`, `COORDINADOR_ACADEMICO` | `RF-29`, `RF-33`, `RF-74` | Valida u observa horas de práctica con comentario del docente tutor. |
| `GET /api/v1/attendance/internships` | Autenticado | `RF-30`, `RF-31`, `RF-34`, `RF-35` | Lista jornadas, horas acumuladas y estado de conformidad de prácticas. |

---

## 5. Diseño de Interfaz de Usuario en Next.js (Feature-First)

### 5.1. Estructura de Directorios
```text
frontend/modules/squads/squad_2_asistencia/
└── AsistenciaModuleView.tsx      # Kiosco QR, Cola Offline-First, Nómina, Modal Carné QR e Impresión, Modal Justificación
```

### 5.2. Ergonomía Visual y Resiliencia
* **Telemetría SLA en vivo:** Indicador visual de latencia en milisegundos (`lastLatencyMs`) comparado contra el presupuesto `< 200 ms`.
* **Conmutador y Búfer Offline-First:** Permite operar sin red almacenando lecturas en `sms_porteria_offline_queue_v1` y sincronizarlas en un clic mediante `/attendance/sync-batch`.
* **Carné Escolar Imprimible (`RF-26`):** Modal con diseño institucional UNSCH, código QR vectorial y disparo directo a `window.print()`.

---

## 6. Matriz de Trazabilidad Bidireccional (24 RF del Squad 2)

| Requisito | Caso de Uso | Tabla(s) PostgreSQL | Endpoint(s) API | Componente Next.js |
|---|---|---|---|---|
| `RF-15` | `CU-15` | `personas`, `grados_secciones` | `GET /api/v1/academics/sections`, `PATCH /api/v1/academics/sections/:id/tutor` | `AsistenciaModuleView` |
| `RF-16` | `CU-16` | `matriculas`, `grados_secciones` | `POST /api/v1/academics/enrollments`, `PATCH /api/v1/academics/enrollments/:id/status` | `AsistenciaModuleView` |
| `RF-17` | `CU-17` | `cursos`, `competencias`, `plan_estudios` | `GET/POST /api/v1/curriculum/courses`, `POST /api/v1/curriculum/study-plans` | `AsistenciaModuleView` |
| `RF-18` | `CU-18` | `carga_lectiva` | `GET/POST /api/v1/curriculum/teaching-loads` | `AsistenciaModuleView` |
| `RF-19` | `CU-19` | `matriculas`, `personas` | `GET /api/v1/academics/enrollments` | `AsistenciaModuleView` |
| `RF-20` | `CU-20` | `asistencias_alumnos` | `POST /api/v1/attendance/sync-batch` (`origen=AULA_DOCENTE`) | `AsistenciaModuleView` |
| `RF-21` | `CU-21` | `asistencias_alumnos`, `carnes_escolares` | `POST /api/v1/attendance/scan` | `AsistenciaModuleView` |
| `RF-22` | `CU-22` | `asistencias_alumnos`, `avisos_inasistencia` | `PATCH /api/v1/attendance/:id/justify` | `AsistenciaModuleView` (Modal Justificación) |
| `RF-23` | `CU-23` | `asistencias_alumnos` | `GET /api/v1/attendance/records` | `AsistenciaModuleView` (Tabla Nómina) |
| `RF-24` | `CU-24` | `asistencias_alumnos`, `notificaciones` | `POST /api/v1/attendance/scan`, `GET /api/v1/analytics/attendance/risk-dropout` | `AsistenciaModuleView` |
| `RF-25` | `CU-25` | `asistencias_alumnos` + Cola Local | `POST /api/v1/attendance/sync-batch` | `AsistenciaModuleView` (Cola Offline-First) |
| `RF-26` | `CU-26` | `carnes_escolares` | `POST /api/v1/attendance/qr/issue`, `GET /api/v1/attendance/qr/:studentId` | `AsistenciaModuleView` (Modal Carné QR) |
| `RF-27` | `CU-27` | `asistencias_alumnos` + Redis Pub/Sub | `POST /api/v1/attendance/scan` (`NotificationService.publish`) | `AsistenciaModuleView` |
| `RF-28` | `CU-28` | `asistencias_practicantes` | `POST /api/v1/attendance/internships/check-in` | `AsistenciaModuleView` |
| `RF-29` | `CU-29` | `asistencias_practicantes` | `POST /api/v1/attendance/internships/check-in` (`tutorDocenteId`) | `AsistenciaModuleView` |
| `RF-30` | `CU-30` | `asistencias_practicantes` | `GET /api/v1/attendance/internships` | `AsistenciaModuleView` |
| `RF-31` | `CU-31` | `asistencias_practicantes`, `documentos_emitidos` | `GET /api/v1/attendance/internships` | `AsistenciaModuleView` |
| `RF-32` | `CU-32` | `carga_lectiva`, `asistencias_practicantes` | `GET /api/v1/curriculum/teaching-loads`, `POST /api/v1/attendance/internships/check-in` | `AsistenciaModuleView` |
| `RF-33` | `CU-33` | `asistencias_practicantes` | `PATCH /api/v1/attendance/internships/:id/validate` | `AsistenciaModuleView` |
| `RF-34` | `CU-34` | `asistencias_practicantes` | `GET /api/v1/attendance/internships` | `AsistenciaModuleView` |
| `RF-35` | `CU-35` | `carga_lectiva`, `asistencias_practicantes` | `GET /api/v1/attendance/internships`, `GET /api/v1/curriculum/teaching-loads` | `AsistenciaModuleView` |
| `RF-74` | `CU-74` | `asistencias_practicantes` | `PATCH /api/v1/attendance/internships/:id/validate` | `AsistenciaModuleView` |
| `RF-77` | `CU-77` | `avisos_inasistencia`, `notificaciones` | `POST /api/v1/attendance/scan`, `PATCH /api/v1/attendance/:id/justify` | `AsistenciaModuleView` |
| `RF-78` | `CU-78` | `importaciones_nomina`, `personas`, `matriculas` | `POST /api/v1/academics/enrollments/import-siagie`, `GET /api/v1/academics/enrollments/imports` | `AsistenciaModuleView` |
