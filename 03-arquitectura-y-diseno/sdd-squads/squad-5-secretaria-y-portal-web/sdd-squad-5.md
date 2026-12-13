# Documento de Diseño de Software (SDD) — Squad 5: Secretaría y Portal Web

### Planteles de Aplicación "Guamán Poma de Ayala" — UNSCH
**Servicio Social Universitario IS-480 (2026-II)**  
**Estándar Normativo:** IEEE 1016-2009 / ISO/IEC/IEEE 42010

---

## Metadatos del Documento

| Campo | Detalle |
|---|---|
| **Squad Responsable** | Squad 5: Secretaría y Portal Web |
| **Líder Técnico** | Cesar Antonio Leon Reyna (`@cesarleon27-ai`) |
| **Rama de Desarrollo** | `criterio-zapata` / `dev` |
| **Módulos Asignados** | M11 (Emisión Documental Oficial, Firma SHA-256, Verificador Público QR y Exportación SIAGIE), M13 (Portal Web Institucional, Noticias, Cartelera y Mesa de Partes Virtual) |
| **Requisitos Trazables** | `RF-59` al `RF-64`, `RF-69` al `RF-71`, `RF-84` al `RF-88` (14 Requisitos Funcionales) |
| **Casos de Uso** | `CU-59` al `CU-64`, `CU-69` al `CU-71`, `CU-84` al `CU-88` (14 Casos de Uso) |
| **Versión del SDD** | v1.1.0 |
| **Estado** | Aprobado y Verificado contra Implementación Real |

---

## 1. Introducción y Alcance del Módulo

### 1.1. Propósito del Documento
El presente Documento de Diseño de Software (SDD) define la arquitectura técnica, el esquema criptográfico de emisión y verificación pública de documentos escolares (`SHA-256` + token vinculado al tenant), el flujo de Mesa de Partes Virtual sin cuenta, el gestor editorial de noticias y la exportación de paquetes compatibles con SIAGIE del **Squad 5 (Secretaría y Portal Web)** según la norma IEEE 1016-2009.

### 1.2. Alcance Funcional
* **M11 — Emisión Documental Criptográfica, Trámites de Certificados y Exportación SIAGIE (`RF-59` al `RF-64`, `RF-87`, `RF-88`):**
  * Emisión de boletas de notas, certificados de estudios, constancias de matrícula/conducta y actas oficiales con instantánea inmutable JSONB (`metadata_snapshot_json`), firma criptográfica `SHA-256` y token QR de 64 caracteres (`generateTenantBoundToken`).
  * Verificador público sin autenticación (`GET /api/v1/public/verify/:token` y ruta Next.js `/verificar/[token]`) que extrae el `tenant_id` del token para establecer contexto RLS seguro sin exponer otras instituciones.
  * Solicitud en línea y resolución de certificados (`solicitudes_certificado`) con ventana de descarga de 30 días.
  * Generación auditada de paquetes de exportación para carga manual en SIAGIE (`exportaciones_siagie`).
* **M13 — Portal Web Institucional, Noticias y Mesa de Partes Virtual (`RF-69` al `RF-71`, `RF-84` al `RF-86`):**
  * Portal público institucional en Next.js (`frontend/app/(landing)/*` y `frontend/modules/landing/*`) con noticias, comunicados de cartelera, admisión, niveles educativos y contacto.
  * Gestor editorial de noticias con validación obligatoria de texto alternativo (`portadaAlt`, `textoAlternativo`) por accesibilidad WCAG 2.1 AA y trazabilidad de compartición en Facebook oficial.
  * Mesa de Partes Virtual ciudadana (`POST /api/v1/public/mesa-partes/submit`) con generación atómica de correlativo anual (`MP-YYYY-NNNNNN`), código de seguimiento público (`GET /api/v1/public/mesa-partes/track/:codigo`) y bandeja interna de derivación entre áreas.

---

## 2. Vista Arquitectural del Módulo (Modelo C4)

### 2.1. Diagrama de Contenedores y Flujo de Componentes

