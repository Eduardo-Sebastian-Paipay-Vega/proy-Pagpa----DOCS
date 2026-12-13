# Documento de Diseño de Software (SDD) — Squad 4: Analítica y Dashboards

### Planteles de Aplicación "Guamán Poma de Ayala" — UNSCH
**Servicio Social Universitario IS-480 (2026-II)**  
**Estándar Normativo:** IEEE 1016-2009 / ISO/IEC/IEEE 42010

---

## Metadatos del Documento

| Campo | Detalle |
|---|---|
| **Squad Responsable** | Squad 4: Analítica y Dashboards |
| **Líder Técnico** | Grissel Arascely Rodríguez Quispe (`@Arascely`) |
| **Rama de Desarrollo** | `criterio-zapata` / `dev` |
| **Módulos Asignados** | M9 (Mapas de Calor y Analítica Académica), M10 (Dashboards Ejecutivos, Ficha 360°, Riesgo de Deserción, Impacto SSU IS-480 y Citas de Tutoría) |
| **Requisitos Trazables** | `RF-47` al `RF-58`, `RF-83`, `RF-89` (14 Requisitos Funcionales) |
| **Casos de Uso** | `CU-47` al `CU-58`, `CU-83`, `CU-89` (14 Casos de Uso) |
| **Versión del SDD** | v1.1.0 |
| **Estado** | Aprobado y Verificado contra Implementación Real |

---

## 1. Introducción y Alcance del Módulo

### 1.1. Propósito del Documento
El presente Documento de Diseño de Software (SDD) especifica la arquitectura técnica, el motor de agregación SQL, la estrategia de caché multi-tenant (`TenantCacheService`), los contratos REST y los componentes visuales interactivos (Mapas de Calor, Cuadro de Mérito y Radar SVG Pentagonal 360°) del **Squad 4 (Analítica y Dashboards)** conforme a la norma IEEE 1016-2009.

### 1.2. Alcance Funcional
* **M9 — Mapas de Calor y Comparativas de Rendimiento (`RF-47` al `RF-51`):** Cálculo térmico por sección y periodo con clasificación cromática CNEB (`OPTIMO`, `ESPERADO`, `EN_PROCESO`, `EN_RIESGO`), conteo de destacados y desaprobados, y ranking de mérito estudiantil mediante funciones de ventana SQL (`RANK() OVER (PARTITION BY gs.id ORDER BY AVG(c.nota_vigesimal) DESC)`).
* **M10 — Tableros de Control, Ficha 360°, Deserción, Impacto SSU y Citas (`RF-52` al `RF-58`, `RF-83`, `RF-89`):** Detección temprana de riesgo de deserción basada en reglas matemáticas deterministas (sin ML/IA predictiva prohibida por límites de alcance), Ficha Integral 360° del estudiante con Radar Chart de 5 dimensiones, monitoreo de avance de registro de notas docente (`v_avance_registro_notas`), tablero de acreditación de horas del Servicio Social Universitario IS-480 (`metricas_impacto_ssu`) y agenda de citas entre apoderados y docentes tutores (`franjas_atencion`, `citas_apoderados`).

### 1.3. Supuestos y Restricciones Técnicas
* **Rendimiento y Caché (RNF-02 y Criterio 11):** Las consultas agregadas de mapas de calor y cuadro de mérito se sirven a través de `TenantCacheService` con clave aislada por `tenant_id` (`cache:t:{tenantId}:analytics:*`), TTL de 120 segundos, cabecera `X-Cache: HIT | MISS` e invalidación automática cuando `PATCH /api/v1/grades/batch` actualiza calificaciones.
* **Límite estricto de IA:** Conforme a `limites_y_alcance_proyecto.md`, la clasificación de riesgo de deserción utiliza umbrales matemáticos transparentes sobre inasistencias y tardanzas, nunca modelos opacos de Deep Learning.

---

## 2. Vista Arquitectural del Módulo (Modelo C4)

### 2.1. Diagrama de Contenedores y Flujo de Componentes

```mermaid
flowchart TD
    subgraph Frontend["Capa de Presentación (Next.js 15 - Squad 4)"]
        View["AnaliticaModuleView.tsx<br/>(KPIs, Pestañas Mérito / Calor / Deserción)"]
        RadarSVG["Motor SVG Radar Chart 360°<br/>(5 Dimensiones Pedagógicas)"]
    end

    subgraph Backend["Capa de Servicios y Negocio (Node.js / Express)"]
        AnalyticsAPI["analytics.routes.ts<br/>(/api/v1/analytics/*)"]
        CacheSvc["TenantCacheService<br/>(TTL 120s, Hit/Miss, Tenant Isolation)"]
        AuditSvc["AuditService (Ley 29733)"]
    end

    subgraph Persistencia["Capa de Datos Multi-Tenant"]
        PG[(PostgreSQL 16 + RLS<br/>calificaciones, asistencias_alumnos,<br/>v_avance_registro_notas, metricas_impacto_ssu,<br/>franjas_atencion, citas_apoderados)]
        Redis[(Redis 7 / Local Memory Cache)]
    end

    View --> RadarSVG
    View -->|"GET /api/v1/analytics/*"| AnalyticsAPI
    AnalyticsAPI <-->|"getOrSet(tenantId, 'analytics', key)"| CacheSvc
    CacheSvc <--> Redis
    AnalyticsAPI <-->|"withTenant(tenantId, userId)"| PG
    AnalyticsAPI --> AuditSvc
```

