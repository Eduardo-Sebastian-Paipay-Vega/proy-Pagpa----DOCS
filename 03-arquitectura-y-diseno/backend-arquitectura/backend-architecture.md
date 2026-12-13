# Arquitectura Interna de Backend

- **Stack detectado:** Express, Hono
- **Persistencia / ORM:** Por confirmar
- **Fecha de inicialización:** 2026-12-13

## 1. Separación de Capas Obligatoria
1. **Controller / Router:** Solo parseo, validación DTO, Auth/RBAC y respuesta canónica (cero SQL/ORM directo).
2. **Application Service / Use Case:** Orquestación, transacciones atómicas, idempotencia y publicación de eventos.
3. **Domain:** Reglas e invariantes puras sin dependencias de HTTP ni BD.
4. **Repository / Adapters:** Consultas parametrizadas, locking optimista/pesimista y clientes externos con timeout.

## 2. Reglas Activas de Auditoría (`autopilot backend auditar --strict`)
- `BE-001`: Cero SQL/ORM directo en controllers/routes.
- `BE-002`: Cero interpolación de variables en sentencias SQL (SQLi).
- `BE-003`: Todo cliente HTTP externo debe declarar `timeout` o `AbortSignal`.
- `BE-004`: Cero bloques `catch` / `except` vacíos o silenciados.
- `BE-005`: Cero fuga de `err.stack` en respuestas HTTP.
- `BE-006`: Usar logger estructurado en lugar de `console.log`.
- `BE-007`: Respetar fronteras de módulos (no importar `repositories/` o `domain/` internos de otro módulo).
