# Plan de trabajo para los 16 criterios del trabajo final

**Fecha de diagnóstico:** 21 de noviembre de 2026. **Estado de ejecución en rama `criterio-zapata` (`SDD-2026-017`):** **16/16 criterios implementados, documentados y verificados técnicamente** (ver dossier completo en [`docs/INFORME_FINAL_16_CRITERIOS.md`](informe-final-16-criterios.md) y guion de sustentación en [`docs/GUION_PRESENTACION_16_CRITERIOS.md`](guion-presentacion-16-criterios.md)). **Horizonte estimado original:** 10 semanas de trabajo de cinco squads, sujeto a disponibilidad de infraestructura y validaciones institucionales. **Fuente de los criterios:** tabla de 16 puntos de la captura compartida por el usuario; la columna de puntaje aparece vacía, así que no se inventan pesos.

## Objetivo y criterio de cierre

Demostrar los 16 criterios con una ejecución reproducible del sistema escolar y una carpeta de evidencias. Cada criterio se cierra con enlace a código o documento, comando o URL de verificación, resultado fechado y responsable. La existencia de una ruta, tabla o maqueta no equivale a aceptación funcional.

El alcance funcional sigue los 89 RF y 89 CU, los 20 RNF, `docs/requirements/matriz-rf-arquitectura.md` y `docs/architecture/`. Las migraciones ejecutables de `database/migrations/` son la fuente del esquema. Los ADR aceptados prevalecen sobre documentos derivados. El piloto se limita a Guamán Poma de Ayala; no incluye pagos, biometría ni conexiones directas a SIAGIE.

## Línea de base comprobada

- Existe catálogo de RF/CU/RNF, arquitectura C4, OpenAPI, migraciones PostgreSQL, backend Express, frontend Next.js y CI en `.github/workflows/ci.yml` con lint, build, pruebas y una integración Core con PostgreSQL/Redis.
- Hay SDD formales de Squad 1 y Squad 3; faltan SDD completos de Squads 2, 4 y 5. Los SDD existentes conservan estados de revisión y requieren cotejo con el código actual.
- Las vistas `frontend/modules/squads/squad_2_asistencia/AsistenciaModuleView.tsx`, `squad_3_calificaciones/CalificacionesModuleView.tsx`, `squad_4_analitica/AnaliticaModuleView.tsx` y `squad_5_secretaria/SecretariaModuleView.tsx` muestran simulaciones o cifras fijas. Existen rutas API para esos dominios, pero falta certificar el recorrido UI → API → PostgreSQL con roles y datos ficticios.
- Redis se usa para controles de sesión/revocación; no se encontró una política de caché de consultas con TTL, invalidación y medición. Hay índices y particiones en migraciones, pero falta evidencia de capacidad de la base con carga representativa.
- No se encontraron suites Playwright/Cypress del producto ni scripts k6 versionados. `vercel.json` define cabeceras, pero `docs/deployment/guia-despliegue.md` indica que no existe staging/producción ni hosting del backend decidido. No se encontró configuración verificable de dominio, DNS o CDN.
- `PLAN.md` conserva el plan vigente del Core del Squad 1; este plan transversal se mantiene separado para no sustituirlo. Los informes de salud de octubre son históricos y no acreditan el estado de noviembre.

## Matriz de ejecución y evidencia