### 2.2. Diagrama de Secuencia: Consulta Analítica con Caché Multi-Tenant y Ficha 360° (`RF-47`, `RF-56`, Criterio 11)

```mermaid
sequenceDiagram
    actor Directivo as Directivo / Coordinador
    participant UI as AnaliticaModuleView
    participant API as GET /api/v1/analytics/*
    participant Cache as TenantCacheService
    participant PG as PostgreSQL 16 (RLS)

    Directivo->>UI: Abre Dashboard de Analítica
    par Carga paralela sin cascada (Promise.all)
        UI->>API: GET /analytics/academic/merit-ranking
        UI->>API: GET /analytics/academic/heatmap
        UI->>API: GET /analytics/attendance/risk-dropout
    end
    API->>Cache: getOrSet(tenantId, 'analytics', 'heatmap:all:all', 120s)
    alt Cache HIT
        Cache-->>API: Datos cacheados del tenant (< 5ms)
        API-->>UI: 200 OK (X-Cache: HIT)
    else Cache MISS
        API->>PG: Ejecuta agregación SQL bajo RLS (app.tenant_id)
        PG-->>API: Filas agregadas
        API->>Cache: Almacena con TTL 120s bajo prefijo del tenant
        API-->>UI: 200 OK (X-Cache: MISS)
    end
    Directivo->>UI: Clic en "Radar 360°" de un estudiante
    UI->>API: GET /analytics/student/:studentId/radar-360
    API->>PG: Calcula 5 dimensiones (Académica, Asistencia, Competencias, Familia, Convivencia)
    API-->>UI: 200 OK { estudiante, resumenMetricas, radarDimensiones }
    UI->>UI: Renderiza polígono pentagonal SVG interactivo
```

---

## 3. Diseño Detallado de Persistencia (PostgreSQL)

### 3.1. Modelo Entidad-Relación y Vistas Analíticas del Squad 4

```mermaid
erDiagram
    USUARIOS ||--o{ FRANJAS_ATENCION : "publica horario"
    FRANJAS_ATENCION ||--o| CITAS_APODERADOS : "se reserva en"
    PERSONAS ||--o{ CITAS_APODERADOS : "estudiante evaluado"
    INSTITUCIONES ||--o{ METRICAS_IMPACTO_SSU : "acredita SSU"

    FRANJAS_ATENCION {
        uuid id PK
        uuid tenant_id FK
        uuid docente_id FK
        timestamptz inicio
        timestamptz fin
        string modalidad "PRESENCIAL | VIRTUAL"
        string lugar_o_enlace
    }
    CITAS_APODERADOS {
        uuid id PK
        uuid tenant_id FK
        uuid franja_id FK
        uuid apoderado_id FK
        uuid estudiante_id FK
        string motivo
        boolean convocada_por_docente
        string estado "RESERVADA | REALIZADA | CANCELADA"
        string acuerdos
    }
    METRICAS_IMPACTO_SSU {
        int id PK
        string integrante_nombre
        numeric horas_acumuladas
        numeric meta_horas
        string modulo_responsable
        timestamptz updated_at
    }
```

---

## 4. Contratos de Comunicación (API REST)

| Método y Ruta | Roles Autorizados | RF / CU | Descripción Técnica |
|---|---|---|---|
| `GET /api/v1/analytics/academic/heatmap` | Autenticado | `RF-47`, `RF-48`, `RF-49`, `RF-51` | Mapa térmico por sección con promedio vigesimal, destacados, desaprobados y semáforo CNEB (cacheado por tenant). |
| `GET /api/v1/analytics/academic/merit-ranking` | Autenticado | `RF-50` | Cuadro de mérito con promedio ponderado y puesto calculado con `RANK() OVER (...)` (cacheado por tenant). |
| `GET /api/v1/analytics/attendance/risk-dropout` | Autenticado | `RF-52`, `RF-55` | Matriz de ausentismo crónico y clasificación `RIESGO_ALTO`, `RIESGO_MODERADO`, `SIN_RIESGO`. |
| `GET /api/v1/analytics/compliance/teachers` | Autenticado | `RF-53`, `RF-54`, `RF-83` | Avance porcentual de calificación por docente y sección desde `v_avance_registro_notas`. |
| `GET /api/v1/analytics/student/:studentId/radar-360` | Autenticado | `RF-56`, `RF-58` | Ficha 360° del estudiante con 5 dimensiones normalizadas de 0 a 100. |
| `GET /api/v1/analytics/ssu/impact` | Autenticado | `RF-57` | Indicadores de horas acumuladas y meta del equipo SSU IS-480. |
| `PATCH /api/v1/analytics/ssu/impact/:id` | `SUPERADMIN`, `DIRECTIVO` | `RF-57` | Actualización auditada de horas acumuladas por integrante SSU. |
| `GET /api/v1/analytics/appointments/slots` / `POST` | Autenticado / Docente | `RF-89` | Consulta y creación de franjas de atención de tutoría presencial o virtual. |
| `GET /api/v1/analytics/appointments` / `POST` / `PATCH` | Docente / Apoderado | `RF-89` | Reserva de citas de tutoría, notificación automática y registro de acuerdos. |
| `GET /api/v1/analytics/cache/stats` | Autenticado | Criterio 11 | Telemetría en tiempo real de `hits`, `misses`, `hitRatePct` e invalidaciones de caché. |

