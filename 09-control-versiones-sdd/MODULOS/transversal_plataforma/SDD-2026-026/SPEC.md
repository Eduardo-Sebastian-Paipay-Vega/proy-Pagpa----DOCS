# Especificación del Cambio — `SDD-2026-026`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-026` |
| **Versión objetivo / asociada** | `Sin liberar / v0.1.0` (`PATCH`) |
| **Módulo real** | `transversal_plataforma` (toca `squad_3_calificaciones`, `squad_4_analitica`, `modules/shared/api` y `backend/src/routes/analytics.routes.ts`) |
| **Squad / Responsable** | Squads 3 y 4 / Agente (Claude Code) a pedido del líder |
| **RF / RNF / CU vinculados** | `RF-38`, `RF-43` (CU-NOT-03, CU-NOT-08); `RF-47`–`RF-49`, `RF-56` (CU-MAP-01 a 03, CU-DSH-05) |
| **Rama Git de trabajo** | `sebas` |
| **Fecha de creación** | `2026-11-22` |
| **Estado** | `Verificado parcialmente` (ver `TESTING.md`) |
| **Registro urgente posterior** | `No` |
| **Origen** | Plan de preparación para producción del 2026-11-22 — **Fase 2** (Squads 3 y 4 no habían pasado por las fases A–E de `/mock-free-audit`) |

## 2. Problema o Necesidad

1. **Errores ocultos:** cuatro llamadas secundarias se tragaban cualquier error con `.catch(() => [])`: el padrón en la planilla, la asistencia en el mapa de calor y en su detalle, y las citas en la Ficha 360°. Una caída del backend o un 500 se veía como "sin datos".
2. **Mutación falsa (RF-43):** con la API real, "Rectificar" guardaba la solicitud solo en el navegador y la mostraba como "PENDIENTE"; Dirección podía "aprobarla" sin que nada llegara a la BD.
3. **Valores inventados en la Ficha 360° (backend):** sin calificaciones devolvía un promedio de **14** (logro "A"). Sin datos, las dimensiones del radar tomaban 100 % de asistencia, 75 en competencias, 50 en participación familiar y 60 en convivencia. El RF-56 no define esas dimensiones ni esos valores.
4. **Ceros que parecían datos:** el frontend convertía un promedio ausente en 0 y el mapa de calor mostraba "0 alumnos en riesgo" cuando la sección no tenía registros de asistencia.
5. **Matriz RF:** la auditoría del 2026-11-22 afirmaba que el frontend llamaba a `/attendance/teacher-shifts` y `/attendance/risk-dropout` (404). Eran comentarios, no llamadas.

## 3. Objetivo y Alcance

- **Objetivo:** que en Squads 3 y 4 ningún error del backend se vea como dato vacío y que ningún valor se invente cuando no hay datos.
- **Dentro del alcance:** los archivos de `IMPLEMENTACION.md`.
- **Fuera del alcance:**
  - Las fórmulas del radar 360° cuando sí hay datos: no están en el RF-56 y debe definirlas el Squad 4.
  - El endpoint de rectificaciones (RF-43) y el de borradores de practicantes (RF-40).
  - Los borradores de practicante simulados que se mezclan con la planilla real **solo** en `next dev` con la opción QA activa.

## 4. Criterios de aceptación

1. Con el backend apagado, la planilla, la bandeja de rectificaciones, el mapa de calor y la Ficha 360° muestran un error y ningún dato.
2. Un 403 en un dato complementario se sigue tratando como "sin datos"; cualquier otro error se propaga.
3. Con la API real no se puede crear ni decidir una rectificación, y la pantalla explica por qué.
4. La Ficha 360° muestra "—" en el promedio y "Sin datos" en cada dimensión sin datos.
5. `tsc`, `lint` (0 errores) y `build` del frontend, y `build` + `test` del backend, correctos.
