> [← Volver al Portal Maestro](../README.md)

# 03 — Arquitectura, ADRs y Diseño de Software (SDD)

Stack tecnológico, Arquitectura C4, ADRs (001–005), SDDs IEEE 1016 por Squad, arquitectura aplicada al código (00–06), actas de transición F0/F1A y matriz RBAC.

---

## Contenido del Dominio

| Documento / Archivo | Ruta estandarizada |
|---|---|
| `adr-001-topologia-backend.md` | [`adr/adr-001-topologia-backend.md`](adr/adr-001-topologia-backend.md) |
| `adr-002-tipo-tenant-id.md` | [`adr/adr-002-tipo-tenant-id.md`](adr/adr-002-tipo-tenant-id.md) |
| `adr-003-aislamiento-rls.md` | [`adr/adr-003-aislamiento-rls.md`](adr/adr-003-aislamiento-rls.md) |
| `adr-004-migraciones.md` | [`adr/adr-004-migraciones.md`](adr/adr-004-migraciones.md) |
| `adr-005-contratos-api.md` | [`adr/adr-005-contratos-api.md`](adr/adr-005-contratos-api.md) |
| `adr-006-a-013-decisiones-consolidadas.md` | [`adr/adr-006-a-013-decisiones-consolidadas.md`](adr/adr-006-a-013-decisiones-consolidadas.md) |
| `adr-014-plano-control-saas.md` | [`adr/adr-014-plano-control-saas.md`](adr/adr-014-plano-control-saas.md) |
| `readme.md` | [`adr/readme.md`](adr/readme.md) |
| `00-auditoria-inicial.md` | [`arquitectura-aplicada/00-auditoria-inicial.md`](arquitectura-aplicada/00-auditoria-inicial.md) |
| `01-mapa-modular.md` | [`arquitectura-aplicada/01-mapa-modular.md`](arquitectura-aplicada/01-mapa-modular.md) |
| `02-dependencias.md` | [`arquitectura-aplicada/02-dependencias.md`](arquitectura-aplicada/02-dependencias.md) |
| `03-frontend.md` | [`arquitectura-aplicada/03-frontend.md`](arquitectura-aplicada/03-frontend.md) |
| `04-backend.md` | [`arquitectura-aplicada/04-backend.md`](arquitectura-aplicada/04-backend.md) |
| `05-database.md` | [`arquitectura-aplicada/05-database.md`](arquitectura-aplicada/05-database.md) |
| `06-verificacion-y-pendientes.md` | [`arquitectura-aplicada/06-verificacion-y-pendientes.md`](arquitectura-aplicada/06-verificacion-y-pendientes.md) |
| `catalogo-rutas.md` | [`arquitectura-aplicada/catalogo-rutas.md`](arquitectura-aplicada/catalogo-rutas.md) |
| `contexto-proyecto.md` | [`arquitectura-aplicada/contexto-proyecto.md`](arquitectura-aplicada/contexto-proyecto.md) |
| `routes-map.json` | [`arquitectura-aplicada/routes-map.json`](arquitectura-aplicada/routes-map.json) |
| `arquitectura-sistema.md` | [`arquitectura-sistema.md`](arquitectura-sistema.md) |
| `backend-architecture.md` | [`backend-arquitectura/backend-architecture.md`](backend-arquitectura/backend-architecture.md) |
| `boundaries.json` | [`backend-arquitectura/boundaries.json`](backend-arquitectura/boundaries.json) |
| `adr-001.md` | [`engineering-playbook/adr/adr-001.md`](engineering-playbook/adr/adr-001.md) |
| `baseline.json` | [`engineering-playbook/baseline.json`](engineering-playbook/baseline.json) |
| `guia-rapida-sdd.md` | [`guia-rapida-sdd.md`](guia-rapida-sdd.md) |
| `indice-arquitectura-sdd.md` | [`indice-arquitectura-sdd.md`](indice-arquitectura-sdd.md) |
| `plan-fase-3-diseno.md` | [`plan-fase-3-diseno.md`](plan-fase-3-diseno.md) |
| `contratos-api.md` | [`sdd-squads/squad-1-core-y-seguridad/contratos-api.md`](sdd-squads/squad-1-core-y-seguridad/contratos-api.md) |
| `esquema-datos.sql` | [`sdd-squads/squad-1-core-y-seguridad/esquema-datos.sql`](sdd-squads/squad-1-core-y-seguridad/esquema-datos.sql) |
| `readme.md` | [`sdd-squads/squad-1-core-y-seguridad/readme.md`](sdd-squads/squad-1-core-y-seguridad/readme.md) |
| `sdd-squad-1.md` | [`sdd-squads/squad-1-core-y-seguridad/sdd-squad-1.md`](sdd-squads/squad-1-core-y-seguridad/sdd-squad-1.md) |
| `contratos-api.md` | [`sdd-squads/squad-2-matricula-y-asistencia/contratos-api.md`](sdd-squads/squad-2-matricula-y-asistencia/contratos-api.md) |
| `esquema-datos.sql` | [`sdd-squads/squad-2-matricula-y-asistencia/esquema-datos.sql`](sdd-squads/squad-2-matricula-y-asistencia/esquema-datos.sql) |
| `readme.md` | [`sdd-squads/squad-2-matricula-y-asistencia/readme.md`](sdd-squads/squad-2-matricula-y-asistencia/readme.md) |
| `sdd-squad-2.md` | [`sdd-squads/squad-2-matricula-y-asistencia/sdd-squad-2.md`](sdd-squads/squad-2-matricula-y-asistencia/sdd-squad-2.md) |
| `contratos-api.md` | [`sdd-squads/squad-3-calificaciones-y-modo-excel/contratos-api.md`](sdd-squads/squad-3-calificaciones-y-modo-excel/contratos-api.md) |
| `esquema-datos.sql` | [`sdd-squads/squad-3-calificaciones-y-modo-excel/esquema-datos.sql`](sdd-squads/squad-3-calificaciones-y-modo-excel/esquema-datos.sql) |
| `readme.md` | [`sdd-squads/squad-3-calificaciones-y-modo-excel/readme.md`](sdd-squads/squad-3-calificaciones-y-modo-excel/readme.md) |
| `sdd-squad-3.md` | [`sdd-squads/squad-3-calificaciones-y-modo-excel/sdd-squad-3.md`](sdd-squads/squad-3-calificaciones-y-modo-excel/sdd-squad-3.md) |
| `validacion-integracion.md` | [`sdd-squads/squad-3-calificaciones-y-modo-excel/validacion-integracion.md`](sdd-squads/squad-3-calificaciones-y-modo-excel/validacion-integracion.md) |
| `contratos-api.md` | [`sdd-squads/squad-4-analitica-y-dashboards/contratos-api.md`](sdd-squads/squad-4-analitica-y-dashboards/contratos-api.md) |
| `esquema-datos.sql` | [`sdd-squads/squad-4-analitica-y-dashboards/esquema-datos.sql`](sdd-squads/squad-4-analitica-y-dashboards/esquema-datos.sql) |
| `readme.md` | [`sdd-squads/squad-4-analitica-y-dashboards/readme.md`](sdd-squads/squad-4-analitica-y-dashboards/readme.md) |
| `sdd-squad-4.md` | [`sdd-squads/squad-4-analitica-y-dashboards/sdd-squad-4.md`](sdd-squads/squad-4-analitica-y-dashboards/sdd-squad-4.md) |
| `contratos-api.md` | [`sdd-squads/squad-5-secretaria-y-portal-web/contratos-api.md`](sdd-squads/squad-5-secretaria-y-portal-web/contratos-api.md) |
| `esquema-datos.sql` | [`sdd-squads/squad-5-secretaria-y-portal-web/esquema-datos.sql`](sdd-squads/squad-5-secretaria-y-portal-web/esquema-datos.sql) |
| `readme.md` | [`sdd-squads/squad-5-secretaria-y-portal-web/readme.md`](sdd-squads/squad-5-secretaria-y-portal-web/readme.md) |
| `sdd-squad-5.md` | [`sdd-squads/squad-5-secretaria-y-portal-web/sdd-squad-5.md`](sdd-squads/squad-5-secretaria-y-portal-web/sdd-squad-5.md) |
| `appsec-baseline.md` | [`seguridad-rbac/appsec-baseline.md`](seguridad-rbac/appsec-baseline.md) |
| `matriz-rbac.md` | [`seguridad-rbac/matriz-rbac.md`](seguridad-rbac/matriz-rbac.md) |
| `stack-tecnologico-proyecto.md` | [`stack-tecnologico-proyecto.md`](stack-tecnologico-proyecto.md) |
| `f0-acta-cambio-arquitectura-borrador.md` | [`transicion-f0-f1/f0-acta-cambio-arquitectura-borrador.md`](transicion-f0-f1/f0-acta-cambio-arquitectura-borrador.md) |
| `f0-cierre-observaciones.md` | [`transicion-f0-f1/f0-cierre-observaciones.md`](transicion-f0-f1/f0-cierre-observaciones.md) |
| `f0-decisiones-arquitectura-pendientes.md` | [`transicion-f0-f1/f0-decisiones-arquitectura-pendientes.md`](transicion-f0-f1/f0-decisiones-arquitectura-pendientes.md) |
| `f0-matriz-paridad-flutter-react.md` | [`transicion-f0-f1/f0-matriz-paridad-flutter-react.md`](transicion-f0-f1/f0-matriz-paridad-flutter-react.md) |
| `f0-plan-migracion-typescript.md` | [`transicion-f0-f1/f0-plan-migracion-typescript.md`](transicion-f0-f1/f0-plan-migracion-typescript.md) |
| `f1-a-plan-ejecucion-segura.md` | [`transicion-f0-f1/f1-a-plan-ejecucion-segura.md`](transicion-f0-f1/f1-a-plan-ejecucion-segura.md) |