| N.º | Criterio | Trabajo concreto | Responsable principal | Evidencia de cierre |
|---:|---|---|---|---|
| 1 | Identificación del problema y requerimientos | Consolidar problema, actores, objetivos, alcance y trazabilidad de los 89 RF/89 CU/20 RNF; revisar discrepancias con la institución. | Líder + 5 squads | Matriz RF → CU → módulo → prueba → evidencia, aprobada y sin RF huérfanos. |
| 2 | Análisis y diseño del sistema | Completar flujos de matrícula, asistencia, notas, analítica y documentos; fijar contratos, permisos, estados de error y dependencias entre squads. | Líder + dueños de módulos | Diagramas de secuencia/componentes, OpenAPI y decisiones aprobadas por cada interfaz entre squads. |
| 3 | Arquitectura de bajo y alto nivel | Actualizar C4, ADR, modelo de datos, topología de despliegue, límites de módulos y flujos de seguridad; conciliar documentos históricos con la implementación. | Líder + Squad 1 | Diagramas C4, ADR resueltos, mapa de módulos y despliegue congruentes con código y migraciones. |
| 4 | Desarrollo basado en SDD | Elaborar SDD de Squads 2, 4 y 5; revisar 1 y 3; ejecutar cambios por RF/CU desde cada diseño aprobado. | Cada líder de squad | 5 SDD con trazabilidad IEEE 1016 y PR que enlazan diseño, contrato, migración, implementación y prueba. |
| 5 | Pruebas unitarias e integración | Cubrir reglas de dominio, autorización, RLS, transacciones, errores y contratos; integrar frontend/backend/BD/Redis/SMTP ficticio. | Cada squad + líder QA | Suites verdes en CI y reporte por módulo con casos positivos, negativos y aislamiento entre tenants. |
| 6 | Pruebas End to End | Añadir Playwright y datos ficticios; recorrer login por rol, matrícula → asistencia → notas → reporte QR y casos de error, reconexión y permisos. | Líder QA + squads 1–5 | E2E reproducible en staging/CI, capturas o trazas y ninguna ruta crítica fallida. |
| 7 | Interfaz y experiencia de usuario | Sustituir datos/acciones simuladas en la intranet; implementar carga/vacío/error, teclado, responsive y accesibilidad; aplicar tokens y PrimeReact Guardian. | Squads dueños de vista | Inspección en 360/768/1280/1920 px, teclado, WCAG 2.1 AA y pruebas con usuarios de cada rol. |
| 8 | Escalabilidad del frontend y backend | Medir bundle, render, paginación, lotes, colas y uso de memoria; eliminar consultas en cascada y probar múltiples instancias del backend/WebSocket cuando aplique. | Líder técnico + squads 1–4 | Baseline y medición posterior, p95 y uso de recursos bajo el escenario acordado; sin dependencia de memoria de proceso para estado compartido. |
| 9 | Escalabilidad de base de datos | Medir consultas principales con `EXPLAIN (ANALYZE, BUFFERS)` en datos ficticios representativos; ajustar índices, vistas/materializaciones, conexiones y mantenimiento de particiones. | Squad 1 + propietarios SQL | Planes de consulta, índices justificados, pruebas RLS y restauración con volumen representativo. |
| 10 | Dominio/subdominio, DNS y CDN | Decidir hosting persistente de API/WebSocket y frontend; asignar dominio/subdominios, TLS, registros DNS, CDN para estáticos y política de caché segura. | Líder + responsable de infraestructura | URLs de staging/producción, DNS/TLS verificados, CDN activo y cookie/API funcionando bajo el dominio real. |
| 11 | Implementación de caché | Definir qué respuestas públicas o agregados se cachean, TTL, claves por tenant/rol, invalidación por escritura y métricas hit/miss; mantener datos sensibles y sesión con política segura. | Squad 1 + squads 4/5 | Pruebas de hit, expiración, invalidación y aislamiento; comparación de latencia con/sin caché. |
| 12 | CI/CD | Mantener los seis checks existentes; agregar E2E y k6 como puertas apropiadas, artefactos, despliegue automático a staging y promoción controlada a producción con rollback. | Líder DevOps | Runs verdes vinculados al commit, despliegue de staging reproducible y ensayo de rollback. |
| 13 | Pruebas de carga k6 | Versionar escenarios de login, consulta, notas por lote, asistencia, analítica y verificación pública con umbrales basados en RNF; usar solo datos ficticios. | Líder QA + squads 2–5 | Scripts k6, configuración de VU/duración, resultados p95/error y comparación antes/después de optimizar. |
| 14 | Código fuente y base de datos en GitHub | Confirmar ramas `dev`/`main`, PR, historial de migraciones, lockfiles, OpenAPI, `.env.example`, README y ausencia de secretos/datos personales. | Líder + todos | Commit/PR y CI enlazados; migración desde base vacía y restauración verificada. |
| 15 | Informe final | Redactar problema, método, arquitectura, implementación, pruebas, métricas, capturas, limitaciones y matriz de 16 criterios con referencias. | Líder + un aporte por squad | PDF revisado, referencias exactas a commits/runs y anexos reproducibles. |
| 16 | Presentación y dominio del tema | Preparar demo estable por roles y guion; ensayar preguntas de arquitectura, RBAC/RLS, offline, caché, k6 y decisiones de despliegue. | Líder + 5 squads | Ensayo cronometrado, demo grabada de respaldo y cada responsable explica su módulo y evidencia. |

