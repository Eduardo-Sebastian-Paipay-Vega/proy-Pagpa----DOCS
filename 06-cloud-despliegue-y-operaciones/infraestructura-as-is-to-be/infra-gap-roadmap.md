# Análisis de Brechas (AS-IS → TO-BE) y Roadmap por Fases

- **Fecha:** 2026-12-13
- **Regla de oro:** No contratar 15 servicios el día 1. Evolucionar en **6 fases verificables**, resolviendo primero cuellos de botella en código/BD (índices, N+1, conexiones) y validando con pruebas de carga.

## 1. Brechas Detectadas Automáticamente
- [ ] **Pendiente:** Caché en memoria (Redis administrado)
- [ ] **Pendiente:** Object Storage (R2 / S3)
- [ ] **Pendiente:** Colas de tareas asíncronas (Queues / BullMQ / Celery)
- [ ] **Pendiente:** Observabilidad (Sentry / Grafana / OTel / Alertas)

## 2. Plan de Implementación por Fases (1..6)

| Fase | Componentes a Implementar | Prioridad | Criterio de Salida |
| :---: | :--- | :---: | :--- |
| **1. Fundamentos** | DNS, SSL/TLS, CDN, WAF, Frontend, Backend modular, PostgreSQL | **Esencial** | HTTPS activo, WAF básico y BD persistente con backups |
| **2. Rendimiento** | Redis administrado, caché HTTP pública/privada, índices BD | **Alta** | Reducción medida de latencia P95 y carga en PostgreSQL |
| **3. Procesamiento** | Colas asíncronas (Queues) y Object Storage (R2/S3) | **Según necesidad** | Tareas pesadas desacopladas fuera del request HTTP |
| **4. Escalabilidad** | Load Balancer, múltiples instancias, réplicas de lectura + load tests | **Según carga** | Pruebas de carga superadas sin saturar conexiones |
| **5. Observabilidad** | Sentry, métricas, logs JSON centralizados, trazas y alertas | **Alta en producción** | Alertas activas de error rate y latencia |
| **6. Alta Disponibilidad** | Backups automáticos, pruebas de restauración y plan DR | **Alta en producción** | Restore probado en entorno aislado |