```mermaid
flowchart TD
    subgraph Frontend["Capa de Presentación (Next.js 15 - Squad 5)"]
        Landing["Portal Web Público<br/>(frontend/app/(landing)/* & modules/landing/*)"]
        Verifier["Verificador Público QR<br/>(/verificar/[token])"]
        SecView["SecretariaModuleView.tsx<br/>(Emisión SHA-256 y Archivo Histórico)"]
    end

    subgraph Backend["Capa de Servicios y Negocio (Node.js / Express)"]
        PublicAPI["publicPortalRouter<br/>(/api/v1/public/*)"]
        DocsAPI["documents.routes.ts<br/>(/api/v1/documents/*)"]
        PortalAPI["portal.routes.ts<br/>(/api/v1/portal/*)"]
        CacheSvc["TenantCacheService<br/>(Caché de Portal Público + Invalidación)"]
        AuditSvc["AuditService (Ley 29733)"]
    end

    subgraph Persistencia["Capa de Datos Multi-Tenant"]
        PG[(PostgreSQL 16 + RLS<br/>documentos_emitidos, solicitudes_certificado,<br/>noticias, comunicados_cartelera,<br/>expedientes_mesa_partes, exportaciones_siagie)]
    end

    Landing -->|"GET /public/portal/:codigoModular"| PublicAPI
    Landing -->|"POST /public/mesa-partes/submit"| PublicAPI
    Verifier -->|"GET /public/verify/:token"| PublicAPI
    SecView -->|"POST /documents/issue & GET /documents"| DocsAPI
    SecView -->|"GET/POST /portal/*"| PortalAPI
    PublicAPI <--> CacheSvc
    PortalAPI -->|"invalidateNamespace(tenantId, 'portal')"| CacheSvc
    PublicAPI <--> PG
    DocsAPI <--> PG
    PortalAPI <--> PG
    DocsAPI --> AuditSvc
    PortalAPI --> AuditSvc
```

### 2.2. Diagrama de Secuencia: Emisión Criptográfica SHA-256 y Verificación Pública QR (`RF-59`, `RF-60`)

```mermaid
sequenceDiagram
    actor Sec as Secretaría Académica
    participant UI as SecretariaModuleView
    participant DocsAPI as POST /api/v1/documents/issue
    participant PG as PostgreSQL 16 (RLS)
    actor Ext as Universidad / Apoderado (Sin Login)
    participant PubAPI as GET /api/v1/public/verify/:token

    Sec->>UI: Selecciona estudiante, tipo de documento y motivo
    UI->>DocsAPI: POST /documents/issue { tipo, estudianteId, metadataAdicional }
    DocsAPI->>PG: Consulta membrete institucional, datos del alumno y snapshot de notas
    DocsAPI->>DocsAPI: Genera tokenVerificacion (64 hex con prefijo tenant)
    DocsAPI->>DocsAPI: Calcula hashSha256 = SHA-256(tokenVerificacion + snapshot)
    DocsAPI->>PG: INSERT INTO documentos_emitidos + AuditService.record
    DocsAPI-->>UI: 201 Created { id, tokenVerificacion, hashSha256, urlVerificacionPublica }

    Note over Ext,PubAPI: Verificación Pública Desacoplada (Cero Credenciales)
    Ext->>PubAPI: GET /api/v1/public/verify/:token
    PubAPI->>PubAPI: extractTenantFromToken(token) -> UUID del tenant
    PubAPI->>PG: SET LOCAL app.tenant_id y consulta documentos_emitidos
    alt Token válido y documento activo
        PubAPI-->>Ext: 200 OK { valido: true, estadoVerificacion: 'AUTENTICO_VIGENTE', hashSha256, datos }
    else Token inexistente o alterado
        PubAPI-->>Ext: 404 Not Found { error: { code: 'DOCUMENT_NOT_FOUND' } }
    end
```

---

## 3. Diseño Detallado de Persistencia (PostgreSQL)

### 3.1. Modelo Entidad-Relación del Squad 5

