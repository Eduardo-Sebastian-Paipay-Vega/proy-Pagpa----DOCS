# Especificación del Cambio — `SDD-2026-027`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-027` |
| **Versión objetivo / asociada** | `Sin liberar / v0.1.0` (`MINOR`: migración, endpoint y pantalla nuevos) |
| **Módulo real** | `transversal_plataforma` (BD; `backend/src/routes/analytics.routes.ts`; `squad_4_analitica`) |
| **Squad / Responsable** | Squads 1, 2 y 4 / Agente (Claude Code) a pedido del líder |
| **RF / RNF / CU vinculados** | ADR-003 y modelo canónico (DM-06, C-02 a C-04); `RF-48` (CU-MAP-02); `RF-47`–`RF-58` (permiso de lectura); `RF-32`–`RF-35` (CU-DOC-01 a 04, solo análisis) |
| **Rama Git de trabajo** | `sebas` |
| **Fecha de creación** | `2026-11-22` |
| **Estado** | `Verificado parcialmente` (ver `TESTING.md`) |
| **Registro urgente posterior** | `No` |
| **Origen** | Plan de preparación para producción del 2026-11-22 — **Fase 3** |

## 2. Problema o Necesidad

1. **Aislamiento incompleto:** 8 tablas transaccionales no tenían `tenant_id` ni RLS:
   - `carnes_escolares`, `asistencias_alumnos`, `asistencias_practicantes` y `avisos_inasistencia`;
   - `evaluaciones`, `calificaciones` y `conclusiones_descriptivas`;
   - `noticias_galeria`.

   Solo las aislaba el JOIN con su tabla padre: una consulta directa del rol de aplicación veía filas de cualquier institución.
2. **Lecturas analíticas sin autorización:** 6 lecturas solo exigían sesión: `GET /analytics/academic/heatmap`, `merit-ranking`, `attendance/risk-dropout`, `compliance/teachers`, `student/:id/radar-360` y `ssu/impact`.
   - Un apoderado o un estudiante podía leer el riesgo de deserción y la Ficha 360° de cualquier alumno.
   - El menú ya pedía `reports:read`, y los actores de RF-47 a RF-58 son Dirección, Coordinación y docentes.
3. **RF-48 parcial:** no había mapa de calor **diario** de asistencia (rango de fechas, sección o nivel, exclusión de días no lectivos).
4. **RF-32 a RF-35:** seguían sin endpoint.

## 3. Objetivo y Alcance

- **Objetivo:** cerrar el aislamiento por institución en la BD, exigir el permiso de reportes en la analítica y completar el flujo principal de RF-48.
- **Dentro del alcance:** los archivos de `IMPLEMENTACION.md`.
- **Fuera del alcance (con motivo):**
  - `banco_conclusiones_cneb`: catálogo normativo global según el modelo canónico.
  - `metricas_impacto_ssu`: el modelo canónico deja su diseño al Squad 4.
  - **RF-32 a RF-35: bloqueados.** Implementarlos exige inventar reglas y contratos que no existen:
    - no hay horario semanal (día, bloque, hora de inicio y aula por `carga_lectiva`; la tabla solo guarda `horas_semanales`);
    - no hay tipo de contrato del docente, ni campo para el tema dictado;
    - no hay modelo de solicitud de reprogramación con aprobación de Subdirección;
    - no hay aulas con pabellón y piso;
    - el diseño del Squad 2 (`contratos_api.md`) no define endpoints para M7.
  - RF-48, excepción 4a (vista de asistencia docente): depende de RF-32.

## 4. Criterios de aceptación

1. Cada una de las 8 tablas tiene:
   - `tenant_id NOT NULL` con `DEFAULT app_tenant_id()`;
   - FK a `instituciones`;
   - FK compuesta hacia su tabla padre;
   - política `p_<tabla>_tenant`.
2. Con el rol del backend, los conteos con el contexto de la institución no cambian. Sin contexto, o con otra institución, se ven 0 filas.
3. Un INSERT del backend sin `tenant_id` toma el de la sesión; un INSERT con otra institución se rechaza.
4. Las 6 lecturas analíticas responden 403 sin `reports:read`; las citas no cambian.
5. `GET /analytics/attendance/daily-heatmap?desde&hasta[&seccionId][&nivel]`:
   - devuelve el porcentaje por día y sección, con la misma definición de asistencia que `vm_asistencia_mensual`;
   - excluye las fechas de `dias_no_lectivos`;
   - responde 400 ante un rango inválido o de más de un año.
6. La pestaña *Asistencia y puntualidad* muestra la cuadrícula con filtros, error con reintento y estado vacío, sin datos inventados.
7. Son correctos:
   - las pruebas de migraciones (PGlite);
   - `build` y `test` del backend;
   - `tsc`, `lint` y `build` del frontend.