---

## 5. Diseño de Interfaz de Usuario en Next.js (Feature-First)

### 5.1. Estructura de Directorios
```text
frontend/modules/squads/squad_4_analitica/
└── AnaliticaModuleView.tsx       # Tarjetas KPI, Cuadro de Mérito, Mapa de Calor por Sección, Matriz de Deserción y Modal SVG Radar 360°
```

### 5.2. Optimización React (Eliminación de Waterfalls)
En cumplimiento de `vercel-react-best-practices`, `AnaliticaModuleView.tsx` descarga en paralelo los tres datasets principales mediante `Promise.all([request('/analytics/academic/merit-ranking'), request('/analytics/academic/heatmap'), request('/analytics/attendance/risk-dropout')])`, eliminando cascadas secuenciales de red.

---

## 6. Matriz de Trazabilidad Bidireccional (14 RF del Squad 4)

| Requisito | Caso de Uso | Tabla(s) / Vista(s) PostgreSQL | Endpoint(s) API | Componente Next.js |
|---|---|---|---|---|
| `RF-47` | `CU-47` | `grados_secciones`, `evaluaciones`, `calificaciones` | `GET /api/v1/analytics/academic/heatmap` | `AnaliticaModuleView` (Tab Mapa de Calor) |
| `RF-48` | `CU-48` | `asistencias_alumnos`, `matriculas` | `GET /api/v1/analytics/attendance/risk-dropout` | `AnaliticaModuleView` |
| `RF-49` | `CU-49` | `grados_secciones`, `calificaciones` | `GET /api/v1/analytics/academic/heatmap?nivel=&periodoId=` | `AnaliticaModuleView` |
| `RF-50` | `CU-50` | `matriculas`, `calificaciones`, `personas` | `GET /api/v1/analytics/academic/merit-ranking` | `AnaliticaModuleView` (Tab Cuadro de Mérito) |
| `RF-51` | `CU-51` | `evaluaciones`, `calificaciones` | `GET /api/v1/analytics/academic/heatmap` (`total_desaprobados`) | `AnaliticaModuleView` |
| `RF-52` | `CU-52` | `calificaciones`, `asistencias_alumnos` | `GET /api/v1/analytics/academic/heatmap`, `GET /api/v1/analytics/attendance/risk-dropout` | `AnaliticaModuleView` (KPIs Ejecutivos) |
| `RF-53` | `CU-53` | `v_avance_registro_notas` | `GET /api/v1/analytics/compliance/teachers` | `AnaliticaModuleView` |
| `RF-54` | `CU-54` | `v_avance_registro_notas`, `actividades_evaluativas` | `GET /api/v1/analytics/compliance/teachers`, `GET /api/v1/curriculum/activities` | `AnaliticaModuleView` |
| `RF-55` | `CU-55` | `asistencias_alumnos`, `matriculas` | `GET /api/v1/analytics/attendance/risk-dropout` | `AnaliticaModuleView` (Tab Deserción) |
| `RF-56` | `CU-56` | `personas`, `calificaciones`, `asistencias_alumnos`, `conclusiones_descriptivas`, `citas_apoderados` | `GET /api/v1/analytics/student/:studentId/radar-360` | `AnaliticaModuleView` (Modal Radar 360°) |
| `RF-57` | `CU-57` | `metricas_impacto_ssu` | `GET /api/v1/analytics/ssu/impact`, `PATCH /api/v1/analytics/ssu/impact/:id` | `AnaliticaModuleView` |
| `RF-58` | `CU-58` | `calificaciones`, `asistencias_alumnos` | `GET /api/v1/analytics/academic/heatmap`, `GET /api/v1/analytics/student/:studentId/radar-360` | `AnaliticaModuleView` |
| `RF-83` | `CU-83` | `v_avance_registro_notas`, `alertas_docentes` | `GET /api/v1/analytics/compliance/teachers`, `POST /api/v1/curriculum/alerts/evaluate` | `AnaliticaModuleView` |
| `RF-89` | `CU-89` | `franjas_atencion`, `citas_apoderados` | `GET/POST /api/v1/analytics/appointments/slots`, `GET/POST/PATCH /api/v1/analytics/appointments` | `AnaliticaModuleView` |