```mermaid
erDiagram
    PERSONAS ||--o{ DOCUMENTOS_EMITIDOS : "titular de"
    PERSONAS ||--o{ SOLICITUDES_CERTIFICADO : "solicita"
    DOCUMENTOS_EMITIDOS ||--o| SOLICITUDES_CERTIFICADO : "resuelve"
    NOTICIAS ||--o{ NOTICIAS_GALERIA : "contiene imágenes"
    EXPEDIENTES_MESA_PARTES ||--o{ EXPEDIENTES_ADJUNTOS : "adjunta"
    EXPEDIENTES_MESA_PARTES ||--o{ EXPEDIENTES_MOVIMIENTOS : "traza derivación"

    DOCUMENTOS_EMITIDOS {
        uuid id PK
        uuid tenant_id FK
        string tipo "BOLETA_NOTAS | CERTIFICADO_ESTUDIOS | ..."
        uuid estudiante_id FK
        string token_verificacion UK
        string hash_sha256
        jsonb metadata_snapshot_json
        timestamptz fecha_emision
        boolean activo
    }
    NOTICIAS {
        uuid id PK
        uuid tenant_id FK
        string titulo
        string slug
        string estado "BORRADOR | EN_REVISION | APROBADA | PUBLICADA"
        boolean compartir_facebook
        string facebook_estado
    }
    EXPEDIENTES_MESA_PARTES {
        uuid id PK
        uuid tenant_id FK
        string numero UK "MP-2026-000001"
        string tipo "SOLICITUD | CONSULTA | QUEJA | RECLAMO | DOCUMENTO"
        string codigo_seguimiento_hash
        string area_asignada
        string estado "REGISTRADO | DERIVADO | RESPONDIDO | ARCHIVADO"
    }
    EXPORTACIONES_SIAGIE {
        uuid id PK
        uuid tenant_id FK
        uuid periodo_id FK
        uuid seccion_id FK
        string tipo "NOTAS | ASISTENCIA"
        string archivo_hash
        string estado
    }
```

---

## 4. Contratos de Comunicación (API REST)

| Método y Ruta | Acceso / Roles | RF / CU | Descripción Técnica |
|---|---|---|---|
| `POST /api/v1/documents/issue` | `SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`, `COORDINADOR_ACADEMICO` | `RF-59`, `RF-61`, `RF-62` | Emite documento con snapshot inmutable, hash SHA-256 y token QR de 64 caracteres. |
| `GET /api/v1/documents` | Autenticado | `RF-59`, `RF-63` | Archivo histórico de documentos emitidos filtrable por estudiante o tipo. |
| `GET /api/v1/documents/requests/list` / `POST /requests` | Autenticado | `RF-87` | Registro y consulta de solicitudes de certificados y constancias en línea. |
| `PATCH /api/v1/documents/requests/:id/resolve` | `SUPERADMIN`, `DIRECTIVO`, `SECRETARIA` | `RF-87` | Aprueba/emite certificado solicitado con vigencia de descarga de 30 días o lo observa. |
| `GET /api/v1/public/verify/:token` | **Público (Sin JWT)** | `RF-60` | Verifica autenticidad criptográfica SHA-256 de un documento emitido por su código QR. |
| `GET /api/v1/public/portal/:codigoModular` | **Público (Sin JWT)** | `RF-62`, `RF-70`, `RF-71`, `RF-84` | Devuelve comunicados y noticias publicadas con galería (cacheado con `TenantCacheService`). |
| `POST /api/v1/public/mesa-partes/submit` | **Público (Sin JWT)** | `RF-69`, `RF-86` | Registra trámite ciudadano en Mesa de Partes Virtual y retorna expediente `MP-YYYY-NNNNNN` + código de seguimiento. |
| `GET /api/v1/public/mesa-partes/track/:codigo` | **Público (Sin JWT)** | `RF-86` | Consulta estado y movimientos del expediente mediante hash SHA-256 del código de seguimiento. |
| `GET /api/v1/portal/announcements` / `POST` | `SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`, `COORDINADOR_ACADEMICO` | `RF-62` | Publicación de comunicados en cartelera virtual e invalidación de caché del portal. |
| `GET /api/v1/portal/news` / `POST` | `SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`, `COORDINADOR_ACADEMICO` | `RF-84`, `RF-85` | Flujo editorial de noticias con validación WCAG de `alt`, galería y estado de publicación en Facebook. |
| `GET /api/v1/portal/mesa-partes/expedientes` | `SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`, `COORDINADOR_ACADEMICO` | `RF-86` | Bandeja interna de expedientes ciudadanos recibidos. |
| `PATCH /api/v1/portal/mesa-partes/expedientes/:id/derivar` | `SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`, `COORDINADOR_ACADEMICO` | `RF-86` | Deriva expediente entre áreas, registra movimiento auditable y emite respuesta oficial. |
| `POST /api/v1/portal/siagie/exports` / `GET` | `SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`, `COORDINADOR_ACADEMICO` | `RF-64`, `RF-88` | Genera paquete consolidado de notas o asistencia para carga en SIAGIE con huella SHA-256. |

