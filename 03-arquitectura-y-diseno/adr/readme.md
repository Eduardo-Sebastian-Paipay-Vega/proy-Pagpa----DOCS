# Registro de Decisiones de Arquitectura (ADR)

Decisiones que afectan a más de un squad, según la Etapa 3.0 de [`plan_fase_3_diseno.md`](../plan-fase-3-diseno.md).

Cada ADR formaliza, cuando existe, una decisión del registro F0 ([`docs/F0_DECISIONES_ARQUITECTURA_PENDIENTES.md`](../transicion-f0-f1/f0-decisiones-arquitectura-pendientes.md)). Así no se abre un registro paralelo: el F0 explica el origen y el ADR deja la decisión cerrada.

| ADR | Título | Estado | Formaliza | Fecha |
|---|---|---|---|---|
| [ADR-001](adr-001-topologia-backend.md) | Topología del backend: monolito modular con M8 detrás de un gateway | Aceptado | D-05 | 2026-10-30 |
| [ADR-002](adr-002-tipo-tenant-id.md) | Tipo, origen y alcance del `tenant_id` | Aceptado | D-04 (subdecisiones 1 y 2) | 2026-10-30 |
| [ADR-003](adr-003-aislamiento-rls.md) | Aislamiento multi-tenant con Row-Level Security | Aceptado | D-04 | 2026-10-30 |
| [ADR-004](adr-004-migraciones.md) | Migraciones de base de datos versionadas | Aceptado | D-04 (subdecisión 3) | 2026-10-30 |
| [ADR-005](adr-005-contratos-api.md) | Contratos de API: OpenAPI 3.1, sobre y catálogo de errores | Aceptado | D-18 | 2026-10-30 |
| [ADR-006](adr-006-a-013-decisiones-consolidadas.md) | Librería JWT y tokens por audiencia | Aceptado | D-06, D-07 | 2026-11-21 |
| [ADR-007](adr-006-a-013-decisiones-consolidadas.md) | Tiempo real (`ws` nativo + Redis Pub/Sub aislado por tenant) | Aceptado | S-03 | 2026-11-21 |
| [ADR-008](adr-006-a-013-decisiones-consolidadas.md) | Sincronización offline sin PII en cliente (Ley 29733) | Aceptado | D-15 | 2026-11-21 |
| [ADR-009](adr-006-a-013-decisiones-consolidadas.md) | Cifrado AES-256-GCM e índice ciego HMAC-SHA256 | Aceptado | RF-68 | 2026-11-21 |
| [ADR-010](adr-006-a-013-decisiones-consolidadas.md) | Motor PDF (`pdfkit`) y sello criptográfico SHA-256 | Aceptado | D-17 | 2026-11-21 |
| [ADR-011](adr-006-a-013-decisiones-consolidadas.md) | Observabilidad sin PII y Caché Multi-Tenant (`TenantCacheService`) | Aceptado | Criterios 8 y 11 | 2026-11-21 |
| [ADR-012](adr-006-a-013-decisiones-consolidadas.md) | Topología de despliegue, Dominio, DNS y CDN | Aceptado | D-19 / Criterio 10 | 2026-11-21 |
| [ADR-013](adr-006-a-013-decisiones-consolidadas.md) | Meta de latencia del Kiosco (p95 < 300ms RNF-03 / meta óptima < 200ms) | Aceptado | RNF-03 | 2026-11-21 |
| [ADR-014](adr-014-plano-control-saas.md) | Plano de control SaaS y ciclo de vida del tenant | Aceptado | Evolución multi tenant de RF-07 | 2026-10-30 |

**Estados:** Propuesto → Aceptado → Reemplazado por ADR-0YY. Para los cierres de Sprint 1 y Sprint 2, el líder del proyecto aprobó expresamente el 2026-10-30 que su decisión es suficiente, sin revisión del equipo completo. La evidencia y los límites de esa excepción constan en `docs/core/SPRINT_01_ACTA_PROPUESTA.md`; el cierre S2 se registra en su propia acta. Esta excepción no modifica el proceso de ADR futuros ni atribuye firmas a otros líderes.

La plantilla está en §9 del plan de la Fase 3.
