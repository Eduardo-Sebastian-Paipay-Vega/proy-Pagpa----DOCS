# Documentación de Pre-Arquitectura de Infraestructura (AS-IS)

- **Fecha de auditoría:** 2026-12-13
- **Principio:** Toda afirmación debe basarse en evidencia real (`CONFIRMADO | INFERIDO | NO IDENTIFICADO | AUSENTE`).

## 1. Inventario Actual por Capa (AS-IS)

| Capa | Componente evaluado | Estado | Evidencia / Observación |
| :--- | :--- | :---: | :--- |
| **1. Perimetral / Edge** | Cloudflare / Reverse Proxy (`wrangler`, `nginx`) | **CONFIRMADO** | Archivos wrangler: frontend/wrangler.jsonc |
| **2. CI/CD e IaC** | Contenedores (`Dockerfile` / `compose`) y CI (`.github/workflows`) | **AUSENTE / NO IDENTIFICADO** | Dockerfile=false, CI=false, IaC=false |
| **3. Datos Persistentes** | PostgreSQL / Base de datos relacional | **CONFIRMADO** | Detectado en manifests/dependencias |
| **4. Caché en Memoria** | Redis administrado / caché de aplicación | **AUSENTE / NO IDENTIFICADO** | — |
| **5. Storage y Colas** | Object Storage (R2/S3) y Colas asíncronas | **AUSENTE / NO IDENTIFICADO** | Storage=false, Queues=false |
| **6. Observabilidad & Carga** | Sentry / OTel / Logs estructurados / Pruebas de carga | **AUSENTE / NO IDENTIFICADO** | Sentry=false, OTel=false, LoadTest=true |

## 2. Diagrama de Situación Actual (AS-IS)

```mermaid
flowchart LR
    U(["Usuarios / Navegadores"]) --> APP["Aplicación Actual<br/>(Documentar host y flujo real)"]
    APP --> DB[("Base de Datos Actual")]
```

## 3. Riesgos y Cuellos de Botella Actuales
- Brecha detectada: **Caché en memoria (Redis administrado)**
- Brecha detectada: **Object Storage (R2 / S3)**
- Brecha detectada: **Colas de tareas asíncronas (Queues / BullMQ / Celery)**
- Brecha detectada: **Observabilidad (Sentry / Grafana / OTel / Alertas)**