---

## 5. Diseño de Interfaz de Usuario en Next.js (Feature-First)

### 5.1. Estructura de Directorios
```text
frontend/modules/squads/squad_5_secretaria/
└── SecretariaModuleView.tsx      # Emisor de Documentos SHA-256, Copiado de Link QR y Archivo Histórico
frontend/modules/landing/         # Componentes del Portal Web Público Institucional (Hero, Noticias, Niveles, Admisión)
frontend/app/(landing)/           # Rutas públicas SSR/SSG optimizadas para Vercel
```

---

## 6. Matriz de Trazabilidad Bidireccional (14 RF del Squad 5)

| Requisito | Caso de Uso | Tabla(s) PostgreSQL | Endpoint(s) API | Componente Next.js |
|---|---|---|---|---|
| `RF-59` | `CU-59` | `documentos_emitidos`, `calificaciones` | `POST /api/v1/documents/issue`, `GET /api/v1/documents` | `SecretariaModuleView` |
| `RF-60` | `CU-60` | `documentos_emitidos` | `GET /api/v1/public/verify/:token` | `SecretariaModuleView` / `/verificar/[token]` |
| `RF-61` | `CU-61` | `documentos_emitidos`, `calificaciones` | `GET /api/v1/analytics/academic/merit-ranking`, `POST /api/v1/documents/issue` | `SecretariaModuleView` |
| `RF-62` | `CU-62` | `documentos_emitidos`, `comunicados_cartelera` | `POST /api/v1/documents/issue` (`ACTA_OFICIAL`), `GET/POST /api/v1/portal/announcements` | `SecretariaModuleView` |
| `RF-63` | `CU-63` | `asistencias_alumnos`, `exportaciones_siagie` | `POST /api/v1/portal/siagie/exports` (`tipo=ASISTENCIA`) | `SecretariaModuleView` |
| `RF-64` | `CU-64` | `exportaciones_siagie`, `documentos_emitidos` | `POST /api/v1/portal/siagie/exports`, `GET /api/v1/portal/siagie/exports` | `SecretariaModuleView` |
| `RF-69` | `CU-69` | `expedientes_mesa_partes` | `POST /api/v1/public/mesa-partes/submit` | Portal Público (`frontend/app/(landing)/contacto`) |
| `RF-70` | `CU-70` | `comunicados_cartelera`, `noticias` | `GET /api/v1/public/portal/:codigoModular` | Portal Público (`frontend/modules/landing/*`) |
| `RF-71` | `CU-71` | `instituciones`, `noticias` | `GET /api/v1/public/portal/:codigoModular` + `vercel.json` | Portal Público Responsive |
| `RF-84` | `CU-84` | `noticias`, `noticias_galeria` | `GET/POST /api/v1/portal/news`, `GET /api/v1/public/portal/:codigoModular` | Portal Público (`/noticias`) |
| `RF-85` | `CU-85` | `noticias` (`compartir_facebook`, `facebook_post_id`) | `POST /api/v1/portal/news` | `SecretariaModuleView` / Portal |
| `RF-86` | `CU-86` | `expedientes_mesa_partes`, `expedientes_movimientos`, `expedientes_adjuntos` | `POST /api/v1/public/mesa-partes/submit`, `GET /api/v1/public/mesa-partes/track/:codigo`, `PATCH /api/v1/portal/mesa-partes/expedientes/:id/derivar` | Portal Público & Intranet Secretaría |
| `RF-87` | `CU-87` | `solicitudes_certificado`, `documentos_emitidos` | `GET /api/v1/documents/requests/list`, `POST /api/v1/documents/requests`, `PATCH /api/v1/documents/requests/:id/resolve` | `SecretariaModuleView` |
| `RF-88` | `CU-88` | `exportaciones_siagie` | `POST /api/v1/portal/siagie/exports`, `GET /api/v1/portal/siagie/exports` | `SecretariaModuleView` |