## Secuencia propuesta (cinco sprints de dos semanas)

| Sprint | Prioridad y entregable de salida | Criterios que avanza |
|---|---|---|
| 1, semanas 1–2 | Cerrar inventario de brechas RF/CU/RNF; resolver ADR y decisiones D-15 (datos offline), D-16 (escala CNEB), D-19 (hosting); SDD faltantes y contratos de integración. Definir escenario de carga, presupuesto y dominio disponible. | 1–4, 8–10, 13 |
| 2, semanas 3–4 | Integrar flujos reales de Squad 2 y 3 con Core; reemplazar simulaciones de matrícula/asistencia/notas; fortalecer pruebas unitarias e integración. | 4–7, 14 |
| 3, semanas 5–6 | Integrar analítica, documentos y portal con datos persistidos; terminar UI y accesibilidad; levantar staging y primeras pruebas E2E. | 4–7, 10, 12 |
| 4, semanas 7–8 | Medir con k6 y `EXPLAIN`; optimizar cuellos de botella; implantar caché medida e invalidación; verificar DNS/TLS/CDN y rollback. | 8–13 |
| 5, semanas 9–10 | Regresión integral, aceptación con usuarios/roles, informe final, matriz de evidencia, ensayo y presentación. | 1–16 |

**Ruta crítica:** decisiones institucionales y hosting → contratos entre squads → flujos reales → staging → E2E y carga → optimización → informe y demo. Los squads pueden ejecutar tareas de su módulo en paralelo, pero las pruebas integradas dependen de Core, matrícula y datos de prueba. Si D-15, D-16 o D-19 se demoran, registrar el bloqueo y no presentar una simulación como implementación.

## Puertas de salida y verificación

1. **Diseño:** los 5 SDD y contratos reflejan RF/CU/RNF y ADR vigentes; la matriz conserva dueño y prueba de cada RF relevante.
2. **Código:** `npm run lint` y `npm run build` en `frontend/`; `npm run lint` y `npm test` en `backend/`; `npm run check` y `npm test` en `backend/squad_3_calificaciones/`; `npm test` en `database/`; `npm run lint`, `check:inventory` y `check:generated` en `packages/contracts/`. Ejecutar el auditor PrimeReact para cambios de UI.
3. **Integración:** recorridos reales con PostgreSQL 16, Redis 7, SMTP de captura y cuentas ficticias. Probar 401/403, RLS entre tenants, reintentos, caídas de servicios, reconexión offline y documentos QR.
4. **Rendimiento:** fijar entorno y volumen antes de medir. Usar los RNF oficiales: CRUD < 1,5 s; acciones locales < 100 ms; kiosco ≤ 300 ms según RNF-03; analítica de 5 000 registros ≤ 2 s. Resolver la discrepancia con la meta < 200 ms del resumen de Squad 2 antes de declararla aprobada.
5. **Operación:** staging y dominio funcionando; respaldo/restauración y rollback ensayados; CI verde sobre el commit presentado; informe y demo reflejan exactamente esa versión.

## Riesgos que requieren decisión

- El dominio y el proveedor de hosting no están definidos en el repositorio; el criterio 10 y CD no pueden cerrarse sin esos recursos.
- D-15 y D-16 condicionan el kiosco offline y la escala de calificaciones; requieren definición institucional. D-19 condiciona staging, WebSocket persistente y producción.
- Los números de líneas y estados en documentos de octubre pueden estar desactualizados frente al código actual. La primera tarea de cada squad es cotejar RF, SDD, rutas y pruebas en el commit de trabajo.
- La duración de 10 semanas es una estimación operativa, no una fecha de entrega acordada ni una garantía de cumplimiento de los 89 RF.
