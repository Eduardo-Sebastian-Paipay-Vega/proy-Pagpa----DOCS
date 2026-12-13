# Arquitectura Objetivo de Infraestructura Escalable (TO-BE)

- **Fecha de diseño:** 2026-12-13
- **Modelo:** Arquitectura híbrida distribuida por responsabilidades lógicas (6 Capas + Caché de 4 Niveles).

## 1. Diagrama de Arquitectura Objetivo (TO-BE)

```mermaid
flowchart TD
    U(["👥 Usuarios / Web / Móvil"])
    subgraph L1["1. Capa Perimetral — Edge (Cloudflare)"]
        EDGE["DNS · CDN · WAF · DDoS · SSL/TLS · Rate Limiting"]
    end
    subgraph L2["2. Capa de Entrada y Distribución"]
        GW["API Gateway / Reverse Proxy / Load Balancer"]
    end
    subgraph L3["3. Capa de Aplicación"]
        FE["Frontend (Pages / Workers / SSR)"]
        BE["Backend (Monolito Modular: API + Dominio)"]
    end
    subgraph L4["4. Capa de Datos, Caché y Procesamiento"]
        PG[("PostgreSQL Administrado<br/>(Fuente de Verdad)")]
        RD[("Redis Administrado<br/>(Caché / Sesiones)")]
        OBJ[("Object Storage<br/>(Cloudflare R2 / S3)")]
        MQ["Message Queue<br/>(Queues / Workers)"]
    end
    subgraph L5["5. Operación y Observabilidad"]
        OBS["Métricas · Logs JSON · Trazas · Sentry · Alertas"]
    end

    U --> EDGE --> GW
    GW --> FE
    GW --> BE
    BE --> RD --> PG
    BE --> OBJ
    BE --> MQ
    BE -.-> OBS
    FE -.-> OBS
```

## 2. Distribución Híbrida de Tecnologías (Dónde se Aloja Cada Componente)

| Capa | Componente | Tecnología Recomendada | Dónde se Aloja |
| :--- | :--- | :--- | :--- |
| Perimetral | DNS, CDN, WAF, SSL/TLS | Cloudflare DNS / CDN / WAF / SSL | Cloudflare Edge |
| Entrada | Gateway / Balanceador | Cloudflare / Reverse Proxy | Edge + Host |
| Aplicación | Frontend | SPA / SSR (Pages / Workers) | Cloudflare Pages o Workers |
| Aplicación | Backend | Monolito modular (Django / Go / Node) | Servidor de aplicaciones / Workers (si compatible) |
| Datos | Base de datos principal | PostgreSQL administrado (+ Hyperdrive si usa Workers) | Proveedor administrado |
| Datos | Caché en memoria | Redis administrado (con TTL e invalidación) | Servicio Redis administrado |
| Datos | Archivos / Objetos | Cloudflare R2 / S3 | Cloudflare R2 |
| Datos | Colas / EFímeros / Tiempo Real | Queues / Workers KV / Durable Objects | Cloudflare |
| Operación | Errores, métricas y logs | Sentry + Grafana / OTel + Alertas | Observabilidad dedicada |

## 3. Jerarquía de Caché en 4 Niveles (Reglas de Seguridad)
1. **Nivel 1 — Navegador:** Activos estáticos, fuentes e imágenes inmutables.
2. **Nivel 2 — CDN / Cloudflare:** Solo contenido público y respuestas HTTP explícitamente cacheables *(prohibido cachear datos privados de usuario en caché compartida)*.
3. **Nivel 3 — Redis:** Sesiones, resultados frecuentes y datos temporales con TTL e invalidación controlada.
4. **Nivel 4 — PostgreSQL:** Fuente única de verdad persistente.
